"""Tests for custom metrics."""

import pytest

from src.metrics.discrete_metrics import response_completeness, format_compliance
from src.metrics.numeric_metrics import keyword_coverage, response_conciseness
from src.metrics.ranking_metrics import response_ranker


class TestResponseCompleteness:
    def test_complete_response(self):
        result = response_completeness.score(
            response=(
                "Python is a high-level, interpreted programming language. "
                "It features dynamic typing, garbage collection, and a "
                "comprehensive standard library."
            ),
            reference=(
                "Python is a high-level, interpreted programming language. "
                "It features dynamic typing, garbage collection, and a "
                "comprehensive standard library."
            ),
        )
        assert result.value == "complete"

    def test_incomplete_response(self):
        result = response_completeness.score(
            response="Python is a language.",
            reference=(
                "Python is a high-level, interpreted programming language. "
                "It features dynamic typing, garbage collection, and a "
                "comprehensive standard library. Python supports multiple "
                "programming paradigms."
            ),
        )
        assert result.value in ("partial", "incomplete")

    def test_empty_response(self):
        result = response_completeness.score(response="", reference="Some reference.")
        assert result.value == "incomplete"


class TestFormatCompliance:
    def test_valid_json(self):
        result = format_compliance.score(
            response='{"key": "value"}', expected_format="json"
        )
        assert result.value == "pass"

    def test_invalid_json(self):
        result = format_compliance.score(
            response="not json at all", expected_format="json"
        )
        assert result.value == "fail"

    def test_bullet_list(self):
        result = format_compliance.score(
            response="- item 1\n- item 2\n- item 3",
            expected_format="bullet_list",
        )
        assert result.value == "pass"


class TestKeywordCoverage:
    def test_full_coverage(self):
        text = "Python is a programming language with dynamic typing."
        result = keyword_coverage.score(response=text, reference=text)
        assert result.value >= 0.8

    def test_no_coverage(self):
        result = keyword_coverage.score(
            response="The weather is nice today.",
            reference="Python is a programming language.",
        )
        assert result.value <= 0.5

    def test_empty_inputs(self):
        result = keyword_coverage.score(response="", reference="Some text.")
        assert result.value == 0.0


class TestResponseConciseness:
    def test_matching_length(self):
        text = "Python is a high-level interpreted programming language."
        result = response_conciseness.score(response=text, reference=text)
        assert result.value == 1.0

    def test_much_longer_response(self):
        result = response_conciseness.score(
            response="word " * 200,
            reference="word " * 10,
        )
        assert result.value < 0.5


class TestResponseRanker:
    def test_ranking_order(self):
        result = response_ranker.score(
            user_input="Python programming",
            responses=[
                "Java is a compiled language.",
                "Python programming is great for beginners.",
                "Cooking recipes are fun.",
            ],
        )
        assert isinstance(result.value, list)
        assert len(result.value) == 3
        # The most relevant response should be ranked first
        assert "Python" in result.value[0]

    def test_empty_responses(self):
        result = response_ranker.score(
            user_input="test query",
            responses=[],
        )
        assert result.value == []
