"""Automated end-to-end tests for KisanMitra AI FastAPI endpoints, Grad-CAM, and Telugu RAG."""

import io
import numpy as np
from fastapi.testclient import TestClient
from PIL import Image, ImageDraw

from backend.main import app

client = TestClient(app)


def _make_synthetic_leaf(diseased: bool = True) -> bytes:
    img = Image.new("RGB", (256, 256), (242, 245, 240))
    draw = ImageDraw.Draw(img)
    draw.ellipse([48, 30, 208, 226], fill=(48, 138, 62))
    if diseased:
        draw.ellipse([90, 80, 145, 115], fill=(115, 62, 28))
        draw.ellipse([115, 130, 172, 168], fill=(225, 185, 35))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def test_health_and_frontend():
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert body["capabilities"]["offline_pwa"] is True

    ui_res = client.get("/")
    assert ui_res.status_code == 200
    assert "KisanMitra AI" in ui_res.text


def test_catalog_and_knowledge():
    cat_res = client.get("/api/catalog")
    assert cat_res.status_code == 200
    assert len(cat_res.json()["items"]) >= 10

    kb_res = client.get("/api/knowledge")
    assert kb_res.status_code == 200
    assert len(kb_res.json()["documents"]) >= 10


def test_diagnose_diseased_leaf_with_telugu_question():
    img_bytes = _make_synthetic_leaf(diseased=True)
    res = client.post(
        "/api/diagnose",
        files={"image": ("leaf.png", img_bytes, "image/png")},
        data={
            "question": "నా వరి ఆకులపై మచ్చలు ఉన్నాయి, ఏ మందు వాడాలి?",
            "crop_hint": "Rice",
            "language": "te",
            "include_audio": "false",
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert "rice" in body["prediction"]["disease_id"]
    assert body["prediction"]["is_healthy"] is False
    assert len(body["gradcam"]["overlay_base64"]) > 100
    assert len(body["gradcam"]["heatmap_base64"]) > 100
    assert body["gradcam"]["affected_area_pct"] > 0.0
    assert body["question_answered_te"] is not None
    assert len(body["advisory"]["treatment_chemical_te"]) >= 1


def test_diagnose_healthy_leaf():
    img_bytes = _make_synthetic_leaf(diseased=False)
    res = client.post(
        "/api/diagnose",
        files={"image": ("healthy.png", img_bytes, "image/png")},
        data={"crop_hint": "Rice", "language": "te", "include_audio": "false"},
    )
    assert res.status_code == 200
    body = res.json()
    assert body["prediction"]["is_healthy"] is True


def test_advisory_rag_and_tts():
    res = client.post(
        "/api/advisory",
        json={
            "query": "మిరప బూడిద తెగులుకు సేంద్రియ చికిత్స చెప్పండి",
            "language": "te",
            "include_audio": False,
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["matched_disease_id"] == "chilli_powdery_mildew"
    assert "గంధకం" in body["answer_te"] or "Sulphur" in body["answer_te"]

    tts_res = client.post(
        "/api/tts",
        json={"text": "వరి అగ్గితెగులు నివారణ", "language": "te"},
    )
    assert tts_res.status_code == 200
    assert "backend" in tts_res.json()
