import json
import urllib.request
from pathlib import Path

# RAG: Retrieval-Augmented Generation.
# LLM: Large Language Model.
# EEG: Electroencephalography.
#
# Purpose:
# Compare answers with and without retrieved evidence
# under the same model settings.

question = "How many EEG channels were used, and what was the sampling frequency?"

results = json.loads(
    Path("rag_index/tfidf_retrieval.json").read_text(
        encoding="utf-8"
    )
)

best = results[0]

if best["cosine_similarity"] <= 0:
    raise SystemExit("Insufficient documentary evidence.")

context = best["content"]

instruction = """
Answer in one sentence. Do not explain your reasoning.
Do not invent information.
If information is insufficient, say so.
"""

prompt_without_rag = f"""
{instruction}

Question: {question}
"""

prompt_with_rag = f"""
{instruction}

Use the following documentary evidence.
End your answer with the exact source identifier in brackets.

Source: {best["chunk_id"]}

Evidence:
{context}

Question: {question}
"""

def generate(prompt):

    payload = {
        "model": "qwen2.5:0.5b",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0,
            "num_predict": 128,
            "num_ctx": 2048,
            "num_gpu": 0,
            "seed": 42
        }
    }

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(
        request, timeout=180
    ) as response:

        result = json.loads(
            response.read().decode("utf-8")
        )

    return {
        "model_called": True,
        "request": payload,
        "answer": result["response"],
        "raw_response": result
    }

without_rag = generate(prompt_without_rag)
with_rag = generate(prompt_with_rag)

evidence = {
    "question": question,
    "expected_answer": {
        "eeg_channels": 64,
        "sampling_frequency_hz": 160
    },
    "retrieved_chunk": best,
    "without_rag": without_rag,
    "with_rag": with_rag
}

Path("rag_index/rag_comparison.json").write_text(
    json.dumps(evidence, indent=2),
    encoding="utf-8"
)

print("===== RAG COMPARATIVE EVALUATION =====")
print("Question:", question)

print("\nWITHOUT RAG:")
print(without_rag["answer"])

print("\nWITH RAG:")
print(with_rag["answer"])

print("\n===== DOCUMENTARY EVIDENCE =====")
print("Source:", best["source_file"])
print("Chunk:", best["chunk_id"])
print("Cosine similarity:", best["cosine_similarity"])
print("Model called:", with_rag["model_called"])

print("\nEvidence saved: rag_index/rag_comparison.json")


