# Ragas Custom Metric Creation

> Build domain-specific evaluation metrics for LLM applications using Ragas decorator-based APIs.

## Overview

### What is this?

A workflow for creating custom evaluation metrics when Ragas's built-in metrics don't cover your specific evaluation criteria. It demonstrates how to define, test, and integrate custom metrics using three metric types: discrete (categorical), numeric (continuous), and ranking (ordered lists).

### Why use this?

Built-in evaluation metrics are generic. If you need to measure domain-specific qualities like code correctness, compliance with formatting rules, or business-specific quality dimensions, you need custom metrics. Without this workflow you would have to write ad-hoc scoring functions that lack validation, async support, and integration with the Ragas evaluation pipeline.

### When to use this?

Use this workflow when:

- Built-in Ragas metrics don't match your evaluation criteria.
- You need programmatic scoring logic (no LLM required) for fast, deterministic evaluations.
- You need LLM-based judgment with structured output for subjective quality dimensions.
- You want your custom metrics to plug directly into `evaluate()` or `@experiment()`.

**Example use cases:**

- Checking whether LLM responses follow a required JSON or markdown format
- Measuring keyword coverage between a generated answer and a reference
- Ranking multiple candidate responses by relevance to a query
- Classifying response tone as professional, casual, or neutral (LLM-based)

---

## Quick Start

### Prerequisites

- Python 3.10+
- (Optional) An OpenAI API key for LLM-based metrics and the `evaluate()` pipeline

### Installation

```bash
git clone https://github.com/leeroopedia/workflow-vibrantlabsai-ragas-custom-metric-creation.git
cd workflow-vibrantlabsai-ragas-custom-metric-creation
pip install -r requirements.txt
```

### Basic Usage

```bash
# Run all programmatic metric examples (no API key needed)
python scripts/run_all_examples.py --skip-llm

# Scaffold a new custom metric
python scripts/create_custom_metric.py --type numeric --name my_score
```

---

## Project Structure

```
workflow-vibrantlabsai-ragas-custom-metric-creation/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   └── metrics_config.yaml      # Default metric parameters
├── src/
│   ├── __init__.py
│   ├── metrics/
│   │   ├── __init__.py
│   │   ├── discrete_metrics.py  # @discrete_metric examples
│   │   ├── numeric_metrics.py   # @numeric_metric examples
│   │   ├── ranking_metrics.py   # @ranking_metric examples
│   │   └── llm_metrics.py       # LLM-based DiscreteMetric / NumericMetric
│   └── utils/
│       ├── __init__.py
│       └── sample_data.py       # Ready-made evaluation samples
├── examples/
│   ├── 01_discrete_metric.py    # Categorical metric walkthrough
│   ├── 02_numeric_metric.py     # Continuous score walkthrough
│   ├── 03_ranking_metric.py     # Ranking metric walkthrough
│   └── 04_evaluation_integration.py  # Plugging into evaluate()
├── scripts/
│   ├── run_all_examples.py      # Run every example end-to-end
│   └── create_custom_metric.py  # Scaffold a new metric from template
└── tests/
    └── test_metrics.py          # Pytest suite for all custom metrics
```

**Why this structure?** This is an evaluation/benchmarking workflow, so the layout separates metric definitions (`src/metrics/`) from demonstration scripts (`examples/`) and automation entry points (`scripts/`). Each metric type has its own module so you can import exactly what you need without pulling in unrelated dependencies.

---

## Configuration

`config/metrics_config.yaml` documents the default parameters for each metric. You don't need to modify it to run the examples, but it serves as a reference when creating your own metrics.

### Key Parameters

| Parameter | Metric Type | Description | Default |
|-----------|-------------|-------------|---------|
| `allowed_values` | Discrete | List of valid categorical labels | `["pass", "fail"]` |
| `allowed_values` | Numeric | `(min, max)` float range | `(0.0, 1.0)` |
| `allowed_values` | Ranking | Number of items in output list | `3` |
| `name` | All | Identifier used in evaluation results | Function name |

---

## Detailed Usage

### Step-by-Step Guide

The workflow follows five steps, matching the [Ragas Custom Metric Creation workflow](https://docs.ragas.io):

#### Step 1 -- Choose Metric Type

| Type | Output | When to use |
|------|--------|-------------|
| **Discrete** | Fixed categories (`"pass"`, `"fail"`, ...) | Binary or multi-class judgments |
| **Numeric** | Float in a range (e.g., 0.0--1.0) | Continuous quality scores |
| **Ranking** | Ordered list of items | Sorting / prioritization tasks |

#### Step 2 -- Define the Scoring Function

Write a Python function that accepts keyword arguments and returns a `MetricResult`:

```python
from ragas.metrics.result import MetricResult

def my_metric(response: str, reference: str) -> MetricResult:
    score = len(set(response.split()) & set(reference.split())) / max(len(reference.split()), 1)
    return MetricResult(value=round(score, 4), reason="Word overlap ratio.")
```

#### Step 3 -- Apply the Decorator

```python
from ragas.metrics import numeric_metric

@numeric_metric(name="word_overlap", allowed_values=(0.0, 1.0))
def word_overlap(response: str, reference: str) -> MetricResult:
    ...
```

The decorator adds `.score()`, `.ascore()`, `.batch_score()`, input validation, and output range checking.

#### Step 4 -- Test the Metric

```python
result = word_overlap.score(response="hello world", reference="hello there world")
print(result.value)   # 0.6667
print(result.reason)  # "Word overlap ratio."
```

#### Step 5 -- Integrate with Evaluation

```python
from ragas import EvaluationDataset, evaluate

dataset = EvaluationDataset.from_list([...])
results = evaluate(dataset=dataset, metrics=[word_overlap])
print(results.to_pandas())
```

### Advanced Options

- **LLM-based metrics**: Use `DiscreteMetric` or `NumericMetric` classes directly with a prompt template. See `src/metrics/llm_metrics.py`.
- **Async scoring**: All decorator-based metrics support `await metric.ascore(**kwargs)`.
- **Batch processing**: Use `metric.batch_score([{...}, {...}])` for multiple samples.
- **Scaffold tool**: Run `python scripts/create_custom_metric.py --type discrete --name my_check` to generate boilerplate.

---

## Development

### Running Tests

```bash
pip install pytest
pytest tests/ -v
```

### Code Style

The project follows standard Python conventions. Use `ruff` for linting:

```bash
pip install ruff
ruff check src/ tests/ examples/
```

---

## References

- [Ragas Documentation](https://docs.ragas.io)
- [Ragas Metrics Concepts](https://docs.ragas.io/en/latest/concepts/metrics/overview/)
- [Ragas GitHub Repository](https://github.com/explodinggradients/ragas)

---

## License

MIT
