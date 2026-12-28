# 02 – RAG Application Integration with Langfuse

## 1. Objective

The objective was to integrate Langfuse observability into the existing Day 3 Kubernetes RAG application.

This integration helps monitor the complete RAG workflow, including document retrieval and LLM response generation.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| ChromaDB | Vector database |
| Google Gemini | LLM response generation |
| Langfuse | Observability and evaluation |
| python-dotenv | Environment variable management |

## 3. Application Architecture

```text
User
 |
 | Kubernetes troubleshooting question
 v
Python RAG Application
 |
 v
Document Retrieval
 |
 v
ChromaDB
 |
 | Relevant document chunks
 v
Context Construction
 |
 v
Prompt Creation
 |
 v
Google Gemini API
 |
 | Generated answer
 v
User

Langfuse observes the application execution.
```

## 4. Application Workflow

### Step 1 – User Question

The user submits a Kubernetes troubleshooting question.

Example:

```text
Why does a Kubernetes pod enter CrashLoopBackOff?
```

### Step 2 – Document Retrieval

The application searches the ChromaDB collection for relevant document chunks.

```python
results = collection.query(
    query_texts=[question],
    n_results=4
)
```

### Step 3 – Context Construction

The retrieved document chunks are combined into a context string.

This context provides relevant information to the LLM.

### Step 4 – Prompt Construction

The application creates a prompt containing:
- System instructions.
- Retrieved document context.
- User question.
- Expected answer behaviour.

The prompt instructs Gemini to use the provided context and avoid inventing unsupported information.

### Step 5 – LLM Generation

Gemini generates an answer based on the question and retrieved context.

```python
response = gemini.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)
```

### Step 6 – Langfuse Integration

Langfuse monitors application execution through the Python SDK.

The application uses:

```python
from langfuse import observe, get_client

langfuse = get_client()
```

The `@observe` decorator creates observations for application functions.

Example:

```python
@observe(name="rag-question-answering")
def ask_question(question):
    ...
```

### Step 7 – Telemetry Export

The application calls:

```python
langfuse.flush()
```

This sends pending telemetry events to Langfuse before the application exits.

## 5. Functions Instrumented with Langfuse

| Function | Observation |
|---|---|
| `ask_question()` | RAG question answering |
| `retrieve_documents()` | Document retrieval |
| `generate_answer()` | Gemini generation |

## 6. Important Concepts

### Retrieval

Retrieval means finding relevant information from a knowledge source based on the user's question.

### Context

Context is the information retrieved from the vector database and supplied to the LLM.

### Generation

Generation is the process through which the LLM produces an answer.

### Instrumentation

Instrumentation means adding monitoring code to application functions so their execution can be observed.

### Telemetry

Telemetry is the execution information collected by the monitoring system, such as traces, durations, and token usage.

## 7. Troubleshooting

### Issue: No trace visible in Langfuse

Check:
- Langfuse credentials.
- `@observe` decorator.
- `langfuse.flush()`.
- Network connectivity.
- Correct Langfuse project.

### Issue: No relevant documents retrieved

Check:
- ChromaDB collection name.
- Persisted database path.
- Number of retrieved results.
- Document content and retrieval query.

### Issue: LLM API rate limit

Reduce request frequency and use controlled concurrency when running experiments.

## 8. Outcome

Successfully integrated Langfuse tracing into the existing ChromaDB and Gemini-based RAG application.

The complete execution workflow can now be inspected through Langfuse traces and observations.