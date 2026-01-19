"""Tests for exercise 1."""

import pytest

from exercises.exercise_1.solution import solve


class TestExercise1:
    """Test suite for exercise 1."""

    def test_even_number_6(self):
        """Test with even number 6."""
        assert solve(6) == [6, 4, 2, 0]

    def test_even_number_10(self):
        """Test with even number 10."""
        assert solve(10) == [10, 8, 6, 4, 2, 0]

    def test_even_number_2(self):
        """Test with even number 2."""
        assert solve(2) == [2, 0]

    def test_even_number_0(self):
        """Test with even number 0."""
        assert solve(0) == [0]

    def test_odd_number_7(self):
        """Test with odd number 7."""
        assert solve(7) == [7, 5, 3, 1]

    def test_odd_number_9(self):
        """Test with odd number 9."""
        assert solve(9) == [9, 7, 5, 3, 1]

    def test_odd_number_1(self):
        """Test with odd number 1."""
        assert solve(1) == [1]

    def test_odd_number_5(self):
        """Test with odd number 5."""
        assert solve(5) == [5, 3, 1]

    def test_large_even(self):
        """Test with large even number."""
        result = solve(100)
        assert result[0] == 100
        assert result[-1] == 0
        assert len(result) == 51
        assert all(x % 2 == 0 for x in result)

    def test_large_odd(self):
        """Test with large odd number."""
        result = solve(99)
        assert result[0] == 99
        assert result[-1] == 1
        assert len(result) == 50
        assert all(x % 2 == 1 for x in result)

    def test_descending_order_even(self):
        """Test that even results are in descending order."""
        result = solve(20)
        assert result == sorted(result, reverse=True)

    def test_descending_order_odd(self):
        """Test that odd results are in descending order."""
        result = solve(19)
        assert result == sorted(result, reverse=True)
