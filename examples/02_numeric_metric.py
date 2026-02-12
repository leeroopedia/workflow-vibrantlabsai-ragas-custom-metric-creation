#!/usr/bin/env python3
"""
Example 2: Creating and using numeric (continuous) custom metrics.

Numeric metrics produce float scores within a defined range (e.g. 0.0 to 1.0).
This example shows two metrics:
  - keyword_coverage:     How well the response covers reference keywords.
  - response_conciseness: How concise the response is relative to the reference.

Usage:
    python examples/02_numeric_metric.py
"""

from src.metrics.numeric_metrics import keyword_coverage, response_conciseness
from src.utils.sample_data import get_sample_dataset


def main() -> None:
    samples = get_sample_dataset()

    # --- keyword_coverage ---
    print("=" * 60)
    print("Numeric Metric: keyword_coverage")
    print("=" * 60)

    for i, sample in enumerate(samples):
        result = keyword_coverage.score(
            response=sample["response"],
            reference=sample["reference"],
        )
        print(f"  Sample {i + 1}: score={result.value:.4f}  | {result.reason}")
    print()

    # --- response_conciseness ---
    print("=" * 60)
    print("Numeric Metric: response_conciseness")
    print("=" * 60)

    for i, sample in enumerate(samples):
        result = response_conciseness.score(
            response=sample["response"],
            reference=sample["reference"],
        )
        print(f"  Sample {i + 1}: score={result.value:.4f}  | {result.reason}")


if __name__ == "__main__":
    main()
