# AI Engineering Project | 5-Day Learning Journey

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.12-blue?logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/LLM-Google%20Gemini-orange](https://img.shields.io/badge/LLM-Google%20Gemini-orange)" />   \<img src="[https://img.shields.io/badge/RAG-ChromaDB-green](https://img.shields.io/badge/RAG-ChromaDB-green)" />   \<img src="[https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi)" />   \<img src="[https://img.shields.io/badge/Observability-Langfuse-purple](https://img.shields.io/badge/Observability-Langfuse-purple)" />   \<img src="[https://img.shields.io/badge/Container-Docker-blue?logo=docker](https://img.shields.io/badge/Container-Docker-blue?logo=docker)" /> \</p>

\<p align="center">   \<b>From Python Fundamentals to Building and Deploying AI-Powered Applications\</b> \</p>

---

## Overview

Welcome to my **AI Engineering Learning Journey**!

This repository showcases a hands-on 5-day learning journey focused on understanding and implementing modern AI Engineering concepts.

The project progresses from Python and Large Language Model fundamentals to Retrieval-Augmented Generation (RAG), AI Agents, evaluation, observability, and containerized deployment.

The final deliverable is an AI-powered **Document Q&A Agent** that combines Gemini, ChromaDB, FastAPI, Langfuse, and Docker into an end-to-end application.

## AI Engineering Architecture – Learning Journey

```mermaid
flowchart TD
    A["Day 1<br/>Python & LLM Fundamentals"]
    B["Day 2<br/>LLM & Prompt Engineering"]
    C["Day 3<br/>Embeddings & RAG"]
    D["Day 4<br/>AI Agents & Evaluation"]
    E["Day 5<br/>Capstone & Deployment"]

    A --> B
    B --> C
    C --> D
    D --> E

    E --> F["Production-Oriented<br/>AI Application"]

    style A fill:#dbeafe,stroke:#2563eb,color:#172554
    style B fill:#ede9fe,stroke:#7c3aed,color:#3b0764
    style C fill:#dcfce7,stroke:#16a34a,color:#14532d
    style D fill:#fef3c7,stroke:#d97706,color:#78350f
    style E fill:#cffafe,stroke:#0891b2,color:#164e63
    style F fill:#e0e7ff,stroke:#4f46e5,color:#312e81
```

## Learning Roadmap

| Day   | Learning Area                       | Key Technologies                         |
| ----- | ----------------------------------- | ---------------------------------------- |
| Day 1 | Python and LLM Fundamentals         | Python, AsyncIO, APIs, Gemini            |
| Day 2 | LLM Concepts and Prompt Engineering | LLM, Prompt Engineering                  |
| Day 3 | Embeddings and RAG                  | ChromaDB, Embeddings, Vector Search      |
| Day 4 | AI Agents and Evaluation            | Tool Calling, Agent Workflow, Evaluation |
| Day 5 | Capstone and Deployment             | FastAPI, Gemini, Docker, Langfuse        |

---

## Technology Stack

| Category         | Technologies                   |
| ---------------- | ------------------------------ |
| Programming      | Python 3.12                    |
| LLM              | Google Gemini                  |
| AI Integration   | Google GenAI SDK               |
| Backend API      | FastAPI                        |
| Vector Database  | ChromaDB                       |
| AI Architecture  | Retrieval-Augmented Generation |
| Observability    | Langfuse                       |
| Containerization | Docker                         |
| API Server       | Uvicorn                        |
| Version Control  | Git, GitHub                    |
| API Testing      | cURL, Swagger UI               |

---

## Day-wise Learning Details

### Day 1 – Python and LLM Fundamentals

**Focus:** Building Python programming and API integration foundations.

- Python fundamentals and programming concepts
- Functions and data handling
- AsyncIO and asynchronous programming
- HTTP requests and REST API integration
- Gemini API configuration and testing

### Day 2 – LLM Concepts and Prompt Engineering

**Focus:** Understanding Large Language Models and communicating effectively with them.

- Introduction to Large Language Models
- Prompt engineering fundamentals
- LLM API integration
- Model responses and token usage

### Day 3 – Embeddings and RAG

**Focus:** Building knowledge retrieval capabilities using vector databases.

- Text embeddings
- Vector database fundamentals
- ChromaDB collection management
- Similarity search
- Document retrieval
- Retrieval-Augmented Generation

### Day 4 – AI Agents and Evaluation

**Focus:** Building tool-enabled AI workflows and understanding evaluation.

- AI Agent fundamentals
- Tool calling
- Agent workflow
- LLM response evaluation
- Evaluation metrics and result analysis

### Day 5 – Capstone Project and Deployment

**Focus:** Developing and containerizing an end-to-end AI application.

- Document Q&A using RAG
- ChromaDB vector retrieval
- Gemini-powered answer generation
- Calculator tool integration
- Structured API responses with sources
- Langfuse observability
- FastAPI application development
- Docker image creation
- Docker Hub publishing

---

# Capstone Project – Document Q&A Agent

## Project Description

The Document Q&A Agent is an AI-powered application that answers user questions using information retrieved from a document knowledge base.

It combines ChromaDB for vector-based retrieval and Google Gemini for answer generation.

The application also supports calculator tool execution, structured API responses, and LLM observability through Langfuse.

## Application Architecture

```mermaid
flowchart TB
    U["User"] --> API["FastAPI Application"]

    API --> ROUTER{"API Router"}

    ROUTER -->|"POST /ask"| RAG["RAG Pipeline"]
    ROUTER -->|"POST /calculate"| CALC["Calculator Tool"]
    ROUTER -->|"GET /health"| HEALTH["Health Check"]

    subgraph RAGFLOW["Retrieval-Augmented Generation"]
        RAG --> EMB["Query Embedding"]
        EMB --> DB[("ChromaDB Vector Database")]
        DB --> RET["Relevant Document Chunks"]
        RET --> PROMPT["Context + User Question"]
        PROMPT --> GEM["Google Gemini LLM"]
        GEM --> ANSWER["Generated Answer + Sources"]
    end

    subgraph TOOLS["Tool Execution"]
        CALC --> LLMTOOL["Gemini Tool Calling"]
        LLMTOOL --> EXEC["Calculator Execution"]
        EXEC --> RESULT["Calculation Result"]
    end

    ANSWER --> RESP["Structured API Response"]
    RESULT --> RESP
    HEALTH --> STATUS["Application Status"]

    API -.-> LF["Langfuse Observability"]
```

## How RAG Works

1. User submits a question through the `/ask` endpoint.
2. The application converts the query into an embedding.
3. ChromaDB searches for relevant document chunks.
4. Retrieved context is passed to Gemini.
5. Gemini generates an answer based on the retrieved context.
6. The API returns the answer with source references.

## API Endpoints

| Method | Endpoint     | Purpose                  |
| ------ | ------------ | ------------------------ |
| GET    | `/health`    | Check application health |
| POST   | `/ask`       | Ask questions using RAG  |
| POST   | `/calculate` | Execute calculator tool  |

### 1. Health Check

```bash
curl http://localhost:8000/health
```

### 2. Document Q&A

```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"Why does a Kubernetes pod enter CrashLoopBackOff?"}'
```

### 3. Calculator Tool

```bash
curl -X POST http://localhost:8000/calculate \
  -H "Content-Type: application/json" \
  -d '{"question":"What is 250 multiplied by 4?"}'
```

Interactive API documentation:

`http://localhost:8000/docs`

---

## Docker Deployment

The application is containerized using Docker to provide a consistent runtime environment.

### Build Docker Image

```bash
docker build -f Day-5/Dockerfile -t document-qa-agent:v1 .
```

### Run Docker Container

```bash
docker run -d \
  --name document-qa-container \
  -p 8000:8000 \
  --env-file .env \
  document-qa-agent:v1
```

### Verify Container

```bash
docker ps
```

### Published Docker Image

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Docker%20Hub-Published-2496ED?logo=docker&logoColor=white](https://img.shields.io/badge/Docker%20Hub-Published-2496ED?logo=docker\&logoColor=white)" />
\</p>

**Repository:** `ujawalprince/document-qa-agent`

**Tag:** `v1`

```bash
docker pull ujawalprince/document-qa-agent:v1
```

[View Docker Hub Repository](https://hub.docker.com/r/ujawalprince/document-qa-agent)

---

## Observability – Langfuse

Langfuse is integrated to provide observability into LLM operations.

The implementation includes tracing for:

- Document retrieval
- Gemini answer generation
- LLM input and output
- Generation latency and token usage, where available

---

## Testing and Validation

The following tests were successfully executed inside the Docker container.

| Test Case                    | Result |
| ---------------------------- | ------ |
| FastAPI application startup  | Passed |
| Docker container startup     | Passed |
| Health API                   | Passed |
| ChromaDB document retrieval  | Passed |
| Gemini answer generation     | Passed |
| RAG API response             | Passed |
| Source reference in response | Passed |
| Calculator tool execution    | Passed |
| Docker Hub image publishing  | Passed |

### Sample RAG Output

**Question:** Why does a Kubernetes pod enter CrashLoopBackOff?

**Answer:** A Kubernetes pod enters CrashLoopBackOff when a container repeatedly starts and crashes.

**Source:** `chunk_0`

### Sample Calculator Output

**Question:** What is 250 multiplied by 4?

**Answer:** 1,000

**Tool Used:** Calculator

---

## Repository Structure

```text
AI-Operations-L0/
│
├── Day-1/
│   └── Python and LLM Fundamentals
│
├── Day-2/
│   └── LLM Concepts and Prompt Engineering
│
├── Day-3/
│   └── Embeddings and RAG
│
├── Day-4/
│   └── AI Agents and Evaluation
│
├── Day-5/
│   ├── app.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── README.md
│
├── .dockerignore
├── .gitignore
└── README.md
```

## Security and Configuration

API credentials are maintained through environment variables.

The `.env` file is excluded from Git using `.gitignore` and Docker build context using `.dockerignore`.

Never expose API keys, tokens, or other sensitive credentials in source code or public repositories.

---

## Key Learning Outcomes

By completing this learning journey, I gained practical exposure to:

- Python programming and asynchronous operations
- LLM fundamentals and prompt engineering
- Gemini API integration
- Text embeddings and vector databases
- Retrieval-Augmented Generation
- AI Agent workflows and tool calling
- LLM evaluation concepts
- Langfuse observability
- FastAPI and REST API development
- Docker containerization
- Docker Hub image publishing
- Git and GitHub version control

---

## Final Outcome

The 5-Day AI Engineering Learning Journey demonstrates the progression from foundational programming concepts to building and deploying an AI-powered application.

The final capstone brings together RAG, LLM integration, tool execution, observability, API development, and containerization in one practical project.

\<p align="center">
&#x20; \<b>Learning → Building → Testing → Deploying\</b>
\</p>


