# Document Q&A Agent – AI Engineering Capstone

## 1. Project Overview

This project is an AI-powered Document Q&A Agent developed as part of the AI Engineering 5-Day Learning Plan.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from a document knowledge base and generate answers using Google's Gemini model.

The application also includes a calculator tool, FastAPI endpoints, Langfuse observability, and Docker-based deployment.

## 2. Architecture

```mermaid
flowchart TD
    A[User] --> B[FastAPI Application]
    B --> C{API Endpoint}
    C -->|/ask| D[ChromaDB Vector Database]
    D --> E[Relevant Document Context]
    E --> F[Gemini LLM]
    C -->|/calculate| G[Gemini Calculator Tool]
    F --> H[Structured Answer with Sources]
    G --> I[Calculation Result]
    H --> J[API Response]
    I --> J
    B --> K[Langfuse Observability]
```

## 3. Technology Stack

- Python 3.12
- FastAPI
- Google Gemini API
- ChromaDB
- Retrieval-Augmented Generation (RAG)
- Langfuse
- Docker
- Uvicorn
- Python-dotenv

## 4. Project Structure

```text
AI-Operations-L0/
├── Day-3/
│   └── chroma_db/
├── Day-5/
│   ├── app.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── README.md
├── .dockerignore
├── .gitignore
└── .env
```

## 5. API Endpoints

### Health Check

**Method:** GET

**Endpoint:** `/health`

Checks application availability.

Example response:

```json
{
  "status": "healthy",
  "service": "Document Q&A Agent"
}
```

### Document Q&A (RAG)

**Method:** POST

**Endpoint:** `/ask`

Example request:

```json
{
  "question": "Why does a Kubernetes pod enter CrashLoopBackOff?"
}
```

Example response:

```json
{
  "answer": "A Kubernetes pod enters CrashLoopBackOff when a container repeatedly starts and crashes.",
  "sources": ["chunk_0"],
  "tool_used": null
}
```

### Calculator Tool

**Method:** POST

**Endpoint:** `/calculate`

Example request:

```json
{
  "question": "What is 250 multiplied by 4?"
}
```

Example response:

```json
{
  "question": "What is 250 multiplied by 4?",
  "answer": "250 multiplied by 4 is 1,000.",
  "tool_used": "calculator"
}
```

## 6. Environment Configuration

Create a `.env` file in the project root and configure:

```text
GEMINI_API_KEY=your_gemini_api_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_BASE_URL=your_langfuse_base_url
```

Never commit API keys or secrets to GitHub.

## 7. Run Locally

Activate the Python virtual environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r Day-5/requirements.txt
```

Start the application:

```bash
uvicorn app:app --app-dir Day-5 --host 0.0.0.0 --port 8000
```

Open API documentation:

`http://localhost:8000/docs`

## 8. Docker Deployment

Build the Docker image:

```bash
docker build -f Day-5/Dockerfile -t document-qa-agent:v1 .
```

Run the container:

```bash
docker run -d \
  --name document-qa-container \
  -p 8000:8000 \
  --env-file .env \
  document-qa-agent:v1
```

Check container status:

```bash
docker ps
```

Test health endpoint:

```bash
curl http://localhost:8000/health
```

## 9. Docker Hub

**Published Docker Image:**

`ujawalprince/document-qa-agent:v1`

Pull the image:

```bash
docker pull ujawalprince/document-qa-agent:v1
```

Run the downloaded image:

```bash
docker run -d \
  --name document-qa-container \
  -p 8000:8000 \
  --env-file .env \
  ujawalprince/document-qa-agent:v1
```

**Docker Hub Repository:**

https://hub.docker.com/r/ujawalprince/document-qa-agent

## 10. Observability

Langfuse is integrated for monitoring and tracing LLM operations.

The project includes observability for document retrieval and Gemini answer generation.

## 11. Testing Results

The following tests were successfully completed inside the Docker container:

| Test | Result |
|---|---|
| Docker container startup | Passed |
| FastAPI health endpoint | Passed |
| ChromaDB document retrieval | Passed |
| Gemini answer generation | Passed |
| RAG API response with source | Passed |
| Calculator tool execution | Passed |
| Docker Hub image push | Passed |

### RAG Test

**Question:** Why does a Kubernetes pod enter CrashLoopBackOff?

**Result:** Returned an answer with source `chunk_0`.

### Calculator Test

**Question:** What is 250 multiplied by 4?

**Result:** 1,000.

## 12. Key Learning Outcomes

- Built a document Q&A application using RAG.
- Integrated a Gemini large language model.
- Used ChromaDB for vector-based document retrieval.
- Implemented a calculator tool.
- Exposed AI functionality through FastAPI.
- Integrated Langfuse for observability.
- Containerized the application using Docker.
- Published the Docker image to Docker Hub.

## 13. Conclusion

The capstone demonstrates an end-to-end AI application workflow, combining document retrieval, LLM-based answer generation, tool execution, API development, observability, and containerized deployment.