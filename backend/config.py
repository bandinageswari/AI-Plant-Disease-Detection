"""Configuration settings for KisanMitra AI."""

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = BASE_DIR / "backend"
FRONTEND_DIR = BASE_DIR / "frontend"
MODELS_DIR = BASE_DIR / "models"
KNOWLEDGE_BASE_PATH = BACKEND_DIR / "rag" / "knowledge_base.json"
FAISS_INDEX_DIR = MODELS_DIR / "faiss_index"
MODEL_WEIGHTS_PATH = Path(
    os.getenv("KISANMITRA_MODEL_WEIGHTS", str(MODELS_DIR / "efficientnet_b0_kisanmitra.pth"))
)
WHISPER_MODEL_SIZE = os.getenv("KISANMITRA_WHISPER_MODEL", "small")
DEFAULT_LANGUAGE = "te"
APP_TITLE = "KisanMitra AI"
APP_VERSION = "1.0.0"
