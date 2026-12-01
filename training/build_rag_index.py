"""
Build a persistent FAISS vector index using Sentence-Transformers for Telugu/English RAG.

Usage:
    python training/build_rag_index.py
"""

import json
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.schema import Document

from backend.config import FAISS_INDEX_DIR, KNOWLEDGE_BASE_PATH


def main():
    with open(KNOWLEDGE_BASE_PATH, "r", encoding="utf-8") as f:
        records = json.load(f)

    docs = []
    for rec in records:
        text = (
            f"{rec['title_te']}\n{rec['title_en']}\n"
            f"{rec['content_te']}\n{rec['content_en']}\n"
            f"Crop: {rec['crop']} | Keywords: {', '.join(rec.get('keywords', []))}"
        )
        docs.append(Document(page_content=text, metadata={"id": rec["id"], "disease_id": rec.get("disease_id")}))

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    FAISS_INDEX_DIR.mkdir(parents=True, exist_ok=True)
    store = FAISS.from_documents(docs, embeddings)
    store.save_local(str(FAISS_INDEX_DIR))
    print(f"Built FAISS index with {len(docs)} documents at {FAISS_INDEX_DIR}")


if __name__ == "__main__":
    main()
