# Day 3 – Retrieval-Augmented Generation (RAG)

## 1. Project Overview

Implemented a document-based Retrieval-Augmented Generation (RAG) application using Python, ChromaDB, and Google Gemini.

The application retrieves relevant information from Kubernetes troubleshooting documentation and generates context-aware answers with source citations.

## 2. Objectives

- Understand RAG architecture and workflow.
- Implement document loading and chunking.
- Generate text embeddings.
- Store embeddings in a vector database.
- Implement semantic similarity search.
- Retrieve the top 4 relevant document chunks.
- Integrate Google Gemini API for answer generation.
- Generate answers with source citations.
- Validate responses using different test scenarios.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| ChromaDB 1.5.9 | Vector database |
| ONNX MiniLM | Default embedding model |
| Google Gemini API | LLM-based answer generation |
| Git & GitHub | Version control |
| WSL Ubuntu | Development environment |
| VS Code | Code editor |

## 4. RAG Architecture

The application follows a basic Retrieval-Augmented Generation architecture.

### Architecture Diagram

```mermaid
flowchart TD
    A["Kubernetes Markdown Document"] --> B["Document Loading"]
    B --> C["Text Chunking"]
    C --> D["Embedding Generation"]
    D --> E[("ChromaDB Vector Database")]
    F["User Question"] --> G["Query Embedding"]
    G --> H["Similarity Search"]
    E --> H
    H --> I["Top 4 Relevant Chunks"]
    I --> J["Context Construction"]
    J --> K["Google Gemini API"]
    K --> L["Generated Answer"]
    L --> M["Source Citations"]
```

### RAG Workflow

1. Load the source document.
2. Divide the document into smaller chunks.
3. Generate embeddings for each chunk.
4. Store embeddings and document text in ChromaDB.
5. Convert the user's question into an embedding.
6. Retrieve the top 4 similar chunks.
7. Send retrieved context to Gemini.
8. Generate an answer with source citations.

## 5. Document Chunking

Created a Kubernetes troubleshooting knowledge document containing:

- CrashLoopBackOff
- ImagePullBackOff
- OOMKilled
- Pending Pod

Implemented document chunking using Python.

### Chunking Configuration

| Parameter | Value |
|---|---:|
| Chunk size | 500 characters |
| Chunk overlap | 100 characters |
| Total chunks created | 4 |

### Chunking Workflow

```mermaid
flowchart TD
    A["kubernetes_troubleshooting.md"] --> B["Read Document"]
    B --> C["Split into Chunks"]
    C --> D["Chunk 1"]
    C --> E["Chunk 2"]
    C --> F["Chunk 3"]
    C --> G["Chunk 4"]
    D --> H["Embedding Generation"]
    E --> H
    F --> H
    G --> H
```

Chunk overlap helps preserve context between consecutive chunks.

**Script:** `chunk_documents.py`

## 6. Embeddings and Semantic Search

Embeddings convert text into numerical vector representations.

These vectors allow the application to identify semantically similar content, even when users ask questions using different wording.

### Examples

| User Query | Related Document Topic |
|---|---|
| Container keeps restarting | CrashLoopBackOff |
| Image cannot be downloaded | ImagePullBackOff |
| Container consumes too much RAM | OOMKilled |
| Pod cannot get a worker node | Pending Pod |

ChromaDB's default embedding function automatically generates embeddings for document chunks and user queries.

## 7. ChromaDB Vector Storage

Implemented ChromaDB using persistent local storage.

**Collection Name:** `kubernetes_docs`

**Database Path:** `Day-3/chroma_db/`

### Storage Architecture

```mermaid
flowchart TD
    A["Document Chunks"] --> B["Embedding Function"]
    B --> C["Numerical Vectors"]
    C --> D[("ChromaDB")]
    D --> E["Document IDs"]
    D --> F["Document Text"]
    D --> G["Embeddings"]
    D --> H["Similarity Search"]
```

ChromaDB stores document chunks and their embeddings, allowing semantic similarity searches.

**Script:** `vector_database.py`

## 8. Google Gemini Integration

Integrated Google Gemini using the `google-genai` Python SDK.

