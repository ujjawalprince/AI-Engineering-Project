# 05 – Evaluation Dataset and Experiments in Langfuse

## 1. Objective

The objective was to evaluate the performance of the Kubernetes RAG application using a dataset of 20 questions.

Langfuse datasets and experiments help test application outputs consistently and compare different prompt versions.

## 2. What is an Evaluation Dataset?

An evaluation dataset is a collection of test inputs and expected outputs used to measure an AI application's performance.

In this project, I created a dataset named:

`kubernetes-rag-evaluation`

Dataset details:

| Field | Description |
|---|---|
| Dataset Name | kubernetes-rag-evaluation |
| Number of Questions | 20 |
| Domain | Kubernetes Troubleshooting |
| `input` | User question |
| `expected_output` | Expected answer |

## 3. What is a Baseline Experiment?

A baseline experiment measures application performance using the original prompt.

It provides a reference point for evaluating future improvements.

Experiment name:

`Kubernetes RAG Baseline`

Purpose:
- Test the original RAG prompt.
- Execute all 20 questions.
- Observe generated answers.
- Establish a reference for comparison.

Baseline Experiment URL:

[Open Baseline Experiment](https://cloud.langfuse.com/project/cmy56inzo07kuad0euhew0g40/experiments/results?baseline=6624f120fa31248b)

## 4. What is an Improved Prompt Experiment?

An improved prompt experiment evaluates the application after modifying prompt instructions.

The improved prompt instructed Gemini to:
1. Read relevant context carefully.
2. Give complete and direct answers.
3. Include relevant troubleshooting steps.
4. Explain both concepts in comparison questions.
5. Use simple English.
6. Avoid inventing unsupported information.
7. Include source chunk IDs.
8. Clearly say when the documents do not contain the answer.

Experiment name:

`Kubernetes RAG Improved Prompt`

Purpose:
- Evaluate the updated prompt.
- Run the same 20 questions.
- Inspect generated responses.
- Compare results against the baseline.

## 5. What is an Experiment in Langfuse?

An experiment runs an application task against dataset items and records the outputs and evaluation results.

It helps developers:
- Test prompt changes.
- Compare application versions.
- Identify incorrect responses.
- Measure performance consistently.

## 6. Experiment Execution

The application loads the dataset:

```python
dataset = langfuse.get_dataset(
    "kubernetes-rag-evaluation"
)
```

The RAG task processes each dataset item.

```python
def run_rag_task(*, item, **kwargs):
    question = item.input
    return ask_question(question)
```

The experiment runs the task against the dataset:

```python
result = dataset.run_experiment(
    name="Kubernetes RAG Baseline",
    task=run_rag_task,
    max_concurrency=1
)
```

A five-second delay was also used between requests to reduce Gemini API rate-limit errors.

## 7. Baseline vs Improved Prompt

| Baseline | Improved Prompt |
|---|---|
| Original prompt | Updated prompt |
| Reference experiment | Modified prompt experiment |
| Used for comparison | Evaluates prompt changes |
| 20 questions | Same 20 questions |

## 8. Why Use the Same Dataset?

Using the same dataset makes comparisons more consistent because both prompt versions are tested against the same questions.

## 9. Important Interview Concepts

| Concept | Explanation |
|---|---|
| Dataset | Collection of test inputs and expected outputs |
| Experiment | Execution of a task against dataset items |
| Baseline | Initial reference performance |
| Prompt Version | Particular set of LLM instructions |
| Evaluation | Measurement of generated output quality |
| Regression Testing | Checking whether changes break existing behaviour |

## 10. Outcome

Created a 20-question Kubernetes evaluation dataset and executed baseline and improved prompt experiments in Langfuse.

This provided a repeatable process for testing and comparing RAG application responses.