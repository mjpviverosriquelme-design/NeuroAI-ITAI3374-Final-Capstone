import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# RAG: Retrieval-Augmented Generation.
# EEG: Electroencephalography.
#
# TF-IDF: Term Frequency-Inverse Document Frequency.
# Cosine similarity: Normalized vector dot product.
#
# Purpose:
# Retrieve relevant scientific evidence before
# generating an answer with the language model.
#
# Academic reference:
# Manning, Raghavan and Schutze (2008).
# Introduction to Information Retrieval.

chunks = json.loads(
    Path("rag_index/chunks.json").read_text(
        encoding="utf-8"
    )
)

documents = [
    c["section"] + " " + c["content"]
    for c in chunks
]

question = "How many EEG channels were used, and what was the sampling frequency?"

# Transform documents into TF-IDF vectors
vectorizer = TfidfVectorizer(
    stop_words="english",
    smooth_idf=True,
    sublinear_tf=False,
    norm="l2"
)

document_vectors = vectorizer.fit_transform(documents)

# Transform the question using the same vocabulary
query_vector = vectorizer.transform([question])

# Calculate cosine similarity
scores = cosine_similarity(
    query_vector,
    document_vectors
).flatten()

results = []

for chunk, score in zip(chunks, scores):

    results.append({
        **chunk,
        "cosine_similarity": float(score)
    })

results.sort(
    key=lambda x: x["cosine_similarity"],
    reverse=True
)

print("===== TF-IDF AND COSINE SIMILARITY =====")
print("Question:", question)
print("Total chunks:", len(chunks))
print("Vocabulary size:", len(vectorizer.vocabulary_))

for result in results:
    print(
        result["chunk_id"],
        result["section"],
        round(result["cosine_similarity"], 6)
    )

print("\n===== RETRIEVED EVIDENCE =====")

if results[0]["cosine_similarity"] > 0:
    print(results[0]["content"])
    print("Source:", results[0]["source_file"])
else:
    print("Insufficient documentary evidence.")

Path("rag_index/tfidf_retrieval.json").write_text(
    json.dumps(results, indent=2),
    encoding="utf-8"
)

