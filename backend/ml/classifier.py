"""Leaf disease classifier using PyTorch/EfficientNet when weights exist, with HSV/texture CV fallback."""

from pathlib import Path
from typing import List, Optional, Tuple

import cv2
import numpy as np
from PIL import Image

from backend.config import MODEL_WEIGHTS_PATH
from backend.ml.disease_catalog import DISEASE_CATALOG
from backend.ml.gradcam import build_gradcam_result, compute_pytorch_gradcam

CLASS_IDS: List[str] = list(DISEASE_CATALOG.keys())


class CropDiseaseClassifier:
    """Multimodal-ready crop leaf classifier with Grad-CAM support."""

    def __init__(self, weights_path: Path = MODEL_WEIGHTS_PATH):
        self.weights_path = weights_path
        self.model = None
        self.target_layer = None
        self.device = "cpu"
        self.backend_name = "opencv-lesion-cv-v1"
        self._try_load_pytorch_model()

    def _try_load_pytorch_model(self) -> None:
        if not self.weights_path.exists():
            return
        try:
            import torch
            import timm

            self.device = "cuda" if torch.cuda.is_available() else "cpu"
            checkpoint = torch.load(self.weights_path, map_location=self.device)
            arch = checkpoint.get("arch", "efficientnet_b0")
            num_classes = len(checkpoint.get("class_ids", CLASS_IDS))
            model = timm.create_model(arch, pretrained=False, num_classes=num_classes)
            model.load_state_dict(checkpoint["state_dict"])
            model.to(self.device)
            model.eval()
            self.model = model
            # EfficientNet conv_head / last conv block
            self.target_layer = getattr(model, "conv_head", None) or list(model.modules())[-2]
            self.backend_name = f"pytorch-{arch}"
        except Exception:
            self.model = None
            self.backend_name = "opencv-lesion-cv-v1"

    def _extract_image_features(self, rgb: np.ndarray) -> dict:
        hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).astype(np.float32)
        h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]

        # Ignore bright white background if present
        non_bg = ~((s < 20) & (v > 225))
        total_px = float(np.maximum(np.sum(non_bg), 1))

        green_ratio = float(np.sum(((h >= 34) & (h <= 88) & (s >= 35)) & non_bg) / total_px)
        yellow_halo = float(np.sum(((h >= 20) & (h <= 35) & (s >= 40) & (v >= 80)) & non_bg) / total_px)
        brown_spots = float(
            np.sum((((h >= 2) & (h <= 24) & (s >= 35)) | ((v < 70) & (s >= 20))) & non_bg) / total_px
        )
        white_powdery = float(np.sum(((s <= 48) & (v >= 165)) & non_bg) / total_px)

        gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        edge_density = float(np.mean(cv2.Canny(gray, 60, 150) > 0))

        return {
            "green_ratio": green_ratio,
            "yellow_halo": yellow_halo,
            "brown_spots": brown_spots,
            "white_powdery": white_powdery,
            "edge_density": edge_density,
        }

    def _heuristic_scores(
        self,
        rgb: np.ndarray,
        crop_hint: Optional[str] = None,
        text_hint: Optional[str] = None,
    ) -> List[Tuple[str, float]]:
        feats = self._extract_image_features(rgb)
        hint_text = f"{crop_hint or ''} {text_hint or ''}".lower()

        raw_scores = {}
        for cid, meta in DISEASE_CATALOG.items():
            sig = meta["visual_signature"]
            # Distance between observed HSV pathology ratios and signature prototype
            dist = (
                1.4 * abs(feats["green_ratio"] - sig["green_ratio"])
                + 1.3 * abs(min(feats["brown_spots"] * 2.2, 1.0) - sig["brown_spots"])
                + 1.2 * abs(min(feats["yellow_halo"] * 2.4, 1.0) - sig["yellow_halo"])
                + 1.4 * abs(min(feats["white_powdery"] * 2.2, 1.0) - sig["white_powdery"])
            )
            score = max(0.05, 2.5 - dist)

            # Healthy boost only when leaf is overwhelmingly green with virtually no lesions or symptom hints
            has_lesions = (
                feats["brown_spots"] > 0.035
                or feats["yellow_halo"] > 0.04
                or feats["white_powdery"] > 0.04
            )
            has_symptom_hint = any(
                kw in hint_text
                for kw in ["మచ్చ", "బూడిద", "ముడత", "తెగులు", "blight", "blast", "spot", "curl", "mildew"]
            )
            if meta["is_healthy"]:
                if feats["green_ratio"] > 0.80 and not has_lesions and not has_symptom_hint:
                    score += 1.5
                elif has_lesions or has_symptom_hint:
                    score *= 0.25

            # Crop & symptom text/voice fusion boost (Multimodal fusion!)
            crop_tokens = [meta["crop_en"].lower().split()[0], meta["crop_te"].split()[0].lower()]
            if any(tok in hint_text for tok in crop_tokens):
                score += 1.25
            if "వరి" in hint_text or "paddy" in hint_text or "rice" in hint_text:
                if "rice" in cid:
                    score += 1.1
            if "టమాటా" in hint_text or "tomato" in hint_text:
                if "tomato" in cid:
                    score += 1.1
            if "మిరప" in hint_text or "chilli" in hint_text or "mirchi" in hint_text:
                if "chilli" in cid:
                    score += 1.1
            if "ప్రత్తి" in hint_text or "cotton" in hint_text or "patti" in hint_text:
                if "cotton" in cid:
                    score += 1.1
            if "మొక్కజొన్న" in hint_text or "maize" in hint_text or "corn" in hint_text:
                if "maize" in cid:
                    score += 1.1
            if "బూడిద" in hint_text or "white" in hint_text or "powder" in hint_text:
                if "powdery" in cid:
                    score += 0.9
            if "ముడత" in hint_text or "curl" in hint_text:
                if "curl" in cid:
                    score += 0.9
            if "మచ్చ" in hint_text or "blight" in hint_text or "blast" in hint_text or "spot" in hint_text:
                if "blight" in cid or "blast" in cid or "spot" in cid:
                    score += 0.55

            raw_scores[cid] = score

        # Softmax normalization
        vals = np.array(list(raw_scores.values()), dtype=np.float64)
        exp_vals = np.exp((vals - np.max(vals)) * 1.35)
        probs = exp_vals / np.sum(exp_vals)
        ranked = sorted(
            zip(raw_scores.keys(), probs.tolist()),
            key=lambda x: x[1],
            reverse=True,
        )
        return ranked

    def predict(
        self,
        pil_image: Image.Image,
        crop_hint: Optional[str] = None,
        text_hint: Optional[str] = None,
    ) -> dict:
        rgb_224 = np.array(pil_image.convert("RGB").resize((224, 224)), dtype=np.uint8)
        cam_map = None

        if self.model is not None:
            try:
                import torch
                from torchvision import transforms

                tfm = transforms.Compose([
                    transforms.Resize((224, 224)),
                    transforms.ToTensor(),
                    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
                ])
                tensor = tfm(pil_image.convert("RGB")).unsqueeze(0).to(self.device)
                with torch.no_grad():
                    logits = self.model(tensor)
                    probs = torch.softmax(logits, dim=1)[0].cpu().numpy()
                ranked = sorted(zip(CLASS_IDS, probs.tolist()), key=lambda x: x[1], reverse=True)
                top_idx = CLASS_IDS.index(ranked[0][0])
                cam_map = compute_pytorch_gradcam(self.model, tensor, self.target_layer, class_idx=top_idx)
            except Exception:
                ranked = self._heuristic_scores(rgb_224, crop_hint=crop_hint, text_hint=text_hint)
        else:
            ranked = self._heuristic_scores(rgb_224, crop_hint=crop_hint, text_hint=text_hint)

        top_predictions = []
        for cid, conf in ranked[:3]:
            meta = DISEASE_CATALOG[cid]
            top_predictions.append({
                "disease_id": cid,
                "crop_en": meta["crop_en"],
                "crop_te": meta["crop_te"],
                "disease_en": meta["disease_en"],
                "disease_te": meta["disease_te"],
                "confidence": round(float(conf), 4),
                "severity": meta["severity"],
                "severity_te": meta["severity_te"],
                "is_healthy": meta["is_healthy"],
            })

        best = top_predictions[0]
        best_meta = DISEASE_CATALOG[best["disease_id"]]
        gradcam_dict, _ = build_gradcam_result(
            pil_image=pil_image,
            cam_map=cam_map,
            is_healthy=best["is_healthy"],
            disease_te=best["disease_te"],
            disease_en=best["disease_en"],
        )

        return {
            "prediction": best,
            "top_predictions": top_predictions,
            "gradcam": gradcam_dict,
            "model_backend": self.backend_name,
            "advisory": {
                "summary_te": best_meta["summary_te"],
                "summary_en": best_meta["summary_en"],
                "symptoms_te": best_meta["symptoms_te"],
                "symptoms_en": best_meta["symptoms_en"],
                "treatment_organic_te": best_meta["treatment_organic_te"],
                "treatment_chemical_te": best_meta["treatment_chemical_te"],
                "treatment_en": best_meta["treatment_en"],
                "prevention_te": best_meta["prevention_te"],
                "prevention_en": best_meta["prevention_en"],
                "rag_sources": best_meta["rag_sources"],
            },
        }
