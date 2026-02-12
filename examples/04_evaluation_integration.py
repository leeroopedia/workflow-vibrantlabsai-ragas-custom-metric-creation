#!/usr/bin/env python3
"""
Example 4: Integrating custom metrics with Ragas evaluate().

This example demonstrates passing custom decorator-based metrics into the
standard Ragas evaluation pipeline alongside the built-in metrics.

Note: This example requires an OPENAI_API_KEY environment variable to be set,
because evaluate() uses an LLM internally for built-in metrics. If you only
want to run custom programmatic metrics, see the batch scoring approach below.

Usage:
    # With LLM (full evaluation pipeline):
    export OPENAI_API_KEY="your-key"
    python examples/04_evaluation_integration.py

    # Without LLM (batch scoring only, no API key needed):
    python examples/04_evaluation_integration.py --no-llm
"""

import argparse
import sys

from src.metrics.discrete_metrics import response_completeness
from src.metrics.numeric_metrics import keyword_coverage, response_conciseness
from src.utils.sample_data import get_sample_dataset


def run_batch_scoring() -> None:
    """Run custom metrics in batch mode without the evaluate() pipeline."""
    print("Running batch scoring (no LLM required)...")
    print("=" * 60)

    samples = get_sample_dataset()

    for i, sample in enumerate(samples):
        completeness = response_completeness.score(
            response=sample["response"],
            reference=sample["reference"],
        )
        coverage = keyword_coverage.score(
            response=sample["response"],
            reference=sample["reference"],
        )
        conciseness = response_conciseness.score(
            response=sample["response"],
            reference=sample["reference"],
        )

        print(f"Sample {i + 1}: {sample['user_input'][:50]}...")
        print(f"  completeness : {completeness.value}")
        print(f"  coverage     : {coverage.value:.4f}")
        print(f"  conciseness  : {conciseness.value:.4f}")
        print()


def run_evaluate_pipeline() -> None:
    """Run custom metrics through the Ragas evaluate() pipeline."""
    import os

    if not os.environ.get("OPENAI_API_KEY"):
        print(
            "ERROR: OPENAI_API_KEY not set. Run with --no-llm for batch scoring,\n"
            "or set the environment variable for the full evaluation pipeline."
        )
        sys.exit(1)

    from ragas import EvaluationDataset, evaluate

    print("Running Ragas evaluate() pipeline...")
    print("=" * 60)

    samples = get_sample_dataset()
    dataset = EvaluationDataset.from_list(samples)

    results = evaluate(
        dataset=dataset,
        metrics=[keyword_coverage, response_conciseness],
        show_progress=True,
    )

    print("\nAggregated Results:")
    print(results)

    df = results.to_pandas()
    print("\nPer-sample Results:")
    print(df.to_string(index=False))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Integrate custom metrics with Ragas evaluate().",
    )
    parser.add_argument(
        "--no-llm",
        action="store_true",
        help="Run batch scoring only (no LLM / API key required).",
    )
    args = parser.parse_args()

    if args.no_llm:
        run_batch_scoring()
    else:
        run_evaluate_pipeline()


if __name__ == "__main__":
    main()
