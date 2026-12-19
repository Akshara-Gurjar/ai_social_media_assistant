
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score
)

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from app.modules.sentiment_analysis.preprocessing import preprocess_text


# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parents[3]

DATA_PATH = BASE_DIR / "data" / "raw" / "sentiment.csv"

MODEL_DIR = BASE_DIR / "artifacts"
MODEL_PATH = MODEL_DIR / "sentiment_model.pkl"


# =====================================
# 2. TRAIN MODEL
# =====================================

def train_model():

    print("\nLOADING DATASET...")

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    if not {"text", "sentiment"}.issubset(df.columns):
        raise ValueError(
            "Dataset must contain text and sentiment columns."
        )

    # =====================================
    # 3. DATA CLEANING
    # =====================================

    df = df.dropna(subset=["text", "sentiment"]).copy()

    df["sentiment"] = (
        df["sentiment"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    df["text"] = (
        df["text"]
        .astype(str)
        .apply(preprocess_text)
    )

    df = df[df["text"] != ""]

    valid_labels = {"positive", "negative", "neutral"}

    if not set(df["sentiment"].unique()).issubset(valid_labels):
        raise ValueError("Invalid sentiment labels found.")

    # Remove texts with conflicting labels
    conflicting = df.groupby("text")["sentiment"].nunique()
    conflicting_texts = conflicting[conflicting > 1].index

    df = df[~df["text"].isin(conflicting_texts)].copy()

    # Remove duplicate text-label rows
    before = len(df)
    df = df.drop_duplicates(subset=["text", "sentiment"])
    duplicates_removed = before - len(df)

    print("\nDATASET QUALITY CHECK")
    print("=====================")
    print("Dataset Shape:", df.shape)
    print("Duplicates Removed:", duplicates_removed)
    print("Conflicting Texts Removed:", len(conflicting_texts))

    print("\nCLASS DISTRIBUTION")
    print("==================")
    print(df["sentiment"].value_counts())

    if df["sentiment"].nunique() != 3:
        raise ValueError("Dataset must contain all three sentiment classes.")

    if df["sentiment"].value_counts().min() < 5:
        raise ValueError("Each class needs at least 5 samples.")

    X = df["text"]
    y = df["sentiment"]

    # =====================================
    # 4. TRAIN TEST SPLIT
    # =====================================

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # =====================================
    # 5. LOGISTIC REGRESSION MODEL
    # =====================================

    logistic_model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                max_features=5000,
                ngram_range=(1, 2),
                min_df=1,
                sublinear_tf=True
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=2000,
                random_state=42,
                class_weight="balanced"
            )
        )
    ])

    # =====================================
    # 6. LINEAR SVC MODEL
    # =====================================

    svc_model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                max_features=5000,
                ngram_range=(1, 2),
                min_df=1,
                sublinear_tf=True
            )
        ),
        (
            "classifier",
            CalibratedClassifierCV(
                estimator=LinearSVC(
                    random_state=42,
                    class_weight="balanced"
                ),
                cv=3
            )
        )
    ])

    models = {
        "Logistic Regression": logistic_model,
        "Linear SVC": svc_model
    }

    # =====================================
    # 7. CROSS VALIDATION
    # =====================================

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42
    )

    results = {}

    print("\nMODEL COMPARISON")
    print("================")

    for name, model in models.items():

        scores = cross_val_score(
            model,
            X_train,
            y_train,
            cv=cv,
            scoring="f1_macro",
            n_jobs=-1
        )

        results[name] = scores.mean()

        print("\nModel:", name)
        print("CV Macro F1:", round(scores.mean(), 4))
        print("CV Standard Deviation:", round(scores.std(), 4))

    # =====================================
    # 8. SELECT BEST MODEL
    # =====================================

    best_name = max(results, key=results.get)
    best_model = models[best_name]

    print("\nBEST MODEL")
    print("==========")
    print("Selected Model:", best_name)
    print("Best CV Macro F1:", round(results[best_name], 4))

    # =====================================
    # 9. MODEL EVALUATION
    # =====================================

    best_model.fit(X_train, y_train)

    predictions = best_model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test,
        predictions,
        average="macro",
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        average="macro",
        zero_division=0
    )

    macro_f1 = f1_score(
        y_test,
        predictions,
        average="macro",
        zero_division=0
    )

    print("\nFINAL TEST EVALUATION")
    print("=====================")
    print("Model:", best_name)
    print("Accuracy:", round(accuracy, 4))
    print("Macro Precision:", round(precision, 4))
    print("Macro Recall:", round(recall, 4))
    print("Macro F1 Score:", round(macro_f1, 4))

    print("\nCLASSIFICATION REPORT")
    print("=====================")

    print(
        classification_report(
            y_test,
            predictions,
            labels=["negative", "neutral", "positive"],
            zero_division=0
        )
    )

    print("\nCONFUSION MATRIX")
    print("================")

    print(
        confusion_matrix(
            y_test,
            predictions,
            labels=["negative", "neutral", "positive"]
        )
    )

    # =====================================
    # 10. TRAIN ON COMPLETE DATASET
    # =====================================

    best_model.fit(X, y)

    # =====================================
    # 11. SAVE BEST MODEL
    # =====================================

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(best_model, MODEL_PATH)

    print("\nMODEL TRAINED SUCCESSFULLY!")
    print("===========================")
    print("Selected Model:", best_name)
    print("Model Saved:", MODEL_PATH)


if __name__ == "__main__":
    train_model()
