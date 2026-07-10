# SmartStudyGenerator

A **17-agent AI study assistant** powered by IBM watsonx, built with FastAPI.

## Architecture

```
User → Orchestrator Agent
         ├── Document Ingestion Agent   (PDF, DOCX, TXT extraction)
         ├── OCR Agent                  (handwritten notes, images)
         ├── Voice Processing Agent     (speech transcript cleaning)
         ├── Knowledge Fusion Agent     (merge all sources into one KB)
         ├── RAG Retrieval Agent        (semantic search over knowledge)
         ├── Summarization Agent        (chapter/bullet/revision notes)
         ├── Flashcard Agent            (active recall cards)
         ├── Concept Map Agent          (hierarchical topic graph)
         ├── Quiz Generator Agent       (MCQ, T/F, Fill-blank, Short/Long)
         ├── Study Planner Agent        (daily schedule + Pomodoro)
         ├── Exam Prediction Agent      (high-weight topic forecast)
         ├── Progress Analytics Agent   (strengths, weaknesses, readiness)
         ├── Dashboard Agent            (chart configurations)
         ├── AI Tutor Agent             (streamed explanations)
         ├── Recommendation Agent       (next topic & study techniques)
         └── Notification Agent         (smart study reminders)
```

## Quick Start

### 1. Clone & install

```bash
git clone https://github.com/Jishan-121/SmartStudyGenerator.git
cd SmartStudyGenerator
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Open .env and fill in your IBM watsonx API key and project ID
```

Required variables:
```
WATSONX_API_KEY=your_api_key
WATSONX_PROJECT_ID=your_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL_ID=meta-llama/llama-3-3-70b-instruct
```

### 3. Run

```bash
python main.py
```

Open **http://localhost:8080** — the full agent dashboard loads in your browser.

Interactive API docs: **http://localhost:8080/docs**

## API Endpoints

| Prefix | Agents |
|---|---|
| `POST /orchestrator/run` | Master Orchestrator |
| `POST /ingest/document` | Document Ingestion |
| `POST /ingest/ocr` | OCR |
| `POST /ingest/voice` | Voice Processing |
| `POST /knowledge/fuse` | Knowledge Fusion |
| `POST /knowledge/retrieve` | RAG Retrieval |
| `POST /study/summarize` | Summarization |
| `POST /study/summarize/stream` | Summarization (streaming) |
| `POST /study/flashcards` | Flashcards |
| `POST /study/concept-map` | Concept Map |
| `POST /assessment/quiz` | Quiz Generator |
| `POST /assessment/study-plan` | Study Planner |
| `POST /assessment/exam-prediction` | Exam Prediction |
| `POST /analytics/progress` | Progress Analytics |
| `POST /analytics/dashboard` | Dashboard |
| `POST /analytics/tutor` | AI Tutor |
| `POST /analytics/tutor/stream` | AI Tutor (streaming) |
| `POST /analytics/recommendations` | Recommendations |
| `POST /analytics/notifications` | Notifications |

## Tech Stack

- **LLM**: IBM watsonx (`meta-llama/llama-3-3-70b-instruct`)
- **Backend**: FastAPI + Uvicorn
- **Config**: pydantic-settings
- **Frontend**: Vanilla HTML/CSS/JS served by FastAPI

## Getting IBM watsonx Credentials

1. Create a free account at [cloud.ibm.com](https://cloud.ibm.com)
2. Go to **Manage → IAM → API Keys** → create a key → copy `WATSONX_API_KEY`
3. Go to [dataplatform.cloud.ibm.com](https://dataplatform.cloud.ibm.com) → New Project → **Manage** tab → copy `WATSONX_PROJECT_ID`

## License

MIT
