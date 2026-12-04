"""Unit tests for calculator add and subtract functions."""

from calculator import add, subtract


def test_add_integers():
    assert add(10, 5) == 15


def test_add_floats_and_negatives():
    assert add(-2.5, 7.5) == 5.0


def test_subtract_integers():
    assert subtract(20, 8) == 12


def test_subtract_negative_result():
    assert subtract(3, 10) == -7
