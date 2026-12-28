
import time

from rag_qa_langfuse import ask_question, langfuse
from langfuse import Evaluation


# Load dataset from Langfuse
dataset = langfuse.get_dataset(
    "kubernetes-rag-evaluation"
)


# Define RAG task
def run_rag_task(*, item, **kwargs):

    # Wait 5 seconds to avoid Gemini API rate limits
    time.sleep(5)

    question = item.input

    if isinstance(question, dict):
        question = question.get("question") or question.get("text")

    if not isinstance(question, str):
        raise ValueError(f"Unexpected input: {question}")

    return ask_question(question)


# Define accuracy evaluator

def accuracy_evaluator(
    *,
    input,
    output,
    expected_output,
    metadata=None,
    **kwargs
):

    expected = str(expected_output).lower()
    actual = str(output).lower()

    # Extract important keywords from expected answer
    keywords = [
        word.strip(".,!?`'\"")
        for word in expected.split()
        if len(word.strip(".,!?`'\"")) > 3
    ]

    # Remove common words
    stop_words = {
        "that", "this", "with", "from", "when",
        "what", "should", "check", "using", "which",
        "into", "your", "their", "means", "does"
    }

    keywords = [
        word for word in keywords
        if word not in stop_words
    ]

    if not keywords:
        score = 0.0
    else:
        matched = sum(
            1 for word in keywords if word in actual
        )

        score = matched / len(keywords)

    return Evaluation(
        name="keyword_accuracy",
        value=round(score, 2),
        comment=f"Matched {matched if keywords else 0} of {len(keywords)} expected keywords."
    )
# Run scored experiment
try:

    result = dataset.run_experiment(
        name="Kubernetes RAG Improved Prompt - Keyword Scored",
        description="Keyword-based evaluation of improved Kubernetes RAG prompt",
        task=run_rag_task,
        evaluators=[accuracy_evaluator],
        max_concurrency=1
    )

    print("\nScored experiment completed!")
    print(result.format())

finally:
    langfuse.flush()
