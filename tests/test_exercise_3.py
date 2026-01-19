"""Tests for exercise 3."""

import pytest

from exercises.exercise_3.solution import solve


class TestExercise3:
    """Test suite for exercise 3."""

    # ============ Tests with no overtime (hours <= 40) ============

    def test_no_hours_worked(self):
        """Test with zero hours worked."""
        result = solve(0, 10)
        assert result == 0

    def test_few_hours_no_overtime(self):
        """Test with few hours, no overtime."""
        result = solve(8, 10)
        assert result == 80

    def test_exactly_40_hours(self):
        """Test with exactly 40 hours (boundary)."""
        result = solve(40, 10)
        assert result == 400

    def test_under_40_hours(self):
        """Test with hours under 40."""
        result = solve(30, 15)
        assert result == 450

    def test_full_work_week_no_overtime(self):
        """Test with 40 hours, the standard work week."""
        result = solve(40, 20)
        assert result == 800

    # ============ Tests with overtime (hours > 40) ============

    def test_just_over_40_hours(self):
        """Test with just 1 hour of overtime."""
        result = solve(41, 10)
        # 40 * 10 + 1 * 15 = 400 + 15 = 415
        assert result == 415

    def test_moderate_overtime(self):
        """Test with moderate overtime (50 hours)."""
        result = solve(50, 10)
        # 40 * 10 + 10 * 15 = 400 + 150 = 550
        assert result == 550

    def test_significant_overtime(self):
        """Test with significant overtime (60 hours)."""
        result = solve(60, 20)
        # 40 * 20 + 20 * 30 = 800 + 600 = 1400
        assert result == 1400

    def test_heavy_overtime(self):
        """Test with heavy overtime (80 hours)."""
        result = solve(80, 15)
        # 40 * 15 + 40 * 22.5 = 600 + 900 = 1500
        assert result == 1500

    def test_double_shift_overtime(self):
        """Test with double shift (48 hours)."""
        result = solve(48, 12)
        # 40 * 12 + 8 * 18 = 480 + 144 = 624
        assert result == 624

    # ============ Tests with different rate values ============

    def test_decimal_rate_no_overtime(self):
        """Test with decimal hourly rate and no overtime."""
        result = solve(35, 10.50)
        # 35 * 10.50 = 367.5
        assert result == 367.5

    def test_decimal_rate_with_overtime(self):
        """Test with decimal hourly rate and overtime."""
        result = solve(45, 10.50)
        # 40 * 10.50 + 5 * 15.75 = 420 + 78.75 = 498.75
        assert result == 498.75

    def test_small_hourly_rate(self):
        """Test with small hourly rate."""
        result = solve(50, 5)
        # 40 * 5 + 10 * 7.5 = 200 + 75 = 275
        assert result == 275

    def test_large_hourly_rate(self):
        """Test with large hourly rate."""
        result = solve(45, 100)
        # 40 * 100 + 5 * 150 = 4000 + 750 = 4750
        assert result == 4750

    def test_fractional_rate(self):
        """Test with fractional hourly rate."""
        result = solve(40, 7.25)
        # 40 * 7.25 = 290
        assert result == 290

    # ============ Tests for overtime multiplier ============

    def test_overtime_rate_is_150_percent(self):
        """Test that overtime rate is exactly 150% of regular rate."""
        regular_rate = 20
        overtime_hours = 10
        # Overtime should be 10 * (20 * 1.5) = 10 * 30 = 300
        result = solve(50, regular_rate)
        expected = (40 * regular_rate) + (overtime_hours * regular_rate * 1.5)
        assert result == expected
        assert result == 800 + 300  # 800 from regular, 300 from overtime

    def test_overtime_calculation_precision(self):
        """Test precision of overtime calculation with decimals."""
        result = solve(45, 13.50)
        # 40 * 13.50 = 540
        # 5 * 13.50 * 1.5 = 5 * 20.25 = 101.25
        # Total = 641.25
        expected = 540 + 101.25
        assert result == expected
        assert result == 641.25

    # ============ Realistic scenarios ============

    def test_standard_full_time_employee_no_overtime(self):
        """Test standard full-time employee: 40 hours at $15/hour."""
        result = solve(40, 15)
        assert result == 600

    def test_standard_full_time_employee_with_overtime(self):
        """Test standard full-time employee with overtime: 48 hours at $15/hour."""
        result = solve(48, 15)
        # 40 * 15 + 8 * 22.5 = 600 + 180 = 780
        assert result == 780

    def test_part_time_employee(self):
        """Test part-time employee: 25 hours at $12/hour."""
        result = solve(25, 12)
        assert result == 300

    def test_minimum_wage_scenario(self):
        """Test with minimum wage and overtime."""
        result = solve(45, 7.25)
        # 40 * 7.25 + 5 * 10.875 = 290 + 54.375 = 344.375
        assert result == 344.375

    # ============ Edge cases ============

    def test_zero_rate(self):
        """Test with zero hourly rate."""
        result = solve(40, 0)
        assert result == 0

    def test_very_small_hours(self):
        """Test with very small hours value."""
        result = solve(0.5, 10)
        assert result == 5

    def test_very_large_hours(self):
        """Test with very large hours value."""
        result = solve(200, 20)
        # 40 * 20 + 160 * 30 = 800 + 4800 = 5600
        assert result == 5600

    def test_return_type_is_float(self):
        """Test that solve returns a float."""
        result = solve(40, 10)
        assert isinstance(result, (int, float))

    def test_return_value_positive(self):
        """Test that salary is non-negative."""
        result1 = solve(0, 10)
        result2 = solve(50, 15)
        assert result1 >= 0
        assert result2 > 0
