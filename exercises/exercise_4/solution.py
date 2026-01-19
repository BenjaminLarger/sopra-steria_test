import json
from pathlib import Path
from typing import TypedDict


class Food(TypedDict):
    """Represents a food item."""

    categoría: str
    nombre: str


def validate_foods(data: list) -> list[Food]:
    if not isinstance(data, list):
        raise ValueError(
            f"Expected a list of foods, got {type(data).__name__}"
        )

    if not data:
        raise ValueError("Food list cannot be empty")

    for i, item in enumerate(data):
        if not isinstance(item, dict):
            raise ValueError(
                f"Item {i}: expected a dictionary, got {type(item).__name__}"
            )

        if "categoría" not in item:
            raise ValueError(f"Item {i}: missing required field 'categoría'")

        if "nombre" not in item:
            raise ValueError(f"Item {i}: missing required field 'nombre'")

        if not isinstance(item["categoría"], str):
            raise ValueError(
                f"Item {i}: 'categoría' must be a string, "
                f"got {type(item['categoría']).__name__}"
            )

        if not isinstance(item["nombre"], str):
            raise ValueError(
                f"Item {i}: 'nombre' must be a string, "
                f"got {type(item['nombre']).__name__}"
            )

        if not item["categoría"].strip():
            raise ValueError(f"Item {i}: 'categoría' cannot be empty")

        if not item["nombre"].strip():
            raise ValueError(f"Item {i}: 'nombre' cannot be empty")

    return data


def load_foods(
    filepath: str = "AlimentaciónJSON.json",
) -> list[Food]:
    # Handle both relative and absolute paths
    file_path = Path(filepath)
    if not file_path.is_absolute():
        # If relative path, look from project root
        project_root = Path(__file__).parent.parent.parent
        file_path = project_root / filepath

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return validate_foods(data)
    except FileNotFoundError as e:
        raise FileNotFoundError(
            f"Food data file not found: {file_path}"
        ) from e
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(
            f"Invalid JSON in file {file_path}: {e.msg}",
            e.doc,
            e.pos,
        ) from e
    except ValueError as e:
        raise ValueError(
            f"Invalid food data structure in {file_path}: {e}"
        ) from e


def organize_by_category(foods: list[Food]) -> dict[str, list[str]]:
    organized: dict[str, list[str]] = {}
    for food in foods:
        category = food["categoría"]
        name = food["nombre"]

        if category not in organized:
            organized[category] = []

        organized[category].append(name)

    # Sort the food names within each category for consistency
    for category in organized:
        organized[category] = sorted(organized[category])

    return organized


def get_unique_foods(foods: list[Food]) -> list[str]:
    food_counts: dict[str, int] = {}
    for food in foods:
        name = food["nombre"]
        food_counts[name] = food_counts.get(name, 0) + 1

    unique = [name for name, count in food_counts.items() if count == 1]
    return sorted(unique)


def get_repeated_foods_count(foods: list[Food]) -> dict[str, int]:
    food_counts: dict[str, int] = {}
    for food in foods:
        name = food["nombre"]
        food_counts[name] = food_counts.get(name, 0) + 1

    repeated = {
        name: count for name, count in food_counts.items() if count > 1
    }
    # Sort by food name for consistency
    return dict(sorted(repeated.items()))


def solve() -> dict:
    foods = load_foods()

    return {
        "organized_by_category": organize_by_category(foods),
        "unique_foods": get_unique_foods(foods),
        "repeated_foods_count": get_repeated_foods_count(foods),
    }