The Gemini API receives retrieved document context and generates answers based on the provided information.

### Integration Workflow

```mermaid
flowchart TD
    A["Retrieved Document Context"] --> B["Prompt Construction"]
    C["User Question"] --> B
    B --> D["Google Gemini API"]
    D --> E["LLM Response"]
    E --> F["Answer with Sources"]
```

The prompt instructs Gemini to:

- Answer using only the provided context.
- Avoid unsupported information.
- Return an appropriate response when information is unavailable.
- Include source references.

API credentials are configured through the `GEMINI_API_KEY` environment variable.

**Security:** API keys are not stored in source code or committed to GitHub.

## 9. Top-4 Retrieval and Source Citations

The application retrieves the top 4 relevant chunks from ChromaDB.

### Example

**User Question:**

Why does a Kubernetes pod enter CrashLoopBackOff?

**Retrieved Sources:**

```text
['chunk_0', 'chunk_2', 'chunk_1', 'chunk_3']
```

**Generated Answer:**

A Kubernetes pod enters CrashLoopBackOff when a container repeatedly starts and crashes.

**Source:** `chunk_0`

This provides traceability between the generated answer and the source document.

## 10. Testing and Validation

Performed five test scenarios to validate semantic retrieval and answer generation.

| Test | Scenario | Observed Result |
|---|---|---|
| 1 | Container repeatedly restarting | Correct troubleshooting information retrieved |
| 2 | ImagePullBackOff | Correct image and registry troubleshooting steps retrieved |
| 3 | High memory consumption | Correct OOMKilled troubleshooting steps retrieved |
| 4 | Pod not assigned to worker node | Correct Pending Pod troubleshooting steps retrieved |
| 5 | HPA configuration not covered in documents | System responded that information was unavailable |

### Sample Test Output

**Test 1 – CrashLoopBackOff**

```text
Question:
Why does a Kubernetes pod enter CrashLoopBackOff?

Answer:
A Kubernetes pod enters CrashLoopBackOff when
a container repeatedly starts and crashes.

Retrieved Source:
chunk_0
```

**Test 2 – Unsupported Information**

```text
Question:
What is the default Kubernetes pod restart policy?

Answer:
I don't know based on the provided documents.
```

### Validation Summary

- Relevant information retrieved successfully in tested scenarios.
- Answers included source references.
- Unsupported questions were rejected in the tested scenarios.
- Semantic search successfully matched questions with different wording.

**Note:** These five scenarios validated expected behaviour. Five actual retrieval or generation failures and their fixes have not yet been demonstrated.

## 11. Environment Setup

### Prerequisites

- Python 3.12
- WSL Ubuntu
- Git
- Google Gemini API key

### Create Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install chromadb
python -m pip install google-genai
```

### Configure Gemini API Key

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

Never commit API keys to GitHub.

## 12. Project Structure

```text
Day-3/
│
├── kubernetes_troubleshooting.md
├── chunk_documents.py
├── vector_database.py
├── rag_qa.py
├── chroma_db/
└── README.md
```

## 13. Execution Instructions

Run the commands from the `Day-3` directory.

### Step 1 – Activate Environment

```bash
source ../.venv/bin/activate
```

### Step 2 – Generate Document Chunks

```bash
python chunk_documents.py
```

### Step 3 – Create Vector Database

```bash
python vector_database.py
```

### Step 4 – Execute RAG Application

```bash
python rag_qa.py
```

## 14. Key Learnings

- RAG architecture and practical implementation.
- Document chunking and overlap.
- Embeddings and semantic similarity.
- Vector database operations using ChromaDB.
- Top-K document retrieval.
- Google Gemini API integration.
- Context-based answer generation.
- Source citations and response validation.
- Handling questions outside the available knowledge base.

## 15. Conclusion

Successfully implemented a basic Retrieval-Augmented Generation application using Python, ChromaDB, and Google Gemini.

The project demonstrates the complete RAG workflow, including document processing, embedding generation, vector storage, semantic retrieval, LLM integration, and source-based answer generation.

This implementation provides a foundation for developing document-based AI question-answering systems.