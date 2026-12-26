
from pathlib import Path

def chunk_text(text, chunk_size=500, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# Read Markdown document
file_path = Path("kubernetes_troubleshooting.md")
text = file_path.read_text(encoding="utf-8")

# Create chunks
chunks = chunk_text(text)

print(f"Total chunks created: {len(chunks)}")

for index, chunk in enumerate(chunks, start=1):
    print(f"\n--- Chunk {index} ---")
    print(chunk)
