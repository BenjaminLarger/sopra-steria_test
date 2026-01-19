from typing import TypedDict, List


class Person(TypedDict):
    """Represents a person with age and sex."""
    age: int
    sex: str  # "M" for male, "F" for female


class Statistics(TypedDict):
    """Statistics result for people classification."""
    adults_count: int
    minors_count: int
    adult_males_count: int
    minor_females_count: int
    adults_percentage: float
    women_percentage: float


def solve(people: List[Person]) -> Statistics:
    total_people = len(people)

    # Count statistics
    adults_count = sum(1 for p in people if p["age"] >= 18)
    minors_count = total_people - adults_count
    adult_males_count = sum(
        1 for p in people if p["age"] >= 18 and p["sex"].upper() == "M"
    )
    minor_females_count = sum(
        1 for p in people if p["age"] < 18 and p["sex"].upper() == "F"
    )
    women_count = sum(1 for p in people if p["sex"].upper() == "F")

    # Calculate percentages
    adults_percentage = (adults_count / total_people * 100) if total_people > 0 else 0
    women_percentage = (women_count / total_people * 100) if total_people > 0 else 0

    return {
        "adults_count": adults_count,
        "minors_count": minors_count,
        "adult_males_count": adult_males_count,
        "minor_females_count": minor_females_count,
        "adults_percentage": round(adults_percentage, 2),
        "women_percentage": round(women_percentage, 2),
    }
