"""Tests for exercise 2."""

import pytest

from exercises.exercise_2.solution import solve


class TestExercise2:
    """Test suite for exercise 2."""

    def test_balanced_population(self):
        """Test with balanced population of 50 people."""
        people = [
            {"age": 25, "sex": "M"},
            {"age": 30, "sex": "F"},
            {"age": 17, "sex": "M"},
            {"age": 16, "sex": "F"},
            {"age": 45, "sex": "M"},
        ] * 10  # 50 people total

        result = solve(people)

        assert result["adults_count"] == 30  # 25, 30, 45 pattern (3 per 5) * 10
        assert result["minors_count"] == 20  # 17, 16 pattern (2 per 5) * 10
        assert result["women_percentage"] == 40.0  # 2 females per 5 = 20/50 = 40%
        assert len([p for p in people]) == 50

    def test_all_adults(self):
        """Test with all people of legal age."""
        people = [{"age": 18 + i, "sex": "M" if i % 2 == 0 else "F"} for i in range(50)]
        result = solve(people)

        assert result["adults_count"] == 50
        assert result["minors_count"] == 0
        assert result["adults_percentage"] == 100.0
        assert result["minor_females_count"] == 0

    def test_all_minors(self):
        """Test with all minors."""
        people = [{"age": i, "sex": "M" if i % 2 == 0 else "F"} for i in range(10, 17)]
        result = solve(people)

        assert result["adults_count"] == 0
        assert result["minors_count"] == len(people)
        assert result["adults_percentage"] == 0.0
        assert result["adult_males_count"] == 0

    def test_all_males(self):
        """Test with all male population."""
        people = [{"age": 15 + i, "sex": "M"} for i in range(50)]
        result = solve(people)

        assert result["women_percentage"] == 0.0
        adults_males = sum(1 for p in people if p["age"] >= 18)
        assert result["adult_males_count"] == adults_males
        assert result["minor_females_count"] == 0

    def test_all_females(self):
        """Test with all female population."""
        people = [{"age": 15 + i, "sex": "F"} for i in range(50)]
        result = solve(people)

        assert result["women_percentage"] == 100.0
        assert result["minor_females_count"] == sum(1 for p in people if p["age"] < 18)

    def test_exactly_18_boundary(self):
        """Test age boundary at 18."""
        people = [
            {"age": 17, "sex": "M"},
            {"age": 18, "sex": "M"},
            {"age": 17, "sex": "F"},
            {"age": 18, "sex": "F"},
        ]
        result = solve(people)

        assert result["adults_count"] == 2  # ages 18, 18
        assert result["minors_count"] == 2  # ages 17, 17
        assert result["adult_males_count"] == 1

    def test_percentage_calculation_precision(self):
        """Test that percentages are calculated with correct precision."""
        people = [{"age": 20, "sex": "M"}, {"age": 20, "sex": "F"}]
        result = solve(people)

        assert result["adults_percentage"] == 100.0
        assert result["women_percentage"] == 50.0
        assert isinstance(result["adults_percentage"], float)
        assert isinstance(result["women_percentage"], float)

    def test_mixed_50_person_scenario(self):
        """Test with realistic mixed 50-person scenario."""
        people = (
            [{"age": 25, "sex": "M"}] * 10 +
            [{"age": 30, "sex": "F"}] * 12 +
            [{"age": 15, "sex": "M"}] * 8 +
            [{"age": 16, "sex": "F"}] * 15 +
            [{"age": 45, "sex": "M"}] * 5
        )
        result = solve(people)

        assert result["adults_count"] == 27  # 10 + 12 + 5
        assert result["minors_count"] == 23  # 8 + 15
        assert result["adult_males_count"] == 15  # 10 + 5
        assert result["minor_females_count"] == 15
        assert result["women_percentage"] == 54.0  # 27 out of 50
        assert result["adults_percentage"] == 54.0

    def test_single_person(self):
        """Test with a single person."""
        people = [{"age": 25, "sex": "F"}]
        result = solve(people)

        assert result["adults_count"] == 1
        assert result["minors_count"] == 0
        assert result["women_percentage"] == 100.0
        assert result["adults_percentage"] == 100.0

    def test_minor_female_count_accuracy(self):
        """Test accurate counting of minor females."""
        people = [
            {"age": 10, "sex": "F"},
            {"age": 15, "sex": "F"},
            {"age": 20, "sex": "F"},
            {"age": 12, "sex": "M"},
            {"age": 25, "sex": "M"},
        ]
        result = solve(people)

        assert result["minor_females_count"] == 2  # ages 10, 15
        assert result["minors_count"] == 3  # ages 10, 15, 12

    def test_case_insensitive_sex(self):
        """Test that sex designation is case-insensitive."""
        people = [
            {"age": 25, "sex": "m"},
            {"age": 30, "sex": "F"},
            {"age": 20, "sex": "M"},
            {"age": 16, "sex": "f"},
        ]
        result = solve(people)

        assert result["women_percentage"] == 50.0
        assert result["adult_males_count"] == 2  # m, M

    def test_return_type(self):
        """Test that solve returns correct structure."""
        people = [{"age": 25, "sex": "M"}, {"age": 16, "sex": "F"}]
        result = solve(people)

        required_keys = {
            "adults_count",
            "minors_count",
            "adult_males_count",
            "minor_females_count",
            "adults_percentage",
            "women_percentage",
        }
        assert set(result.keys()) == required_keys
        assert all(isinstance(result[k], (int, float)) for k in required_keys)
