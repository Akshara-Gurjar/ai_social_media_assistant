# SocialSync AI – AI-Powered Social Media Assistant

SocialSync AI is an AI-powered web application designed to simplify social media marketing through content calendar generation, AI caption generation, and customer sentiment analysis.

The application helps businesses and content creators plan social media content, generate engaging captions, and understand customer feedback using Machine Learning and Natural Language Processing.

## Features

### 1. AI Content Calendar
- Generate social media content calendars.
- Customize business details, target audience, platform, and marketing goals.
- Generate content topics, post formats, content pillars, and CTAs.
- Save generated calendars in MySQL.
- View previously generated calendars.

### 2. AI Caption Generator
- Generate multiple social media captions.
- Customize platform, topic, brand tone, and target audience.
- Generate relevant hashtags.
- Save generated captions.
- Access caption history.

### 3. Sentiment Analysis
- Analyze individual customer comments.
- Perform batch sentiment analysis.
- Classify feedback into Positive, Negative, and Neutral.
- Display prediction confidence scores.
- Save sentiment predictions in MySQL.
- View previous sentiment analyses.

### 4. Dashboard
- View application activity and statistics.
- Monitor generated calendars, captions, and sentiment analyses.
- Access application features from one dashboard.

### 5. Activity History
- View saved content calendars.
- Review generated captions.
- Access previous sentiment predictions.
- Retrieve previously saved activity.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | MySQL |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF |
| ML Algorithms | Logistic Regression, Linear SVC |
| Model Storage | Joblib |
| Environment Management | uv |
| API Documentation | Swagger UI |
| Testing | Pytest |

## Project Structure

```text
ai_social_media_assistant/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── modules/
│   │   ├── caption_generator/
│   │   ├── content_calendar/
│   │   └── sentiment_analysis/
│   ├── static/
│   ├── templates/
│   ├── config.py
│   └── main.py
│
├── artifacts/
│   └── sentiment_model.pkl
│
├── data/
├── src/
├── tests/
│   ├── test_calendar.py
│   ├── test_captions.py
│   └── test_sentiment.py
│
├── create_dataset.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/Akshara-Gurjar/ai_social_media_assistant.git
cd ai_social_media_assistant
```

### 2. Install Dependencies

Install uv and run:

```bash
uv sync --link-mode=copy
```

### 3. Configure Environment Variables

Create a `.env` file in the project root.

Configure the required database and application settings according to your project configuration.

Never upload database passwords, API keys, or other secrets to GitHub.

### 4. Configure MySQL

- Start MySQL Server.
- Create the required project database.
- Configure the database connection in `.env`.

### 5. Train Sentiment Model

```bash
uv run --link-mode=copy python -m app.modules.sentiment_analysis.train
```

The trained model is saved in the `artifacts` directory.

### 6. Run Application

```bash
uv run --link-mode=copy uvicorn app.main:app --reload
```

## Application URLs

| Feature | URL |
|---|---|
| Dashboard | http://127.0.0.1:8000/ |
| Content Calendar | http://127.0.0.1:8000/calendar |
| Caption Generator | http://127.0.0.1:8000/captions |
| Sentiment Analysis | http://127.0.0.1:8000/sentiment |
| Activity History | http://127.0.0.1:8000/history |
| Swagger API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

## Machine Learning Workflow

The sentiment analysis module uses TF-IDF for text feature extraction and compares two Machine Learning algorithms:

1. Logistic Regression
2. Linear Support Vector Classifier (Linear SVC)

The models are evaluated using stratified cross-validation and classification metrics.

### Latest Model Evaluation

Selected Model: **Linear SVC**

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 69.05% |
| Macro Precision | 69.15% |
| Macro Recall | 69.05% |
| Macro F1 Score | 68.90% |
| Cross-validation Macro F1 | 63.84% |

The model predicts three sentiment classes: Positive, Negative, and Neutral.

*Note: These are the results from the current evaluation run. Performance may vary with changes to the dataset or training configuration.*

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/sentiment/predict` | Analyze a single comment |
| POST | `/api/sentiment/batch` | Analyze multiple comments |
| POST | `/api/captions/generate` | Generate AI captions |
| POST | `/api/calendar/generate` | Generate content calendar |

Additional endpoints can be explored through Swagger UI at `/docs`.

## Testing and Verification

Run automated tests:

```bash
uv run --link-mode=copy pytest -v
```

### Latest Testing Results

| Test | Result |
|---|---|
| Calendar valid request | PASSED |
| Calendar invalid dates | PASSED |
| Caption valid request | PASSED |
| Caption short topic | PASSED |
| Sentiment valid request | PASSED |
| Sentiment preprocessing | PASSED |
| Batch sentiment request | PASSED |
| Empty batch comments | PASSED |

**Automated Test Summary: 8 Passed**

Additional manual API verification:
- Empty sentiment input rejected with HTTP 422.
- Valid sentiment prediction returned HTTP 200.
- Caption generation returned HTTP 200 with three variations.
- Calendar generation returned HTTP 200 and saved the calendar.
- Saved calendar records remained available after restarting the application.

## Future Enhancements

- Improve model performance using a larger and more diverse dataset.
- Integrate social media publishing platforms.
- Add advanced analytics and visual reports.
- Improve AI-based content recommendations.
- Extend application security and authentication features.

## Author

**Akshara Gurjar**

AI / Machine Learning Project – SocialSync AI

GitHub: https://github.com/Akshara-Gurjar/ai_social_media_assistant

## Calendar review and save workflow

Calendar generation is a two-step process. `POST /api/calendar/generate` returns a validated draft without writing it to the database. Review and edit the generated fields in the browser, then `POST /api/calendar/save` persists the reviewed calendar in MySQL. Only calendars explicitly saved by the user appear in calendar history.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Application health check |
| GET | `/api/dashboard/stats` | Dashboard totals and sentiment counts |
| POST | `/api/calendar/generate` | Generate an unsaved calendar draft |
| POST | `/api/calendar/save` | Save the reviewed/edited calendar |
| GET | `/api/calendar/history` | List saved calendars |
| GET | `/api/calendar/history/{calendar_id}` | Get one saved calendar |
| POST | `/api/captions/generate` | Generate caption variations |
| POST | `/api/captions/save` | Save an edited caption |
| GET | `/api/captions/history` | List saved captions |
| POST | `/api/sentiment/predict` | Analyze one comment |
| POST | `/api/sentiment/predict/batch` | Analyze multiple comments |
| POST | `/api/sentiment/upload-csv` | Analyze comments from CSV |
| GET | `/api/sentiment/history` | View saved sentiment results |

## Security and configuration

Copy `.env.example` to `.env` and add local credentials/API keys. `.env` is excluded through `.gitignore`; never commit secrets. The Gemini client uses a 30-second request timeout and retries temporary service/rate-limit failures.

## Scope and limitations

This prototype generates and saves drafts; it does not connect to social accounts or automatically publish posts. Sentiment predictions are model estimates and may misclassify sarcasm, slang, mixed-language comments, or context-dependent feedback. Review AI-generated content before using it publicly.
