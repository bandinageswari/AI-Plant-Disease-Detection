"""Pydantic schemas for KisanMitra AI API requests and responses."""

from typing import List, Optional
from pydantic import BaseModel, Field


class DiseasePrediction(BaseModel):
    disease_id: str
    crop_en: str
    crop_te: str
    disease_en: str
    disease_te: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    severity: str
    severity_te: str
    is_healthy: bool


class GradCAMResult(BaseModel):
    heatmap_base64: str
    overlay_base64: str
    affected_area_pct: float
    explanation_en: str
    explanation_te: str


class AdvisoryDetails(BaseModel):
    summary_te: str
    summary_en: str
    symptoms_te: List[str]
    symptoms_en: List[str]
    treatment_organic_te: List[str]
    treatment_chemical_te: List[str]
    treatment_en: List[str]
    prevention_te: List[str]
    prevention_en: List[str]
    rag_sources: List[str]


class DiagnosisResponse(BaseModel):
    prediction: DiseasePrediction
    top_predictions: List[DiseasePrediction]
    gradcam: GradCAMResult
    advisory: AdvisoryDetails
    model_backend: str
    question_answered_te: Optional[str] = None
    question_answered_en: Optional[str] = None
    audio_base64: Optional[str] = None
    audio_mime: Optional[str] = None


class AdvisoryQueryRequest(BaseModel):
    query: str = Field(..., min_length=2, description="Farmer question in Telugu, Tenglish, or English")
    disease_id: Optional[str] = Field(None, description="Optional detected disease ID for contextual RAG")
    crop: Optional[str] = Field(None, description="Optional crop name")
    language: str = Field("te", description="Preferred output language: te or en")
    include_audio: bool = Field(True, description="Whether to synthesize Telugu TTS audio")


class AdvisoryQueryResponse(BaseModel):
    query: str
    matched_disease_id: Optional[str] = None
    answer_te: str
    answer_en: str
    sources: List[dict]
    retriever_backend: str
    audio_base64: Optional[str] = None
    audio_mime: Optional[str] = None


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)
    language: str = Field("te")


class HealthResponse(BaseModel):
    status: str
    app: str
    version: str
    capabilities: dict
