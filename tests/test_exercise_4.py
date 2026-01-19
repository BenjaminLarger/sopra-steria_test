"""Tests for exercise 4."""

import json

import pytest

from exercises.exercise_4.solution import (
    validate_foods,
    load_foods,
    organize_by_category,
    get_unique_foods,
    get_repeated_foods_count,
    solve,
)


class TestValidateFoods:
    """Tests for validate_foods function."""

    def test_valid_foods(self):
        """Test validation passes for valid food data."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
        ]
        result = validate_foods(foods)
        assert result == foods

    def test_not_a_list(self):
        """Test that ValueError is raised if data is not a list."""
        with pytest.raises(ValueError, match="Expected a list of foods"):
            validate_foods({"categoría": "Fruta", "nombre": "Manzana"})

    def test_empty_list(self):
        """Test that ValueError is raised if list is empty."""
        with pytest.raises(ValueError, match="Food list cannot be empty"):
            validate_foods([])

    def test_item_not_dict(self):
        """Test that ValueError is raised if item is not a dictionary."""
        foods = ["Manzana"]
        with pytest.raises(ValueError, match="expected a dictionary"):
            validate_foods(foods)

    def test_missing_categoria(self):
        """Test that ValueError is raised if categoría field is missing."""
        foods = [{"nombre": "Manzana"}]
        with pytest.raises(ValueError, match="missing required field 'categoría'"):
            validate_foods(foods)

    def test_missing_nombre(self):
        """Test that ValueError is raised if nombre field is missing."""
        foods = [{"categoría": "Fruta"}]
        with pytest.raises(ValueError, match="missing required field 'nombre'"):
            validate_foods(foods)

    def test_categoria_not_string(self):
        """Test that ValueError is raised if categoría is not a string."""
        foods = [{"categoría": 123, "nombre": "Manzana"}]
        with pytest.raises(ValueError, match="'categoría' must be a string"):
            validate_foods(foods)

    def test_nombre_not_string(self):
        """Test that ValueError is raised if nombre is not a string."""
        foods = [{"categoría": "Fruta", "nombre": 456}]
        with pytest.raises(ValueError, match="'nombre' must be a string"):
            validate_foods(foods)

    def test_empty_categoria(self):
        """Test that ValueError is raised if categoría is empty string."""
        foods = [{"categoría": "   ", "nombre": "Manzana"}]
        with pytest.raises(ValueError, match="'categoría' cannot be empty"):
            validate_foods(foods)

    def test_empty_nombre(self):
        """Test that ValueError is raised if nombre is empty string."""
        foods = [{"categoría": "Fruta", "nombre": ""}]
        with pytest.raises(ValueError, match="'nombre' cannot be empty"):
            validate_foods(foods)

    def test_multiple_items_error_at_second(self):
        """Test that error message includes item index for problematic item."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura"},  # Missing nombre
        ]
        with pytest.raises(ValueError, match="Item 1"):
            validate_foods(foods)


class TestLoadFoods:
    """Tests for load_foods function."""

    def test_load_foods_success(self):
        """Test successful loading of foods from JSON file."""
        foods = load_foods()
        assert isinstance(foods, list)
        assert len(foods) > 0
        # Check structure of first item
        if foods:
            assert "categoría" in foods[0]
            assert "nombre" in foods[0]

    def test_load_foods_file_not_found(self):
        """Test that FileNotFoundError is raised for missing file."""
        with pytest.raises(FileNotFoundError):
            load_foods("nonexistent_file.json")

    def test_load_foods_invalid_json(self, tmp_path):
        """Test that JSONDecodeError is raised for invalid JSON."""
        # Create a temporary file with invalid JSON
        invalid_json_file = tmp_path / "invalid.json"
        invalid_json_file.write_text("{ invalid json }")

        with pytest.raises(json.JSONDecodeError):
            load_foods(str(invalid_json_file))

    def test_load_foods_invalid_structure(self, tmp_path):
        """Test that ValueError is raised for valid JSON with invalid structure."""
        # Create a temporary file with valid JSON but wrong structure
        invalid_structure_file = tmp_path / "invalid_structure.json"
        invalid_structure_file.write_text('{"key": "value"}')

        with pytest.raises(ValueError):
            load_foods(str(invalid_structure_file))

    def test_load_foods_missing_field(self, tmp_path):
        """Test that ValueError is raised when required field is missing."""
        # Create a temporary file with valid JSON but missing required field
        invalid_data_file = tmp_path / "missing_field.json"
        invalid_data_file.write_text('[{"nombre": "Manzana"}]')

        with pytest.raises(ValueError, match="missing required field 'categoría'"):
            load_foods(str(invalid_data_file))


