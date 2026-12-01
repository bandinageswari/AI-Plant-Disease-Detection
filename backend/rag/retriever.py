"""Hybrid RAG Retriever: Sentence-Transformers + FAISS when installed, with fast offline BM25/TF-IDF fallback."""

import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional

from backend.config import FAISS_INDEX_DIR, KNOWLEDGE_BASE_PATH
from backend.ml.disease_catalog import DISEASE_CATALOG


def _tokenize(text: str) -> List[str]:
    return re.findall(r"[\w\u0C00-\u0C7F]+", text.lower())


class AgriculturalRAGRetriever:
    """Retrieves relevant Telugu/English agricultural advisory chunks for farmer queries."""

    def __init__(self, kb_path: Path = KNOWLEDGE_BASE_PATH, faiss_dir: Path = FAISS_INDEX_DIR):
        self.kb_path = kb_path
        self.faiss_dir = faiss_dir
        self.documents: List[dict] = self._load_documents()
        self.backend_name = "offline-bm25-rag"
        self._faiss_store = None
        self._try_load_faiss()

    def _load_documents(self) -> List[dict]:
        with open(self.kb_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _try_load_faiss(self) -> None:
        if not self.faiss_dir.exists():
            return
        try:
            from langchain_community.vectorstores import FAISS
            from langchain_community.embeddings import HuggingFaceEmbeddings

            embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
            self._faiss_store = FAISS.load_local(
                str(self.faiss_dir),
                embeddings,
                allow_dangerous_deserialization=True,
            )
            self.backend_name = "langchain-faiss-minilm"
        except Exception:
            self._faiss_store = None
            self.backend_name = "offline-bm25-rag"

    def _bm25_search(self, query: str, disease_id: Optional[str] = None, crop: Optional[str] = None, top_k: int = 3) -> List[dict]:
        q_tokens = _tokenize(query)
        doc_tokens_list = []
        for doc in self.documents:
            combined = " ".join([
                doc.get("title_te", ""),
                doc.get("title_en", ""),
                doc.get("content_te", ""),
                doc.get("content_en", ""),
                " ".join(doc.get("keywords", [])),
                doc.get("crop", ""),
            ])
            doc_tokens_list.append(_tokenize(combined))

        n_docs = len(self.documents)
        avg_dl = sum(len(t) for t in doc_tokens_list) / max(n_docs, 1)
        df: Counter = Counter()
        for toks in doc_tokens_list:
            df.update(set(toks))

        k1, b = 1.5, 0.75
        scored = []
        for idx, doc in enumerate(self.documents):
            toks = doc_tokens_list[idx]
            tf = Counter(toks)
            dl = len(toks)
            score = 0.0
            for qt in q_tokens:
                if qt not in tf:
                    continue
                idf = math.log((n_docs - df[qt] + 0.5) / (df[qt] + 0.5) + 1.0)
                num = tf[qt] * (k1 + 1)
                den = tf[qt] + k1 * (1 - b + b * dl / max(avg_dl, 1.0))
                score += idf * (num / max(den, 1e-6))

            # Strong contextual boost when leaf image already identified a disease
            if disease_id and doc.get("disease_id") == disease_id:
                score += 4.5
            if crop and crop.lower() in doc.get("crop", "").lower():
                score += 1.5

            scored.append((score, doc))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [doc for s, doc in scored[:top_k] if s > 0 or disease_id]

    def answer_query(
        self,
        query: str,
        disease_id: Optional[str] = None,
        crop: Optional[str] = None,
        language: str = "te",
    ) -> Dict:
        retrieved: List[dict] = []
        if self._faiss_store is not None:
            try:
                docs = self._faiss_store.similarity_search(query, k=3)
                doc_ids = {d.metadata.get("id") for d in docs}
                retrieved = [d for d in self.documents if d["id"] in doc_ids]
            except Exception:
                retrieved = []

        if not retrieved:
            retrieved = self._bm25_search(query, disease_id=disease_id, crop=crop, top_k=3)

        if not retrieved:
            retrieved = [self.documents[-1]]

        primary = retrieved[0]
        matched_id = disease_id or primary.get("disease_id")

        # Synthesize rich, farmer-friendly Telugu & English response
        q_lower = query.lower()
        wants_organic = any(w in q_lower for w in ["సేంద్రియ", "organic", "natural", "వేప", "neem", "chemical vaddu"])
        wants_prevention = any(w in q_lower for w in ["రాకుండా", "నివారణ", "prevent", "precaution", "జాగ్రత్త"])

        if matched_id and matched_id in DISEASE_CATALOG:
            cat = DISEASE_CATALOG[matched_id]
            parts_te = [f"🌾 **{cat['crop_te']} - {cat['disease_te']}**: {cat['summary_te']}"]
            parts_en = [f"{cat['crop_en']} - {cat['disease_en']}: {cat['summary_en']}"]

            if wants_organic:
                parts_te.append("🌿 సేంద్రియ చికిత్స: " + " ".join(cat["treatment_organic_te"]))
            elif wants_prevention:
                parts_te.append("🛡️ ముందస్తు నివారణ: " + " ".join(cat["prevention_te"]))
            else:
                parts_te.append("💊 చికిత్స: " + " ".join(cat["treatment_chemical_te"]))
                parts_te.append("🌿 సేంద్రియ ప్రత్యామ్నాయం: " + " ".join(cat["treatment_organic_te"]))
                parts_te.append("🛡️ నివారణ: " + cat["prevention_te"][0])

            parts_en.append("Treatment: " + " ".join(cat["treatment_en"]))
            parts_en.append("Prevention: " + " ".join(cat["prevention_en"]))

            answer_te = "\n\n".join(parts_te)
            answer_en = "\n\n".join(parts_en)
        else:
            answer_te = "\n\n".join(d["content_te"] for d in retrieved[:2])
            answer_en = "\n\n".join(d["content_en"] for d in retrieved[:2])

        sources = [
            {
                "id": d["id"],
                "title_te": d["title_te"],
                "title_en": d["title_en"],
                "source": d["source"],
            }
            for d in retrieved
        ]

        return {
            "query": query,
            "matched_disease_id": matched_id,
            "answer_te": answer_te,
            "answer_en": answer_en,
            "sources": sources,
            "retriever_backend": self.backend_name,
        }
