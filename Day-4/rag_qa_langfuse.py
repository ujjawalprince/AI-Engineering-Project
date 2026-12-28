
import os
import chromadb

from dotenv import load_dotenv
from google import genai
from langfuse import observe, get_client

# Load environment variables from project root
load_dotenv("../.env", override=True)

# Initialize Langfuse
langfuse = get_client()

# Connect to ChromaDB (Day-3 database)
client = chromadb.PersistentClient(
    path="../Day-3/chroma_db"
)

collection = client.get_collection(
    name="kubernetes_docs"
)

# Connect to Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not configured")

gemini = genai.Client(api_key=api_key)


@observe(name="rag-question-answering")
def ask_question(question):

    documents, ids = retrieve_documents(question)

    context = ""

    for doc_id, document in zip(ids, documents):
        context += f"\nSource: {doc_id}\n{document}\n"

    # Improved RAG prompt
    prompt = f"""
You are a Kubernetes troubleshooting assistant.

Answer the user's question using ONLY the provided context.

Instructions:
1. Read all relevant context carefully before answering.
2. Give a complete and direct answer.
3. Include all relevant troubleshooting steps from the context.
4. For comparison questions, explain both concepts separately.
5. Use simple and clear English.
6. Do not invent information that is not present in the context.
7. Include the source chunk IDs in your answer.
8. If the context does not contain the answer, say:
   "I don't know based on the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""

    answer = generate_answer(prompt)

    print("\nQuestion:", question)
    print("\nAnswer:", answer)
    print("\nRetrieved sources:", ids)

    return answer


@observe(name="document-retrieval", as_type="retriever")
def retrieve_documents(question):

    results = collection.query(
        query_texts=[question],
        n_results=4
    )

    documents = results["documents"][0]
    ids = results["ids"][0]

    return documents, ids


@observe(name="gemini-generation", as_type="generation")
def generate_answer(prompt):

    response = gemini.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    usage = response.usage_metadata

    langfuse.update_current_generation(
        model="gemini-3.5-flash-lite",
        usage_details={
            "input": usage.prompt_token_count or 0,
            "output": usage.candidates_token_count or 0
        },
        metadata={
            "total_tokens": usage.total_token_count or 0
        }
    )

    print("\nToken Usage:", usage)

    return response.text


if __name__ == "__main__":
    try:
        ask_question(
            "Why does a Kubernetes pod enter CrashLoopBackOff?"
        )
    finally:
        langfuse.flush()
