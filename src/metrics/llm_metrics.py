"""
LLM-based custom metrics using DiscreteMetric and NumericMetric classes.

These metrics use an LLM to perform the evaluation via structured prompts.
They require an LLM instance (created with ragas.llms.llm_factory) and an
OpenAI API key.
"""

from ragas.metrics import DiscreteMetric, NumericMetric


def create_tone_checker(allowed_tones: list[str] | None = None) -> DiscreteMetric:
    """
    Create an LLM-based metric that classifies the tone of a response.

    Args:
        allowed_tones: List of tone categories. Defaults to
            ["professional", "casual", "neutral"].

    Returns:
        A DiscreteMetric instance configured to evaluate response tone.
    """
    if allowed_tones is None:
        allowed_tones = ["professional", "casual", "neutral"]

    return DiscreteMetric(
        name="tone_checker",
        prompt=(
            "Analyze the tone of the following response and classify it.\n\n"
            "Response: {response}\n\n"
            "Classify the tone as one of: {allowed_values}.\n"
            "Provide your reasoning."
        ),
        allowed_values=allowed_tones,
    )


def create_relevance_scorer(
    min_score: float = 0.0,
    max_score: float = 1.0,
) -> NumericMetric:
    """
    Create an LLM-based metric that scores how relevant a response is to the query.

    Args:
        min_score: Minimum score value. Defaults to 0.0.
        max_score: Maximum score value. Defaults to 1.0.

    Returns:
        A NumericMetric instance configured to score response relevance.
    """
    return NumericMetric(
        name="relevance_scorer",
        prompt=(
            "Rate how relevant the following response is to the user's question.\n\n"
            "Question: {user_input}\n"
            "Response: {response}\n\n"
            "Provide a relevance score between {min_val} and {max_val}.\n"
            "Consider: Does the response directly address the question? "
            "Is the information accurate and on-topic?"
        ),
        allowed_values=(min_score, max_score),
    )
