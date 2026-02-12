#!/usr/bin/env python3
"""
Example 3: Creating and using ranking custom metrics.

Ranking metrics produce ordered lists of items. This example ranks
multiple candidate responses by relevance to the user query.

Usage:
    python examples/03_ranking_metric.py
"""

from src.metrics.ranking_metrics import response_ranker


def main() -> None:
    print("=" * 60)
    print("Ranking Metric: response_ranker")
    print("=" * 60)

    user_input = "What are the best practices for Python error handling?"
    responses = [
        "Python uses try/except blocks for error handling. Always catch specific exceptions.",
        "Machine learning models can be trained with scikit-learn.",
        "Best practices include using specific exception types, logging errors, and using context managers.",
        "Python is a popular programming language.",
        "Use try/except with finally blocks, create custom exception classes, and avoid bare except clauses.",
    ]

    result = response_ranker.score(user_input=user_input, responses=responses)

    print(f"  Query: {user_input}")
    print()
    print("  Ranked responses (most to least relevant):")
    for rank, resp in enumerate(result.value, 1):
        display = resp[:80] + "..." if len(resp) > 80 else resp
        print(f"    #{rank}: {display}")
    print()
    print(f"  Reason: {result.reason}")


if __name__ == "__main__":
    main()
