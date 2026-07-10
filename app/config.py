from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # ── IBM watsonx.ai ──────────────────────────────────────────────────────
    watsonx_api_key: str = ""
    watsonx_project_id: str = ""
    watsonx_url: str = "https://us-south.ml.cloud.ibm.com"
    watsonx_model_id: str = "meta-llama/llama-3-3-70b-instruct"

    # ── IBM Orchestrate ──────────────────────────────────────────────────────
    ibm_orchestrate_api_key: str = ""
    ibm_orchestrate_url: str = "https://dl.us-east.assistant.watson.cloud.ibm.com"
    ibm_orchestrate_instance_id: str = ""
    ibm_orchestrate_enabled: bool = False

    # ── Watson Speech-to-Text ────────────────────────────────────────────────
    watson_stt_api_key: str = ""
    watson_stt_url: str = "https://api.us-south.speech-to-text.watson.cloud.ibm.com"
    watson_stt_enabled: bool = False

    # ── Watson Text-to-Speech ────────────────────────────────────────────────
    watson_tts_api_key: str = ""
    watson_tts_url: str = "https://api.us-south.text-to-speech.watson.cloud.ibm.com"

    # ── Watson Discovery ─────────────────────────────────────────────────────
    watson_discovery_api_key: str = ""
    watson_discovery_url: str = "https://api.us-south.discovery.watson.cloud.ibm.com"
    watson_discovery_project_id: str = ""

    # ── IBM Cloud Object Storage ─────────────────────────────────────────────
    ibm_cos_api_key: str = ""
    ibm_cos_instance_crn: str = ""
    ibm_cos_endpoint: str = "https://s3.us-south.cloud-object-storage.appdomain.cloud"
    ibm_cos_bucket_name: str = "smart-study-documents"

    # ── Orchestrator ─────────────────────────────────────────────────────────
    orchestrator_max_parallel_agents: int = 5
    orchestrator_timeout_seconds: int = 120
    orchestrator_retry_attempts: int = 3

    # ── Document Ingestion ───────────────────────────────────────────────────
    ingestion_supported_formats: str = "pdf,docx,ppt,pptx,txt"
    ingestion_max_file_size_mb: int = 50
    ingestion_duplicate_detection: bool = True

    # ── OCR ──────────────────────────────────────────────────────────────────
    ocr_engine: str = "tesseract"
    ocr_language: str = "eng"
    ocr_detect_math_formulas: bool = True
    ocr_confidence_threshold: float = 0.85
    google_vision_api_key: str = ""

    # ── Voice ────────────────────────────────────────────────────────────────
    voice_default_language: str = "en-US"
    voice_remove_filler_words: bool = True
    voice_grammar_correction: bool = True

    # ── Knowledge Fusion ─────────────────────────────────────────────────────
    fusion_embedding_model: str = "ibm/slate-125m-english-rtrvr"
    fusion_chunk_size: int = 512
    fusion_chunk_overlap: int = 64
    fusion_dedup_threshold: float = 0.92

    # ── RAG ──────────────────────────────────────────────────────────────────
    rag_top_k: int = 5
    rag_similarity_threshold: float = 0.75
    rag_vector_store: str = "chroma"
    vector_db_host: str = "localhost"
    vector_db_port: int = 8000
    vector_db_collection: str = "smart_study_knowledge"
    pinecone_api_key: str = ""
    pinecone_environment: str = "us-east-1-aws"
    pinecone_index_name: str = "smart-study-index"

    # ── Summarization ────────────────────────────────────────────────────────
    summary_default_mode: str = "beginner"
    summary_max_tokens: int = 1024
    summary_bullet_points_limit: int = 15

    # ── Flashcard ────────────────────────────────────────────────────────────
    flashcard_max_per_topic: int = 20

    # ── Quiz ─────────────────────────────────────────────────────────────────
    quiz_default_difficulty: str = "medium"
    quiz_mcq_count: int = 10
    quiz_true_false_count: int = 5
    quiz_fill_blank_count: int = 5
    quiz_short_answer_count: int = 3
    quiz_long_answer_count: int = 2
    quiz_blooms_taxonomy: bool = True

    # ── Study Planner ────────────────────────────────────────────────────────
    planner_default_daily_hours: int = 4
    planner_pomodoro_work_minutes: int = 25
    planner_pomodoro_break_minutes: int = 5
    planner_spaced_repetition: bool = True

    # ── Exam Prediction ──────────────────────────────────────────────────────
    exam_prediction_confidence_threshold: float = 0.70
    exam_prediction_top_topics: int = 10

    # ── Analytics ────────────────────────────────────────────────────────────
    analytics_score_history_days: int = 30
    analytics_learning_velocity_window: int = 7

    # ── Dashboard ────────────────────────────────────────────────────────────
    dashboard_chart_theme: str = "light"
    dashboard_refresh_interval_seconds: int = 60

    # ── AI Tutor ─────────────────────────────────────────────────────────────
    tutor_default_mode: str = "beginner"
    tutor_max_context_turns: int = 20

    # ── Notifications ────────────────────────────────────────────────────────
    notification_email_enabled: bool = False
    notification_smtp_host: str = "smtp.gmail.com"
    notification_smtp_port: int = 587
    notification_smtp_user: str = ""
    notification_smtp_password: str = ""

    # ── App ──────────────────────────────────────────────────────────────────
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8080
    app_secret_key: str = "change-me"
    app_debug: bool = True
    log_level: str = "INFO"

    # ── Database ─────────────────────────────────────────────────────────────
    database_url: str = "postgresql://user:password@localhost:5432/smart_study_db"
    redis_url: str = "redis://localhost:6379/0"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
