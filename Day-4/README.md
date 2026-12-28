# Day 4 – LLM Observability and Evaluation with Langfuse

## 1. Project Overview

Day 4 focuses on integrating Langfuse observability and evaluation into the Day 3 Retrieval-Augmented Generation (RAG) application.

The application uses:
- Python for application development
- ChromaDB for vector-based document retrieval
- Google Gemini API for LLM response generation
- Langfuse for tracing, monitoring, and evaluation

**Objective:** Monitor RAG application execution, track latency and token usage, and evaluate response quality using a dataset of 20 Kubernetes troubleshooting questions.

## 2. Architecture and Workflow

```text
User Question
     |
     v
Python RAG Application
     |
     v
ChromaDB Document Retrieval
     |
     v
Retrieved Context
     |
     v
Prompt Construction
     |
     v
Google Gemini API
     |
     v
Generated Answer
     |
     v
User Response

Langfuse monitors the execution:
- Trace
- Observations
- Latency
- Token Usage
- Evaluation Scores
```

## 3. Langfuse Project Links

- Langfuse Dashboard: https://cloud.langfuse.com/
- Baseline Experiment: [Add baseline experiment URL]
- Improved Prompt Experiment: [Add improved prompt experiment URL]
- Keyword Evaluation Experiment: https://cloud.langfuse.com/project/cmy56inzo07kuad0euhew0g40/experiments/results?baseline=970ee882c3282afe

## 4. Implementation Files

| File | Purpose |
|---|---|
| `langfuse_test.py` | Tests Langfuse connectivity |
| `rag_qa_langfuse.py` | RAG application integrated with Langfuse |
| `run_experiment.py` | Runs dataset evaluation experiments |

## 5. Evaluation Dataset

Dataset name: `kubernetes-rag-evaluation`

Number of test questions: 20

Domain: Kubernetes troubleshooting

Dataset fields:
- `input`: User question
- `expected_output`: Expected answer

## 6. Experiment Results

| Experiment | Purpose | Result |
|---|---|---|
| Kubernetes RAG Baseline | Evaluate original prompt | Baseline reference |
| Improved Prompt | Evaluate updated prompt | Prompt comparison |
| Improved Prompt - Keyword Scored | Keyword-based evaluation | 0.865 |

Final keyword-match score: **86.5%**

Note: This score measures keyword matching, not independently verified semantic answer accuracy.

## 7. Key Learnings

- Integrated Langfuse with a Python RAG application.
- Implemented tracing using the Langfuse Python SDK.
- Monitored document retrieval and Gemini generation.
- Identified slow operations using trace observations.
- Captured input and output token usage.
- Created a 20-question evaluation dataset.
- Executed baseline and improved prompt experiments.
- Implemented keyword-based evaluation.

## 8. Security

- API keys are stored in `.env`.
- `.env` is excluded through `.gitignore`.
- Never commit API keys, passwords, or secret credentials to GitHub.

## 9. Day 4 Outcome

Successfully integrated observability and evaluation into the RAG application using Langfuse.

The implementation provides visibility into application execution, latency, token usage, and keyword-based evaluation performance.