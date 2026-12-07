
import json
import time
import urllib.request

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent

MODEL = "qwen2.5:0.5b"

OPTIONS = {
    "temperature": 0,
    "seed": 42,
    "num_ctx": 2048,
    "num_predict": 128,
    "num_gpu": 0
}

def retrieve(question):

    chunks = json.loads(
        (ROOT / "rag_index/chunks.json").read_text(
            encoding="utf-8"
        )
    )

    vectorizer = TfidfVectorizer(
        stop_words="english",
        smooth_idf=True,
        sublinear_tf=False,
        norm="l2"
    )

    matrix = vectorizer.fit_transform([
        c["section"] + " " + c["content"]
        for c in chunks
    ])

    start = time.perf_counter()

    scores = cosine_similarity(
        vectorizer.transform([question]),
        matrix
    ).flatten()

    position = int(scores.argmax())

    return {
        "chunk": chunks[position],
        "similarity": float(scores[position]),
        "retrieval_ms": (
            time.perf_counter() - start
        ) * 1000
    }

def answer_question(question):

    start = time.perf_counter()

    evidence = retrieve(question)
    chunk = evidence["chunk"]

    if evidence["similarity"] <= 0:

        return {
            "question": question,
            "response": "Insufficient documentary evidence.",
            "model_called": False,
            "source": None,
            "similarity": evidence["similarity"],
            "elapsed_s": time.perf_counter() - start
        }

    prompt = (
        "Answer in one sentence.\n"
        "Do not explain your reasoning.\n"
        "Do not invent information.\n"
        "If information is insufficient, say so.\n\n"
        "Use the following documentary evidence.\n"
        "End your answer with the exact source identifier in brackets.\n\n"
        + "Source: " + chunk["chunk_id"] + "\n\n"
        + "Evidence:\n" + chunk["content"] + "\n\n"
        + "Question: " + question
    )

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "keep_alive": "10m",
        "options": OPTIONS
    }

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(
        request, timeout=300
    ) as response:

        raw = json.loads(response.read())

    return {
        "question": question,
        "response": raw.get("response", ""),
        "model_called": True,
        "source": chunk["chunk_id"],
        "evidence": chunk["content"],
        "similarity": evidence["similarity"],
        "retrieval_ms": evidence["retrieval_ms"],
        "elapsed_s": time.perf_counter() - start,
        "payload": payload,
        "raw_response": raw
    }
