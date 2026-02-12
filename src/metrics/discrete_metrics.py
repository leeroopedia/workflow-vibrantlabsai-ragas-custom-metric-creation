"""
Discrete (categorical) custom metrics using @discrete_metric decorator.

Discrete metrics produce categorical outputs from a fixed set of allowed values,
such as "pass"/"fail" or "low"/"medium"/"high". They are suited for binary or
multi-class quality judgments.
"""

from ragas.metrics import discrete_metric
from ragas.metrics.result import MetricResult


@discrete_metric(
    name="response_completeness",
    allowed_values=["complete", "partial", "incomplete"],
)
def response_completeness(response: str, reference: str) -> MetricResult:
    """
    Evaluate whether a response covers all key points from the reference.

    Compares the response against the reference answer by checking how many
    reference sentences are reflected in the response text.

    Args:
        response: The generated response to evaluate.
        reference: The reference (ground truth) answer.

    Returns:
        MetricResult with value "complete", "partial", or "incomplete".
    """
    if not reference or not response:
        return MetricResult(
            value="incomplete",
            reason="Empty response or reference provided.",
        )

    # Split reference into key sentences and check coverage
    ref_sentences = [s.strip() for s in reference.split(".") if s.strip()]
    if not ref_sentences:
        return MetricResult(value="complete", reason="No reference points to check.")

    matched = 0
    for sentence in ref_sentences:
        # Check if key words from each reference sentence appear in the response
        key_words = [w.lower() for w in sentence.split() if len(w) > 3]
        if not key_words:
            matched += 1
            continue
        overlap = sum(1 for w in key_words if w in response.lower())
        if overlap / len(key_words) >= 0.5:
            matched += 1

    coverage = matched / len(ref_sentences)

    if coverage >= 0.8:
        return MetricResult(
            value="complete",
            reason=f"Covered {matched}/{len(ref_sentences)} reference points ({coverage:.0%}).",
        )
    elif coverage >= 0.4:
        return MetricResult(
            value="partial",
            reason=f"Covered {matched}/{len(ref_sentences)} reference points ({coverage:.0%}).",
        )
    else:
        return MetricResult(
            value="incomplete",
            reason=f"Covered {matched}/{len(ref_sentences)} reference points ({coverage:.0%}).",
        )


@discrete_metric(
    name="format_compliance",
    allowed_values=["pass", "fail"],
)
def format_compliance(response: str, expected_format: str) -> MetricResult:
    """
    Check whether a response conforms to an expected format specification.

    Supports checking for common format patterns like JSON, bullet lists,
    numbered lists, and markdown headers.

    Args:
        response: The generated response to evaluate.
        expected_format: Format descriptor, one of "json", "bullet_list",
            "numbered_list", or "markdown".

    Returns:
        MetricResult with value "pass" or "fail".
    """
    import json as json_module

    fmt = expected_format.lower().strip()

    if fmt == "json":
        try:
            json_module.loads(response)
            return MetricResult(value="pass", reason="Valid JSON structure.")
        except json_module.JSONDecodeError as e:
            return MetricResult(value="fail", reason=f"Invalid JSON: {e}")

    elif fmt == "bullet_list":
        lines = [line.strip() for line in response.strip().split("\n") if line.strip()]
        bullet_lines = [l for l in lines if l.startswith(("-", "*", "\u2022"))]
        if len(bullet_lines) >= len(lines) * 0.5 and bullet_lines:
            return MetricResult(
                value="pass",
                reason=f"{len(bullet_lines)}/{len(lines)} lines are bullet points.",
            )
        return MetricResult(
            value="fail",
            reason=f"Only {len(bullet_lines)}/{len(lines)} lines are bullet points.",
        )

    elif fmt == "numbered_list":
        lines = [line.strip() for line in response.strip().split("\n") if line.strip()]
        numbered = [l for l in lines if l and l[0].isdigit() and "." in l[:5]]
        if len(numbered) >= len(lines) * 0.5 and numbered:
            return MetricResult(
                value="pass",
                reason=f"{len(numbered)}/{len(lines)} lines are numbered items.",
            )
        return MetricResult(
            value="fail",
            reason=f"Only {len(numbered)}/{len(lines)} lines are numbered items.",
        )

    elif fmt == "markdown":
        has_headers = "#" in response
        has_structure = any(
            marker in response for marker in ["##", "**", "```", "- ", "1."]
        )
        if has_headers and has_structure:
            return MetricResult(value="pass", reason="Contains markdown formatting.")
        return MetricResult(
            value="fail",
            reason="Missing markdown headers or structural elements.",
        )

    return MetricResult(value="fail", reason=f"Unknown format type: {expected_format}")
