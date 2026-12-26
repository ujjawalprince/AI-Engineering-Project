import chromadb
from pathlib import Path

# Read document
file_path = Path("kubernetes_troubleshooting.md")
text = file_path.read_text(encoding="utf-8")

# Split document into chunks
def chunk_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        chunk = text[start:start + chunk_size].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


chunks = chunk_text(text)

# Create ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create collection
collection = client.get_or_create_collection(
    name="kubernetes_docs"
)

# Store chunks and generate embeddings automatically
collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=chunks
)

print(f"Successfully stored {len(chunks)} chunks!")

# Check stored documents
print("Total documents in database:", collection.count())