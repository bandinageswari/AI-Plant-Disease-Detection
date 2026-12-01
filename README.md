# 🌾 KisanMitra AI — Multimodal Crop Disease Detection & Telugu Voice Advisory (Offline-Capable)

**KisanMitra AI** helps farmers detect crop diseases early from a leaf photo, understand *why* the AI made its decision using **Grad-CAM** visual explanations, and receive clear **Telugu voice & text advisories** (organic, chemical dosage, and prevention steps) powered by **Multilingual RAG** — even in low/no-internet rural areas via an **offline-capable PWA** and **TFLite edge export pipeline**.

## Key Features
- **Multimodal Crop Diagnosis (`/api/diagnose`)**: Combines leaf image pathology analysis (EfficientNet-B0 / OpenCV lesion-attention fallback) with Telugu/English voice or text question fusion.
- **Grad-CAM Visual Explainability**: Produces both raw heatmap and leaf-overlay visualizations highlighting diseased zones (`affected_area_pct`) with plain-language Telugu explanations.
- **Telugu Voice Input & Output**: Supports Web Speech API (`te-IN`) + server-side **Whisper** STT (`/api/transcribe`) and **gTTS / Coqui TTS** Telugu audio synthesis (`/api/tts`) with automatic browser SpeechSynthesis fallback offline.
- **Agriculture RAG (`/api/advisory`)**: Uses **LangChain + FAISS + Sentence-Transformers** (`paraphrase-multilingual-MiniLM-L12-v2`) when built, with a built-in zero-dependency **BM25 Telugu/English retriever** for instant offline use.
- **Offline-Capable Mobile-First PWA**: Service Worker (`sw.js`) caches the app shell and Telugu advisory database, and performs client-side Canvas edge diagnosis + Grad-CAM heatmaps when offline.
- **Training & TFLite Mobile Export (`training/`)**: Includes PyTorch/`timm` training scripts for PlantVillage/PlantDoc and ONNX → INT8 quantized TFLite export for Flutter / React Native.

## Quick Start (Local)
```powershell
# 1. Activate virtual environment & install core dependencies
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 2. Run FastAPI server (serves both API & PWA UI)
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --port 8000
```
Open `http://localhost:8000` in your browser (or `http://localhost:8000/docs` for Swagger API docs).

## Run Automated Tests
```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Optional: Full ML Training, Whisper & FAISS Stack
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-ml.txt
python training/build_rag_index.py
python training/train_efficientnet.py --data-dir data/plantvillage --epochs 12
python training/export_tflite.py --checkpoint models/efficientnet_b0_kisanmitra.pth
```

## Docker Deployment
```bash
docker compose up --build
```
