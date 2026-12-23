import pytest

from calculations import (
    analyze_numbers,
    calculate_average,
    count_positive,
    find_max,
)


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


def test_max_empty_list():
    with pytest.raises(ValueError):
        find_max([])


def test_count_positive_mixed():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_all_positive():
    assert count_positive([1, 2, 3]) == 3


def test_analyze_positive_numbers():
    assert analyze_numbers([10, 20, 30]) == (10, 30, 20)


def test_analyze_negative_numbers():
    result = analyze_numbers([-10, -5, -20])
    assert result[0] == -20
    assert result[1] == -5
    assert result[2] == pytest.approx(-35 / 3)


def test_analyze_mixed_numbers():
    assert analyze_numbers([-1, 0, 1]) == (-1, 1, 0)


def test_analyze_single_value():
    assert analyze_numbers([42]) == (42, 42, 42)


def test_analyze_all_zeros():
    assert analyze_numbers([0, 0, 0]) == (0, 0, 0)


def test_analyze_empty_list():
    with pytest.raises(ValueError):
        analyze_numbers([])
