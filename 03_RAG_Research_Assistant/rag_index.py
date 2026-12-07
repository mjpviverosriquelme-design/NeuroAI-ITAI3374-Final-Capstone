import re
import json
from pathlib import Path

# Chunking: Divide documents into meaningful sections.
# Indexing: Organize terms for efficient retrieval.
# Purpose: Retrieve relevant EEG research evidence
# before generating an answer with the LLM.

document = Path("rag_documents/D01_EEG.txt")
text = document.read_text(encoding="utf-8-sig")

sections = [
    "DEFINITION",
    "SCIENTIFIC IMPORTANCE",
    "APPLICATION IN NEUROAI",
    "EXPERIMENTAL DATASET",
    "SOURCES"
]

pattern = r"(?m)^(" + "|".join(sections) + r")\s*$"
parts = re.split(pattern, text)

chunks = []
index = {}

for i in range(1, len(parts), 2):

    chunk_id = f"D01_C{len(chunks)+1:02d}"

    chunk = {
        "chunk_id": chunk_id,
        "document_id": "D01",
        "section": parts[i].strip(),
        "content": parts[i+1].strip(),
        "source_file": document.name
    }

    chunks.append(chunk)

    terms = set(re.findall(
        r"\b\w+\b",
        (chunk["section"] + " " + chunk["content"]).lower()
    ))

    for term in terms:
        index.setdefault(term, []).append(chunk_id)

output = Path("rag_index")
output.mkdir(exist_ok=True)

(output / "chunks.json").write_text(
    json.dumps(chunks, indent=2),
    encoding="utf-8"
)

(output / "search_index.json").write_text(
    json.dumps(index, indent=2),
    encoding="utf-8"
)

print("===== CHUNKING AND INDEXING =====")
print("Total chunks:", len(chunks))
print("Indexed terms:", len(index))

for chunk in chunks:
    print(chunk["chunk_id"], "-", chunk["section"])

print("\nSearch example: participants")
print("Matching chunks:", index.get("participants", []))