class TestOrganizeByCategory:
    """Tests for organize_by_category function."""

    def test_single_category(self):
        """Test organizing foods in a single category."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Plátano"},
        ]
        result = organize_by_category(foods)
        assert result == {"Fruta": ["Manzana", "Plátano"]}

    def test_multiple_categories(self):
        """Test organizing foods in multiple categories."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Fruta", "nombre": "Plátano"},
        ]
        result = organize_by_category(foods)
        assert result == {
            "Fruta": ["Manzana", "Plátano"],
            "Verdura": ["Zanahoria"],
        }

    def test_foods_sorted_within_category(self):
        """Test that foods are sorted alphabetically within each category."""
        foods = [
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Verdura", "nombre": "Apio"},
            {"categoría": "Verdura", "nombre": "Brócoli"},
        ]
        result = organize_by_category(foods)
        assert result["Verdura"] == ["Apio", "Brócoli", "Zanahoria"]

    def test_empty_list(self):
        """Test with empty food list."""
        result = organize_by_category([])
        assert result == {}

    def test_duplicate_foods_same_category(self):
        """Test that duplicate foods in same category are both included."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
        ]
        result = organize_by_category(foods)
        assert result == {"Fruta": ["Manzana", "Manzana"]}

    def test_special_characters_in_category(self):
        """Test categories with special characters."""
        foods = [
            {"categoría": "ProteinaAnimal", "nombre": "Huevo"},
            {"categoría": "ProteinaAnimal", "nombre": "Carne"},
        ]
        result = organize_by_category(foods)
        assert result == {"ProteinaAnimal": ["Carne", "Huevo"]}


class TestGetUniqueFoods:
    """Tests for get_unique_foods function."""

    def test_all_unique(self):
        """Test when all foods are unique."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Plátano"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
        ]
        result = get_unique_foods(foods)
        assert result == ["Manzana", "Plátano", "Zanahoria"]

    def test_some_repeated(self):
        """Test when some foods are repeated."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Fruta", "nombre": "Plátano"},
        ]
        result = get_unique_foods(foods)
        assert result == ["Plátano"]

    def test_no_unique_foods(self):
        """Test when no foods are unique (all are repeated)."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
        ]
        result = get_unique_foods(foods)
        assert result == []

    def test_empty_list(self):
        """Test with empty food list."""
        result = get_unique_foods([])
        assert result == []

    def test_single_food(self):
        """Test with single food item (always unique)."""
        foods = [{"categoría": "Fruta", "nombre": "Manzana"}]
        result = get_unique_foods(foods)
        assert result == ["Manzana"]

    def test_sorted_output(self):
        """Test that unique foods are returned in sorted order."""
        foods = [
            {"categoría": "Fruta", "nombre": "Zanahoria"},
            {"categoría": "Fruta", "nombre": "Apio"},
            {"categoría": "Fruta", "nombre": "Manzana"},
        ]
        result = get_unique_foods(foods)
        assert result == ["Apio", "Manzana", "Zanahoria"]

    def test_repeated_three_times(self):
        """Test foods repeated three or more times are excluded."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
        ]
        result = get_unique_foods(foods)
        assert result == ["Zanahoria"]


class TestGetRepeatedFoodsCount:
    """Tests for get_repeated_foods_count function."""

    def test_no_repeated_foods(self):
        """Test when no foods are repeated."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Plátano"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
        ]
        result = get_repeated_foods_count(foods)
        assert result == {}

    def test_some_repeated(self):
        """Test when some foods are repeated."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Fruta", "nombre": "Plátano"},
        ]
        result = get_repeated_foods_count(foods)
        assert result == {"Manzana": 2}

    def test_multiple_repeated(self):
        """Test multiple foods with different repetition counts."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Fruta", "nombre": "Plátano"},
        ]
        result = get_repeated_foods_count(foods)
        assert result == {"Manzana": 3, "Zanahoria": 2}

    def test_empty_list(self):
        """Test with empty food list."""
        result = get_repeated_foods_count([])
        assert result == {}

    def test_sorted_output(self):
        """Test that repeated foods are returned in sorted order by name."""
        foods = [
            {"categoría": "Fruta", "nombre": "Zanahoria"},
            {"categoría": "Fruta", "nombre": "Zanahoria"},
            {"categoría": "Fruta", "nombre": "Apio"},
            {"categoría": "Fruta", "nombre": "Apio"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
        ]
        result = get_repeated_foods_count(foods)
        # Check order: Apio, Manzana, Zanahoria (alphabetical)
        assert list(result.keys()) == ["Apio", "Manzana", "Zanahoria"]

    def test_repeated_across_categories(self):
        """Test same food name repeated across different categories."""
        foods = [
            {"categoría": "Fruta", "nombre": "Tomate"},
            {"categoría": "Verdura", "nombre": "Tomate"},
            {"categoría": "Fruta", "nombre": "Tomate"},
        ]
        result = get_repeated_foods_count(foods)
        assert result == {"Tomate": 3}

    def test_all_foods_repeated(self):
        """Test when all foods are repeated."""
        foods = [
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Fruta", "nombre": "Manzana"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
            {"categoría": "Verdura", "nombre": "Zanahoria"},
        ]
        result = get_repeated_foods_count(foods)
        assert result == {"Manzana": 2, "Zanahoria": 2}


class TestExercise4:
    """Test suite for exercise 4 main solve function."""

    def test_solve_returns_dict(self):
        """Test that solve returns a dictionary with expected keys."""
        result = solve()
        assert isinstance(result, dict)
        assert "organized_by_category" in result
        assert "unique_foods" in result
        assert "repeated_foods_count" in result

    def test_solve_organized_by_category_is_dict(self):
        """Test that organized_by_category is a dictionary."""
        result = solve()
        assert isinstance(result["organized_by_category"], dict)

    def test_solve_unique_foods_is_list(self):
        """Test that unique_foods is a list."""
        result = solve()
        assert isinstance(result["unique_foods"], list)

    def test_solve_repeated_foods_count_is_dict(self):
        """Test that repeated_foods_count is a dictionary."""
        result = solve()
        assert isinstance(result["repeated_foods_count"], dict)

    def test_solve_contains_categories(self):
        """Test that solve result contains known categories from JSON."""
        result = solve()
        categories = result["organized_by_category"]
        # These categories should be in the JSON file
        assert "Fruta" in categories
        assert "Verdura" in categories

    def test_solve_categories_have_foods(self):
        """Test that each category has at least one food."""
        result = solve()
        categories = result["organized_by_category"]
        for category, foods in categories.items():
            assert isinstance(foods, list)
            assert len(foods) > 0

    def test_solve_unique_foods_are_strings(self):
        """Test that all unique foods are strings."""
        result = solve()
        for food in result["unique_foods"]:
            assert isinstance(food, str)

    def test_solve_repeated_foods_counts_are_integers(self):
        """Test that all counts are integers greater than 1."""
        result = solve()
        for name, count in result["repeated_foods_count"].items():
            assert isinstance(name, str)
            assert isinstance(count, int)
            assert count > 1
