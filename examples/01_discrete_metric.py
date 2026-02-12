#!/usr/bin/env python3
"""
Example 1: Creating and using discrete (categorical) custom metrics.

Discrete metrics produce values from a fixed set of categories.
This example shows two metrics:
  - response_completeness: "complete" / "partial" / "incomplete"
  - format_compliance:     "pass" / "fail"

Usage:
    python examples/01_discrete_metric.py
"""

from src.metrics.discrete_metrics import response_completeness, format_compliance


def main() -> None:
    # --- response_completeness ---
    print("=" * 60)
    print("Discrete Metric: response_completeness")
    print("=" * 60)

    sample = {
        "response": (
            "Python is a high-level programming language that supports "
            "multiple paradigms and has a large standard library."
        ),
        "reference": (
            "Python is a high-level, interpreted programming language. "
            "It features dynamic typing, garbage collection, and a "
            "comprehensive standard library. Python supports multiple "
            "programming paradigms."
        ),
    }

    result = response_completeness.score(**sample)
    print(f"  Value:  {result.value}")
    print(f"  Reason: {result.reason}")
    print()

    # Incomplete example
    incomplete_sample = {
        "response": "Python is a language.",
        "reference": sample["reference"],
    }
    result2 = response_completeness.score(**incomplete_sample)
    print(f"  Incomplete Value:  {result2.value}")
    print(f"  Incomplete Reason: {result2.reason}")
    print()

    # --- format_compliance ---
    print("=" * 60)
    print("Discrete Metric: format_compliance")
    print("=" * 60)

    json_response = '{"name": "Alice", "age": 30}'
    result3 = format_compliance.score(response=json_response, expected_format="json")
    print(f"  JSON check Value:  {result3.value}")
    print(f"  JSON check Reason: {result3.reason}")
    print()

    bullet_response = "- Item 1\n- Item 2\n- Item 3"
    result4 = format_compliance.score(
        response=bullet_response, expected_format="bullet_list"
    )
    print(f"  Bullet check Value:  {result4.value}")
    print(f"  Bullet check Reason: {result4.reason}")


if __name__ == "__main__":
    main()
