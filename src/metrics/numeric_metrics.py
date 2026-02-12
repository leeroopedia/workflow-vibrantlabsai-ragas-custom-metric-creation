"""
Numeric (continuous) custom metrics using @numeric_metric decorator.

Numeric metrics produce float scores within a defined range (e.g., 0.0 to 1.0).
They are suited for measuring degree of quality, similarity, or adherence on
a continuous scale.
"""

import math

from ragas.metrics import numeric_metric
from ragas.metrics.result import MetricResult


@numeric_metric(
    name="keyword_coverage",
    allowed_values=(0.0, 1.0),
)
def keyword_coverage(response: str, reference: str) -> MetricResult:
    """
    Measure how well the response covers important keywords from the reference.

    Extracts significant words (length > 3) from the reference and computes the
    fraction that appear in the response. Scores range from 0.0 (no overlap) to
    1.0 (all keywords present).

    Args:
        response: The generated response to evaluate.
        reference: The reference (ground truth) answer.

    Returns:
        MetricResult with a float value between 0.0 and 1.0.
    """
    if not reference or not response:
        return MetricResult(value=0.0, reason="Empty response or reference.")

    # Extract significant keywords from reference
    stop_words = {
        "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
        "have", "has", "had", "do", "does", "did", "will", "would", "shall",
        "should", "may", "might", "must", "can", "could", "this", "that",
        "these", "those", "with", "from", "into", "for", "and", "but", "not",
        "also", "very", "just", "about", "each", "which", "their", "there",
        "then", "than", "them", "they", "what", "when", "where", "who", "how",
    }
    ref_words = {
        w.lower().strip(".,!?;:'\"()[]")
        for w in reference.split()
        if len(w) > 3 and w.lower().strip(".,!?;:'\"()[]") not in stop_words
    }

    if not ref_words:
        return MetricResult(value=1.0, reason="No significant keywords in reference.")

    response_lower = response.lower()
    matched = sum(1 for w in ref_words if w in response_lower)
    score = matched / len(ref_words)

    return MetricResult(
        value=round(score, 4),
        reason=f"Matched {matched}/{len(ref_words)} keywords ({score:.1%}).",
    )


@numeric_metric(
    name="response_conciseness",
    allowed_values=(0.0, 1.0),
)
def response_conciseness(response: str, reference: str) -> MetricResult:
    """
    Measure how concise a response is relative to the reference.

    A concise response conveys the same information in fewer words. The score
    penalizes responses that are significantly longer than the reference while
    also penalizing responses that are too short to be informative.

    The scoring formula uses a Gaussian-like penalty centred on the reference
    length:
        score = exp(-0.5 * ((len_response - len_reference) / len_reference)^2)

    Args:
        response: The generated response to evaluate.
        reference: The reference (ground truth) answer.

    Returns:
        MetricResult with a float value between 0.0 and 1.0.
    """
    if not reference:
        return MetricResult(value=0.5, reason="No reference to compare against.")
    if not response:
        return MetricResult(value=0.0, reason="Empty response.")

    ref_len = len(reference.split())
    resp_len = len(response.split())

    if ref_len == 0:
        return MetricResult(value=0.5, reason="Reference has no words.")

    # Gaussian penalty: perfect score when lengths match, drops off as ratio diverges
    ratio_diff = (resp_len - ref_len) / ref_len
    score = math.exp(-0.5 * ratio_diff ** 2)
    score = round(max(0.0, min(1.0, score)), 4)

    if resp_len > ref_len:
        reason = f"Response is {resp_len - ref_len} words longer than reference ({resp_len} vs {ref_len})."
    elif resp_len < ref_len:
        reason = f"Response is {ref_len - resp_len} words shorter than reference ({resp_len} vs {ref_len})."
    else:
        reason = f"Response length matches reference ({resp_len} words)."

    return MetricResult(value=score, reason=reason)
