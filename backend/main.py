"""FastAPI application for KisanMitra AI: Multimodal Crop Disease Detection & Telugu Voice Advisory."""

import io
from typing import Optional

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, UnidentifiedImageError

from backend.config import APP_TITLE, APP_VERSION, FRONTEND_DIR
from backend.ml.classifier import CropDiseaseClassifier
from backend.ml.disease_catalog import list_catalog_summary
from backend.rag.retriever import AgriculturalRAGRetriever
from backend.schemas import (
    AdvisoryQueryRequest,
    AdvisoryQueryResponse,
    DiagnosisResponse,
    HealthResponse,
    TTSRequest,
)
from backend.speech.voice_service import VoiceService

app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
    description="Offline-capable Multimodal Crop Disease Detection (Grad-CAM) & Telugu Voice Advisory System",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

classifier = CropDiseaseClassifier()
rag_retriever = AgriculturalRAGRetriever()
voice_service = VoiceService()


@app.get("/api/health", response_model=HealthResponse)
def health_check():
    return {
        "status": "ok",
        "app": APP_TITLE,
        "version": APP_VERSION,
        "capabilities": {
            "vision_backend": classifier.backend_name,
            "rag_backend": rag_retriever.backend_name,
            "stt_backend": voice_service.stt_backend,
            "tts_backend": voice_service.tts_backend,
            "offline_pwa": True,
        },
    }


@app.get("/api/catalog")
def get_disease_catalog():
    return {"items": list_catalog_summary()}


@app.get("/api/knowledge")
def get_knowledge_base():
    return {"documents": rag_retriever.documents}


@app.post("/api/diagnose", response_model=DiagnosisResponse)
async def diagnose_leaf(
    image: UploadFile = File(...),
    question: Optional[str] = Form(None),
    crop_hint: Optional[str] = Form(None),
    language: str = Form("te"),
    include_audio: bool = Form(True),
):
    raw_bytes = await image.read()
    if not raw_bytes:
        raise HTTPException(status_code=400, detail="Uploaded image file is empty.")

    try:
        pil_img = Image.open(io.BytesIO(raw_bytes)).convert("RGB")
    except UnidentifiedImageError as exc:
        raise HTTPException(status_code=400, detail="Invalid image format. Please upload JPG or PNG.") from exc

    result = classifier.predict(pil_img, crop_hint=crop_hint, text_hint=question)
    pred = result["prediction"]
    advisory = result["advisory"]

    question_answered_te = None
    question_answered_en = None
    if question and question.strip():
        rag_ans = rag_retriever.answer_query(
            query=question.strip(),
            disease_id=pred["disease_id"],
            crop=pred["crop_en"],
            language=language,
        )
        question_answered_te = rag_ans["answer_te"]
        question_answered_en = rag_ans["answer_en"]

    audio_b64 = None
    audio_mime = None
    if include_audio:
        spoken_text = (
            question_answered_te
            if question_answered_te and language.startswith("te")
            else f"{pred['crop_te']}లో {pred['disease_te']} గుర్తించబడింది. {advisory['summary_te']} చికిత్స: {advisory['treatment_chemical_te'][0]}"
            if language.startswith("te")
            else f"Detected {pred['disease_en']} on {pred['crop_en']}. {advisory['summary_en']} Treatment: {advisory['treatment_en'][0]}"
        )
        audio_b64, audio_mime, _ = voice_service.synthesize_speech(spoken_text, language=language)

    result["question_answered_te"] = question_answered_te
    result["question_answered_en"] = question_answered_en
    result["audio_base64"] = audio_b64
    result["audio_mime"] = audio_mime
    return result


@app.post("/api/advisory", response_model=AdvisoryQueryResponse)
def query_advisory(payload: AdvisoryQueryRequest):
    rag_res = rag_retriever.answer_query(
        query=payload.query,
        disease_id=payload.disease_id,
        crop=payload.crop,
        language=payload.language,
    )
    audio_b64 = None
    audio_mime = None
    if payload.include_audio:
        spoken = rag_res["answer_te"] if payload.language.startswith("te") else rag_res["answer_en"]
        audio_b64, audio_mime, _ = voice_service.synthesize_speech(spoken, language=payload.language)

    rag_res["audio_base64"] = audio_b64
    rag_res["audio_mime"] = audio_mime
    return rag_res


@app.post("/api/transcribe")
async def transcribe_voice(
    audio: UploadFile = File(...),
    language: str = Form("te"),
):
    raw = await audio.read()
    if not raw:
        raise HTTPException(status_code=400, detail="Audio file is empty.")
    suffix = "." + (audio.filename.split(".")[-1] if audio.filename and "." in audio.filename else "webm")
    return JSONResponse(voice_service.transcribe_audio(raw, suffix=suffix, language=language))


@app.post("/api/tts")
def synthesize_tts(payload: TTSRequest):
    audio_b64, audio_mime, backend = voice_service.synthesize_speech(payload.text, language=payload.language)
    return {
        "audio_base64": audio_b64,
        "audio_mime": audio_mime,
        "backend": backend,
    }


# Serve PWA frontend static assets
if FRONTEND_DIR.exists():
    @app.get("/")
    def serve_index():
        return FileResponse(FRONTEND_DIR / "index.html")

    @app.get("/manifest.json")
    def serve_manifest():
        return FileResponse(FRONTEND_DIR / "manifest.json", media_type="application/manifest+json")

    @app.get("/sw.js")
    def serve_sw():
        return FileResponse(FRONTEND_DIR / "sw.js", media_type="application/javascript")

    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")
