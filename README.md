# SocialSync AI - AI-Powered Social Media Assistant

SocialSync AI is a web-based AI application designed to simplify social media content planning, caption generation, and customer sentiment analysis using Machine Learning.

## Features

### 1. Content Calendar
- Create and save social media content calendars.
- Plan content ideas for different platforms.
- Store calendar records in MySQL.

### 2. AI Caption Generator
- Generate social media captions based on topic and requirements.
- Support different platforms, brand tones, and target audiences.
- Save and view caption history.

### 3. Sentiment Analysis
- Analyze individual customer comments.
- Perform batch sentiment analysis.
- Classify feedback as Positive, Negative, or Neutral.
- Display prediction confidence scores.
- Store sentiment results in MySQL.

### 4. Dashboard
- View total calendars, captions, and sentiment analyses.
- Display sentiment distribution.
- Access saved activity and history.

### 5. History Management
- View previously saved calendars.
- Access generated captions.
- Review past sentiment predictions.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | MySQL |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF |
| Models | Logistic Regression, Linear SVC |
| Model Storage | Joblib |
| Environment | uv |

## Project Structure

```text
ai_social_media_assistant/
â”‚
â”œâ”€â”€ app/
â”‚   â”œâ”€â”€ api/
â”‚   â”œâ”€â”€ core/
â”‚   â”œâ”€â”€ database/
â”‚   â”œâ”€â”€ modules/
â”‚   â”‚   â”œâ”€â”€ caption_generator/
â”‚   â”‚   â”œâ”€â”€ content_calendar/
â”‚   â”‚   â””â”€â”€ sentiment_analysis/
â”‚   â”œâ”€â”€ static/
â”‚   â”œâ”€â”€ templates/
â”‚   â”œâ”€â”€ config.py
â”‚   â””â”€â”€ main.py
â”‚
â”œâ”€â”€ artifacts/
â”œâ”€â”€ data/
â”œâ”€â”€ src/
â”œâ”€â”€ tests/
â”œâ”€â”€ create_dataset.py
â”œâ”€â”€ pyproject.toml
â”œâ”€â”€ uv.lock
â””â”€â”€ README.md
```

## Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/Akshara-Gurjar/ai_social_media_assistant.git
cd ai_social_media_assistant
```

### 2. Install Dependencies

Install uv if it is not already installed, then run:

```bash
uv sync --link-mode=copy
```

### 3. Configure Environment Variables

Create a `.env` file in the project root and configure the required database and application settings.

Use `.env.example` as a template if provided.

Do not upload passwords, API keys, or database credentials to GitHub.

### 4. Configure MySQL

Create the required MySQL database and configure the connection settings in `.env`.

### 5. Train Sentiment Model

```bash
uv run python -m app.modules.sentiment_analysis.train
```

### 6. Run Application

```bash
uv run --link-mode=copy uvicorn app.main:app --reload
```

## Application URLs

| Page | URL |
|---|---|
| Dashboard | http://127.0.0.1:8000/ |
| Content Calendar | http://127.0.0.1:8000/calendar |
| Caption Generator | http://127.0.0.1:8000/captions |
| Sentiment Analysis | http://127.0.0.1:8000/sentiment |
| History | http://127.0.0.1:8000/history |
| API Documentation | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

## Machine Learning Evaluation

The sentiment analysis module compares Logistic Regression and Linear SVC using TF-IDF features.

Latest recorded evaluation:

| Metric | Score |
|---|---:|
| Accuracy | 69.05% |
| Macro Precision | 69.15% |
| Macro Recall | 69.05% |
| Macro F1 Score | 68.90% |
| Cross-validation Macro F1 | 63.84% |

The model classifies customer feedback into three sentiment categories: Positive, Negative, and Neutral.

## API Endpoints

- `POST /api/sentiment/predict` â€“ Analyze a single comment.
- `POST /api/sentiment/batch` â€“ Analyze multiple comments.
- Additional calendar and caption APIs are available in Swagger documentation.

## Testing

Run project tests using:

```bash
uv run pytest -v
```

## Future Enhancements

- Improve sentiment model performance with a larger dataset.
- Add more social media platform integrations.
- Add advanced analytics and visual reports.
- Improve content recommendations.
- Add user authentication and role-based access.

## Author

**Akshara Gurjar**

AI / Machine Learning Project â€“ SocialSync AI

