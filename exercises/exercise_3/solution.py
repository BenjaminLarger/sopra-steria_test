def solve(hours_worked: float, hourly_rate: float) -> float:
    if hours_worked <= 40:
        # All hours at regular rate
        return hours_worked * hourly_rate
    else:
        # First 40 hours at regular rate, remaining at 1.5x rate
        regular_hours = 40
        overtime_hours = hours_worked - 40
        overtime_rate = hourly_rate * 1.5

        return (regular_hours * hourly_rate) + (overtime_hours * overtime_rate)
