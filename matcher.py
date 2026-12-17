"""Core logic: text extraction, chunking, skill gaps, semantic score, retrieval."""
import re
import uuid
from functools import lru_cache

SKILLS = ["python", "sql", "pandas", "numpy", "scikit-learn", "machine learning",
          "deep learning", "nlp", "llm", "rag", "tensorflow", "pytorch", "git",
          "docker", "fastapi", "streamlit", "power bi", "tableau", "excel", "statistics"]


def read_pdf(file):
    from pypdf import PdfReader
    return "\n".join(page.extract_text() or "" for page in PdfReader(file).pages)


def chunk(text, size=60, overlap=15):
    words = text.split()
    return [" ".join(words[i:i + size])
            for i in range(0, max(len(words) - overlap, 1), size - overlap) if words]


def find_skills(text):
    low = " ".join(text.lower().split())
    return {s for s in SKILLS
            if re.search(rf"(?<![a-z0-9]){re.escape(s)}(?![a-z0-9])", low)}


@lru_cache(maxsize=1)
def model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2")


def embed(texts):
    return model().encode(texts, normalize_embeddings=True)


def match_score(resume, job):
    """Average best similarity between each job requirement and any resume chunk."""
    needs = [p.strip() for p in re.split(r"[\n.;]+", job) if len(p.split()) > 2] or [job]
    sims = embed(needs) @ embed(chunk(resume)).T
    return round(float(sims.max(axis=1).clip(0, 1).mean()) * 100, 1)


def build_index(resume):
    import chromadb
    col = chromadb.EphemeralClient().create_collection(f"r-{uuid.uuid4().hex}")
    parts = chunk(resume)
    col.add(ids=[str(i) for i in range(len(parts))], documents=parts,
            embeddings=embed(parts).tolist())
    return col


def retrieve(col, question, k=3):
    res = col.query(query_embeddings=embed([question]).tolist(), n_results=min(k, col.count()))
    return res["documents"][0]
