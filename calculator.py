"""Core calculator module for collaborative feature development."""

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference of two numbers (a - b)."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of two numeric values (rejecting booleans/strings)."""
    if (
        isinstance(a, bool)
        or isinstance(b, bool)
        or not isinstance(a, (int, float))
        or not isinstance(b, (int, float))
    ):
        raise TypeError("multiply() expects int or float arguments")
    return a * b
