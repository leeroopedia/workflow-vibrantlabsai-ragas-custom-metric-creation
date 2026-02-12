#!/usr/bin/env python3
"""
Run all custom metric examples sequentially.

This script executes every example in the examples/ directory to demonstrate
the full Custom Metric Creation workflow. No API key is required for the
programmatic metrics; only the LLM-based examples need OPENAI_API_KEY.

Usage:
    python scripts/run_all_examples.py
    python scripts/run_all_examples.py --help
"""

import argparse
import logging
import subprocess
import sys
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--skip-llm",
        action="store_true",
        help="Skip examples that require an LLM / API key.",
    )
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parent.parent
    examples_dir = project_root / "examples"

    # Ordered list of example scripts
    example_files = sorted(examples_dir.glob("*.py"))
    if not example_files:
        logger.error("No example files found in %s", examples_dir)
        sys.exit(1)

    logger.info("Found %d example(s) to run.", len(example_files))

    failed = []
    for example in example_files:
        logger.info("Running %s ...", example.name)
        print("\n" + "#" * 70)
        print(f"# {example.name}")
        print("#" * 70 + "\n")

        cmd = [sys.executable, str(example)]
        # For the evaluation integration example, pass --no-llm when skipping LLM
        if args.skip_llm and "evaluation_integration" in example.name:
            cmd.append("--no-llm")

        result = subprocess.run(cmd, cwd=str(project_root))
        if result.returncode != 0:
            logger.warning("Example %s exited with code %d", example.name, result.returncode)
            failed.append(example.name)

    print("\n" + "=" * 70)
    if failed:
        logger.warning("Some examples failed: %s", ", ".join(failed))
        sys.exit(1)
    else:
        logger.info("All examples completed successfully.")


if __name__ == "__main__":
    main()
