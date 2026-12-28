# 01 – Langfuse Setup and Configuration

## 1. What is Langfuse?

Langfuse is an LLM observability and evaluation platform.

It helps developers monitor, debug, trace, and evaluate applications powered by Large Language Models (LLMs).

### Why do we use Langfuse?

- Monitor LLM application execution.
- Track request and response details.
- Measure latency.
- Monitor token usage.
- Identify errors and performance issues.
- Evaluate LLM response quality.

## 2. Langfuse Account Setup

1. Open https://cloud.langfuse.com/
2. Create or sign in to your account.
3. Create a new project.
4. Select the appropriate project region.
5. Generate API credentials.
6. Configure credentials in the local environment.

## 3. Python Environment Setup

Activate the existing virtual environment:

```bash
source ../.venv/bin/activate
```

Install the required packages:

```bash
pip install langfuse==5.3.0 python-dotenv
```

Verify the installed Langfuse version:

```bash
pip show langfuse
```

## 4. Environment Variable Configuration

Store credentials in the project root `.env` file.

Required variables:

```text
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_BASE_URL=https://cloud.langfuse.com
```

Important:
- Never hardcode API credentials in Python files.
- Never upload `.env` to GitHub.
- Never share secret keys in screenshots or messages.

## 5. Python SDK Connection

The Langfuse client can be initialized using:

```python
from dotenv import load_dotenv
from langfuse import get_client

load_dotenv("../.env", override=True)

langfuse = get_client()
```

The SDK reads the Langfuse configuration from environment variables.

## 6. Connection Testing

The connection test is implemented in:

`langfuse_test.py`

Run:

```bash
python langfuse_test.py
```

Expected successful output:

```text
Langfuse connection successful!
```

## 7. Important Concepts

| Concept | Explanation |
|---|---|
| Langfuse Project | Workspace for monitoring an LLM application |
| Public Key | Identifies the Langfuse project |
| Secret Key | Authenticates SDK requests |
| Base URL | Langfuse server endpoint |
| Python SDK | Library used to integrate Langfuse |
| Environment Variables | Store configuration outside application code |

## 8. Troubleshooting

### Issue: Missing API credentials

Check whether the `.env` file exists and contains the required variable names.

### Issue: Connection failure

Verify:
- Public key and secret key.
- Base URL.
- Internet connectivity.
- Installed Langfuse SDK version.

### Issue: Credentials not loading

Check the `.env` file path and ensure `load_dotenv()` points to the correct location.

## 9. Outcome

Successfully configured Langfuse Cloud and connected the Python application using the Langfuse SDK.