
import pandas as pd
from pathlib import Path

positive = [
    "I love this product",
    "Amazing quality and excellent service",
    "I am very happy with my purchase",
    "The experience was fantastic",
    "Customer support was very helpful",
    "I highly recommend this product",
    "Everything was perfect",
    "The product works beautifully",
    "Great value for money",
    "The delivery was very fast",
    "I enjoyed using this service",
    "The staff were friendly",
    "This product exceeded my expectations",
    "The app is easy to use",
    "I am satisfied with the results",
    "Wonderful customer experience",
    "The quality is outstanding",
    "The product is worth buying",
    "I will purchase again",
    "Excellent performance and design",
    "The service was professional",
    "I received great support",
    "This is a fantastic product",
    "The process was smooth",
    "Very impressive results",
    "The packaging was excellent",
    "I appreciate the quick service",
    "The product is reliable",
    "The website is very user friendly",
    "I had a wonderful experience",
    "The team solved my problem quickly",
    "The product is comfortable",
    "The features are very useful",
    "I am pleased with this service",
    "The product is excellent",
    "I am extremely satisfied",
    "The purchase was totally worth it",
    "The service exceeded my expectations",
    "I am impressed by the quality",
    "The experience made me happy",
    "Really happy with the quality",
    "The support team was amazing",
    "Fast delivery and great packaging",
    "This app makes my work easier",
    "The product feels premium",
    "I am glad I bought this",
    "The service is excellent",
    "A very smooth experience",
    "The results are better than expected",
    "I would definitely recommend it",
    "The product is fantastic",
    "The team was very supportive",
    "Good quality and great value",
    "I had no problems with the order",
    "The product is worth the price",
    "Very satisfied with customer support",
    "The design looks beautiful",
    "The experience was enjoyable",
    "Everything worked perfectly",
    "I am happy with the service"
]

negative = [
    "I hate this product",
    "The quality is terrible",
    "Very poor customer service",
    "I am disappointed with my purchase",
    "The experience was horrible",
    "I would never recommend this product",
    "The product is completely useless",
    "The delivery was very late",
    "Customer support was rude",
    "This product is not worth the money",
    "The app keeps crashing",
    "I regret buying this product",
    "The service was frustrating",
    "The quality is very poor",
    "Nothing worked properly",
    "I am unhappy with the results",
    "The packaging was damaged",
    "The staff were unhelpful",
    "This was a waste of money",
    "The product stopped working",
    "The process was confusing",
    "I received terrible support",
    "The website is difficult to use",
    "The product feels cheap",
    "I had a bad experience",
    "The service was unreliable",
    "The product disappointed me",
    "The response was very slow",
    "I will not buy again",
    "The battery drains quickly",
    "The instructions were unclear",
    "The order arrived damaged",
    "The experience was stressful",
    "I am extremely dissatisfied",
    "The product is awful",
    "I am frustrated with this service",
    "The purchase was a mistake",
    "The quality is disappointing",
    "I cannot recommend this product",
    "The customer experience was terrible",
    "I am not happy with this purchase",
    "The support team was useless",
    "The product stopped working after one day",
    "The delivery was disappointing",
    "The app is full of errors",
    "I wasted my money",
    "The service was very frustrating",
    "The product is poorly made",
    "I received no useful help",
    "The experience was unpleasant",
    "The product is overpriced and poor",
    "The staff behaved rudely",
    "The order was incomplete",
    "The website is extremely slow",
    "I am unhappy with the quality",
    "The product did not meet expectations",
    "Nothing about this service was good",
    "I will never use this service again",
    "The instructions were useless",
    "Very disappointed with the result"
]

neutral = [
    "The product arrived today",
    "I received my order yesterday",
    "The product is available in three colors",
    "The package contains two items",
    "The store opens at nine",
    "The app has a settings page",
    "My subscription renews next month",
    "The website shows product details",
    "The item is currently available",
    "I placed an order on Monday",
    "The product weighs one kilogram",
    "The company sent an email",
    "The delivery date is tomorrow",
    "The product comes in different sizes",
    "My account was created today",
    "The service offers monthly plans",
    "The product has a one year warranty",
    "The website includes a contact form",
    "I downloaded the application",
    "The store has five branches",
    "The package included a receipt",
    "The product manual is included",
    "My appointment is scheduled for Friday",
    "The order contains three products",
    "The app requires internet access",
    "The company posted an announcement",
    "The item is listed online",
    "The website was updated recently",
    "The service operates during business hours",
    "The product is made in India",
    "My account includes a profile section",
    "The store accepts online payments",
    "The product has two buttons",
    "The order status is processing",
    "The product is okay",
    "The experience was average",
    "The product is neither good nor bad",
    "I have mixed feelings about this product",
    "The service was ordinary",
    "The product works as expected",
    "The order was placed this morning",
    "The package contains a user manual",
    "The store is located near the station",
    "My account has two saved addresses",
    "The product is available online",
    "The company released a new update",
    "The subscription lasts for one month",
    "The meeting is scheduled for tomorrow",
    "The product has a digital display",
    "The app includes a search option",
    "The order contains one blue shirt",
    "The website lists the available plans",
    "The product comes with a charger",
    "The service is available in Jaipur",
    "The store accepts card payments",
    "The package arrived in a brown box",
    "The product has three different modes",
    "The application was installed yesterday",
    "The company shared the latest information",
    "The account is registered with an email"
]

rows = []

for sentiment, sentences in [
    ("positive", positive),
    ("negative", negative),
    ("neutral", neutral)
]:
    for sentence in sentences:
        rows.append({
            "text": sentence,
            "sentiment": sentiment
        })

df = pd.DataFrame(rows)

df = df.drop_duplicates(subset=["text"])
df["text"] = df["text"].str.lower()

df = df.sample(frac=1, random_state=42).reset_index(drop=True)

output_path = Path("data/raw/sentiment.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("Dataset created successfully!")
print("Dataset Shape:", df.shape)

print("\nSentiment Distribution:")
print(df["sentiment"].value_counts())

print("\nSample Records:")
print(df.head(10))

print("\nSaved at:", output_path)
