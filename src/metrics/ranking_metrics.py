"""
Ranking custom metrics using @ranking_metric decorator.

Ranking metrics produce ordered lists of items. They are suited for tasks
that require sorting, prioritization, or comparison across multiple candidates.
"""

from ragas.metrics import ranking_metric
from ragas.metrics.result import MetricResult


@ranking_metric(
    name="response_ranker",
    allowed_values=3,
)
def response_ranker(
    user_input: str,
    responses: list,
) -> MetricResult:
    """
    Rank multiple candidate responses by relevance to the user input.

    Uses word overlap between the user input and each candidate response as a
    simple relevance proxy. Returns the top-3 responses ordered from most to
    least relevant.

    Args:
        user_input: The original user query.
        responses: A list of candidate response strings to rank.

    Returns:
        MetricResult with a list of the top 3 ranked response strings.
    """
    if not responses:
        return MetricResult(value=[], reason="No responses provided.")

    query_words = {w.lower().strip(".,!?;:'\"()[]") for w in user_input.split() if len(w) > 2}

    scored = []
    for resp in responses:
        resp_words = {w.lower().strip(".,!?;:'\"()[]") for w in resp.split()}
        overlap = len(query_words & resp_words)
        # Normalise by query length to get relevance fraction
        relevance = overlap / max(len(query_words), 1)
        scored.append((relevance, resp))

    # Sort by relevance descending
    scored.sort(key=lambda x: x[0], reverse=True)

    # Take top N (allowed_values = 3)
    top_n = 3
    ranked = [item[1] for item in scored[:top_n]]

    # Pad with empty strings if fewer candidates than required
    while len(ranked) < top_n:
        ranked.append("")

    scores_str = ", ".join(f"{s[0]:.2f}" for s in scored[:top_n])
    return MetricResult(
        value=ranked,
        reason=f"Relevance scores: [{scores_str}].",
    )
