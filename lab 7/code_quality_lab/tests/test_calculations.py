import sys
from pathlib import Path


import pytest

from calculations import calculate_average, find_max, count_positive


def test_average_positive():
    assert calculate_average([10, 20, 30]) == 20


def test_average_single_value():
    assert calculate_average([5]) == 5


def test_average_negative():
    assert calculate_average([-10, 0, 10]) == 0


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_max_positive():
    assert find_max([1, 5, 3]) == 5


def test_max_all_negative():
    assert find_max([-10, -5, -20]) == -5


def test_count_positive_mixed():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_all_positive():
    assert count_positive([1, 2, 3]) == 3
