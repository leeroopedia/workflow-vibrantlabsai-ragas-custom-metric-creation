#!/usr/bin/env python3
"""
Interactive scaffold for creating a new custom metric.

Walks through the five workflow steps:
  1. Choose metric type (discrete / numeric / ranking)
  2. Define the metric function signature
  3. Apply the decorator
  4. Test with sample data
  5. Generate integration snippet

Usage:
    python scripts/create_custom_metric.py
    python scripts/create_custom_metric.py --type numeric --name my_score
    python scripts/create_custom_metric.py --help
"""

import argparse
import logging
import textwrap
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

TEMPLATES = {
    "discrete": textwrap.dedent("""\
        from ragas.metrics import discrete_metric
        from ragas.metrics.result import MetricResult


        @discrete_metric(
            name="{name}",
            allowed_values={allowed_values},
        )
        def {name}({params}) -> MetricResult:
            \"\"\"{docstring}\"\"\"
            # TODO: implement scoring logic
            return MetricResult(value="{default_value}", reason="Not yet implemented.")
    """),
    "numeric": textwrap.dedent("""\
        from ragas.metrics import numeric_metric
        from ragas.metrics.result import MetricResult


        @numeric_metric(
            name="{name}",
            allowed_values=({min_val}, {max_val}),
        )
        def {name}({params}) -> MetricResult:
            \"\"\"{docstring}\"\"\"
            # TODO: implement scoring logic
            return MetricResult(value=0.0, reason="Not yet implemented.")
    """),
    "ranking": textwrap.dedent("""\
        from ragas.metrics import ranking_metric
        from ragas.metrics.result import MetricResult


        @ranking_metric(
            name="{name}",
            allowed_values={num_items},
        )
        def {name}({params}) -> MetricResult:
            \"\"\"{docstring}\"\"\"
            # TODO: implement scoring logic
            return MetricResult(value=[], reason="Not yet implemented.")
    """),
}


def generate_metric(
    metric_type: str,
    name: str,
    params: str = "response: str, reference: str",
    docstring: str = "Custom evaluation metric.",
    allowed_values: str | None = None,
) -> str:
    """Generate metric source code from a template."""
    template = TEMPLATES[metric_type]

    if metric_type == "discrete":
        av = allowed_values or '["pass", "fail"]'
        default_value = eval(av)[0] if av else "pass"  # noqa: S307
        return template.format(
            name=name,
            params=params,
            docstring=docstring,
            allowed_values=av,
            default_value=default_value,
        )
    elif metric_type == "numeric":
        return template.format(
            name=name,
            params=params,
            docstring=docstring,
            min_val=0.0,
            max_val=1.0,
        )
    else:  # ranking
        return template.format(
            name=name,
            params=params,
            docstring=docstring,
            num_items=3,
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--type",
        choices=["discrete", "numeric", "ranking"],
        default="discrete",
        help="Metric type to scaffold (default: discrete).",
    )
    parser.add_argument(
        "--name",
        default="my_custom_metric",
        help="Name for the new metric (default: my_custom_metric).",
    )
    parser.add_argument(
        "--params",
        default="response: str, reference: str",
        help='Function parameters (default: "response: str, reference: str").',
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output file path. If omitted, prints to stdout.",
    )
    args = parser.parse_args()

    logger.info(
        "Generating %s metric scaffold: %s(%s)",
        args.type,
        args.name,
        args.params,
    )

    code = generate_metric(
        metric_type=args.type,
        name=args.name,
        params=args.params,
    )

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(code)
        logger.info("Metric scaffold written to %s", output_path)
    else:
        print(code)

    # Print integration hint
    print("\n# Integration snippet:")
    print(f"# from your_module import {args.name}")
    print(f"# result = {args.name}.score({args.params.split(':')[0].strip()}=..., ...)")
    print(f"# print(result.value, result.reason)")


if __name__ == "__main__":
    main()
