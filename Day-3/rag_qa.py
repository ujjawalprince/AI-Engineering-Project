
import chromadb
import os
from google import genai

# Connect to ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection(name="kubernetes_docs")

# Connect to Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not configured")

gemini = genai.Client(api_key=api_key)

def ask_question(question):

    # Retrieve top 4 relevant chunks
    results = collection.query(
        query_texts=[question],
        n_results=4
    )

    documents = results["documents"][0]
    ids = results["ids"][0]

    # Prepare context with source IDs
    context = ""

    for doc_id, document in zip(ids, documents):
        context += f"\nSource: {doc_id}\n{document}\n"

    prompt = f"""
    Answer the question using ONLY the context below.

    If the answer is not available, say:
    "I don't know based on the provided documents."

    Provide source IDs with your answer.

    Context:
    {context}

    Question: {question}
    """

    response = gemini.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print("\nQuestion:", question)
    print("\nAnswer:", response.text)
    print("\nRetrieved sources:", ids)


# Test the RAG system
if __name__ == "__main__":
    ask_question("Why does a Kubernetes pod enter CrashLoopBackOff?")
