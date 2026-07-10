import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.config import get_settings
from app.api.orchestrator_routes import router as orchestrator_router
from app.api.ingestion_routes import router as ingestion_router
from app.api.knowledge_routes import router as knowledge_router
from app.api.study_routes import router as study_router
from app.api.assessment_routes import router as assessment_router
from app.api.analytics_routes import router as analytics_router

settings = get_settings()

logging.basicConfig(level=getattr(logging, settings.log_level.upper(), logging.INFO))
logger = logging.getLogger(__name__)

app = FastAPI(
    title="SmartStudyGenerator",
    description="17-Agent AI Study Assistant powered by IBM watsonx",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Register all agent routers ─────────────────────────────────────────────
app.include_router(orchestrator_router)
app.include_router(ingestion_router)
app.include_router(knowledge_router)
app.include_router(study_router)
app.include_router(assessment_router)
app.include_router(analytics_router)


# ── Serve frontend UI ─────────────────────────────────────────────────────
app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", tags=["UI"])
def root():
    return FileResponse("app/static/index.html")


@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "ok",
        "watsonx_configured": bool(settings.watsonx_api_key),
        "orchestrate_enabled": settings.ibm_orchestrate_enabled,
        "stt_enabled": settings.watson_stt_enabled,
        "env": settings.app_env,
    }
