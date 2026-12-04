"""Unit tests for calculator multiply function and type validation."""

import pytest
from calculator import multiply


def test_multiply_numbers():
    assert multiply(6, 7) == 42
    assert multiply(2.5, 4) == 10.0
    assert multiply(-3, 0) == 0


def test_multiply_rejects_invalid_types():
    with pytest.raises(TypeError):
        multiply("abc", 3)
    with pytest.raises(TypeError):
        multiply(True, 5)
