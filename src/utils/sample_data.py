"""
Sample data for testing and demonstrating custom metrics.

Provides ready-made evaluation samples so that examples can run without
any external data sources.
"""

from typing import Dict, List


def get_sample_single_turn() -> Dict[str, str]:
    """
    Return a single evaluation sample with user_input, response, and reference.

    Returns:
        Dictionary with keys 'user_input', 'response', and 'reference'.
    """
    return {
        "user_input": "What is Python and what are its main features?",
        "response": (
            "Python is a high-level, interpreted programming language known for "
            "its readability and versatility. Its main features include dynamic "
            "typing, automatic memory management, a large standard library, and "
            "support for multiple programming paradigms including procedural, "
            "object-oriented, and functional programming."
        ),
        "reference": (
            "Python is a high-level, interpreted programming language. It features "
            "dynamic typing, garbage collection, and a comprehensive standard library. "
            "Python supports multiple programming paradigms, including procedural, "
            "object-oriented, and functional programming."
        ),
    }


def get_sample_dataset() -> List[Dict[str, str]]:
    """
    Return a list of evaluation samples for batch testing.

    Returns:
        List of dictionaries, each with 'user_input', 'response', and 'reference'.
    """
    return [
        {
            "user_input": "What is Python?",
            "response": (
                "Python is a high-level programming language used for web "
                "development, data science, and automation."
            ),
            "reference": (
                "Python is a high-level, interpreted programming language known "
                "for its readability and versatility."
            ),
        },
        {
            "user_input": "Explain machine learning in simple terms.",
            "response": (
                "Machine learning is a branch of AI where computers learn from "
                "data to make predictions or decisions without being explicitly "
                "programmed for every scenario."
            ),
            "reference": (
                "Machine learning is a subset of artificial intelligence that "
                "enables systems to learn and improve from experience without "
                "being explicitly programmed."
            ),
        },
        {
            "user_input": "What are the benefits of unit testing?",
            "response": (
                "Unit testing catches bugs early, makes refactoring safer, "
                "serves as documentation, and improves code design by encouraging "
                "modular architecture."
            ),
            "reference": (
                "Unit testing helps catch bugs early in development, facilitates "
                "safe refactoring, acts as living documentation, and promotes "
                "better code design through modularity."
            ),
        },
        {
            "user_input": "What is a REST API?",
            "response": "REST API stands for Representational State Transfer.",
            "reference": (
                "A REST API is an architectural style for building web services "
                "that uses HTTP methods to access and manipulate resources. "
                "It follows principles like statelessness, uniform interface, "
                "and client-server separation."
            ),
        },
        {
            "user_input": "Describe the CAP theorem.",
            "response": (
                "The CAP theorem states that a distributed system cannot "
                "simultaneously provide consistency, availability, and partition "
                "tolerance. In the event of a network partition, the system must "
                "choose between consistency and availability."
            ),
            "reference": (
                "The CAP theorem, proposed by Eric Brewer, states that it is "
                "impossible for a distributed data store to simultaneously provide "
                "more than two of the following three guarantees: consistency, "
                "availability, and partition tolerance."
            ),
        },
    ]
