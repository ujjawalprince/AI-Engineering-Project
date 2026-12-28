# Day 4 – Langfuse RAG Project Implementation Guide

## 1. Project Objective

The objective of Day 4 was to integrate Langfuse observability into the Day 3 Retrieval-Augmented Generation (RAG) application.

The implementation focused on:
- Connecting Langfuse with a Python RAG application.
- Tracking retrieval and Gemini generation operations.
- Monitoring traces, latency, and token usage.
- Creating a dataset containing 20 Kubernetes questions.
- Running baseline and improved-prompt experiments.
- Evaluating responses using a keyword-based evaluator.

## 2. Project Architecture

The application follows this workflow:

User Question → Python RAG Application → ChromaDB Retrieval → Context Preparation → Gemini LLM → Generated Answer

Langfuse monitors the application and records:
- Traces
- Retrieval observations
- Generation observations
- Execution latency
- Token usage
- Evaluation scores

## 3. Project Files

| File | Purpose |
|---|---|
| `langfuse_test.py` | Tests the Langfuse connection. |
| `rag_qa_langfuse.py` | Main RAG application integrated with Langfuse. |
| `run_experiment.py` | Executes the dataset experiment and keyword evaluation. |
| `README.md` | Project overview and important links. |
| `01-Langfuse-Setup.md` | Langfuse installation and configuration. |
| `02-RAG-Integration-Workflow.md` | RAG integration workflow. |
| `03-Tracing-and-Observability.md` | Tracing and observability concepts. |
| `04-Token-Latency-and-Cost.md` | Token, latency, and cost monitoring. |
| `05-Dataset-and-Experiments.md` | Dataset and experiment workflow. |
| `06-Prompt-Evaluation.md` | Prompt evaluation and scoring. |
| `07-Important-Concepts.md` | Important technical concepts. |
| `08-Interview-Questions-and-Answers.md` | Interview preparation. |

## 4. Environment Setup

The project uses:
- Python 3.12
- Langfuse Python SDK 5.3.0
- ChromaDB
- Google Gemini API
- python-dotenv

Activate the virtual environment from the project root:

```bash
cd ~/AI-Operations-L0
source .venv/bin/activate
```

Install the required packages if they are not already installed:

```bash
pip install langfuse==5.3.0 python-dotenv
```

Configure the following environment variables in the root `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_BASE_URL=https://cloud.langfuse.com
```

Never commit `.env` or expose API keys in GitHub.

## 5. Test Langfuse Connection

Run:

```bash
python Day-4/langfuse_test.py
```

Expected successful result:

```text
Langfuse connection successful!
```

This confirms that the Python application can connect to Langfuse.

## 6. Run the RAG Application

Run:

```bash
python Day-4/rag_qa_langfuse.py
```

The application:
1. Receives a Kubernetes question.
2. Searches relevant documents in the ChromaDB collection.
3. Retrieves relevant context.
4. Sends the question and context to Gemini.
5. Generates an answer.
6. Records execution details in Langfuse.

The application uses Langfuse observation decorators to track the main RAG workflow, retrieval, and generation.

## 7. Understand the Langfuse Trace

Open the Langfuse project:

https://cloud.langfuse.com/project/cmy56inzo07kuad0euhew0g40

Open the Traces section and select a RAG execution.

Inspect:
- Overall trace duration.
- Document retrieval duration.
- Gemini generation duration.
- Input and output token usage.
- Generation metadata.

One observed trace showed:

| Operation | Duration |
|---|---:|
| Document retrieval | 407 ms |
| Gemini generation | 999 ms |
| Total trace | 1.41 seconds |

In that trace, Gemini generation was the slowest operation.

These are observations from one execution, not fixed performance benchmarks.

## 8. Dataset Creation

A Langfuse dataset named `kubernetes-rag-evaluation` was created.

Dataset details:
- Total questions: 20
- Domain: Kubernetes
- Input field: `input`
- Expected answer field: `expected_output`

The dataset is used to test the RAG application with a consistent set of questions.

## 9. Run the Experiment

Run:

```bash
python Day-4/run_experiment.py
```

The script:
1. Loads the Langfuse dataset.
2. Iterates through the 20 questions.
3. Sends each question to the RAG application.
4. Records the generated output.
5. Runs the keyword-based evaluator.
6. Stores the experiment results in Langfuse.

A five-second delay and single-item concurrency were used to reduce Gemini Free Tier rate-limit errors.

## 10. Experiment Results

The following experiment runs were completed:

**Baseline experiment**

https://cloud.langfuse.com/project/cmy56inzo07kuad0euhew0g40/experiments/results?baseline=6624f120fa31248b

**Improved prompt experiment**

An improved prompt was tested using the same 20-question dataset.

**Keyword-scored experiment**

https://cloud.langfuse.com/project/cmy56inzo07kuad0euhew0g40/experiments/results?baseline=970ee882c3282afe

Latest keyword-based evaluation result:

- Dataset items: 20
- Evaluator: `keyword_accuracy`
- Average score: 0.865
- Percentage representation: 86.5%

Important: 86.5% is the average keyword-match score. It is not independently verified answer accuracy. Keyword matching is a basic evaluation method and does not establish that every response is factually correct.

## 11. Prompt Improvement

The improved prompt instructs Gemini to:
- Use only the provided context.
- Answer in simple English.
- Avoid inventing unsupported information.
- Include source chunk IDs.
- Respond with "I don't know based on the provided documents." when the context does not contain the answer.

The purpose is to reduce unsupported answers and improve response consistency.

## 12. Important Troubleshooting

### Gemini API rate limit

**Problem:** Gemini returned HTTP 429 during experiment execution.

**Solution:** Used a five-second delay and `max_concurrency=1` to reduce API requests.

### Langfuse connection issue

**Checks:**
- Confirm the `.env` file exists in the project root.
- Verify the environment variable names.
- Check the Langfuse base URL.
- Confirm the API keys are valid without printing them.

### Missing traces

**Checks:**
- Confirm the Langfuse SDK is initialized.
- Confirm observations are instrumented.
- Call `langfuse.flush()` after execution.
- Check the correct Langfuse project.

## 13. Security and Git Practices

The root `.gitignore` excludes:
- `.env`
- `.venv/`
- Python cache files
- Day 3 ChromaDB database
- Log files

Never upload API keys, secret keys, virtual environments, or local database files to GitHub.

## 14. Interview-Ready Project Explanation

"I worked on integrating Langfuse observability into a Python-based RAG application. The application retrieves relevant Kubernetes documentation from ChromaDB and uses Gemini to generate answers.

I integrated Langfuse to monitor the RAG workflow, including document retrieval and LLM generation. I inspected traces to understand execution latency and captured token usage.

I also created a dataset of 20 Kubernetes questions and executed experiments using baseline and improved prompts. Finally, I implemented a keyword-based evaluator to measure response matching, achieving an average keyword-match score of 86.5% in the latest run.

This implementation helped me understand LLM observability, tracing, prompt evaluation, dataset-based testing, and performance monitoring."

## 15. Day 4 Learning Outcome

After completing Day 4, I gained practical experience with:

- Langfuse setup and Python SDK integration.
- LLM observability and distributed tracing concepts.
- RAG application instrumentation.
- Retrieval and generation latency analysis.
- Token usage monitoring.
- Dataset creation and experiment execution.
- Prompt improvement and evaluation.
- Basic regression-testing concepts.
- Troubleshooting API rate limits.

**Day 4 practical implementation and documentation are ready for final Git review and upload.**