import pytest
from app.data_loader import validate_grade, load_grades
from app.exceptions import InvalidGradeError
from app.services import calculate_average, find_best


def test_valid_grade():
    assert validate_grade('12') == 12


def test_invalid_range():
    with pytest.raises(InvalidGradeError):
        validate_grade('-3')


def test_invalid_number():
    with pytest.raises(ValueError):
        validate_grade('abc')


def test_average():
    assert calculate_average([('Учень 01', 10), ('Учень 02', 8)]) == 9


def test_best():
    assert find_best([('Учень 01', 10), ('Учень 02', 8)]) == 10


def test_load_grades():
    warnings = []
    students = load_grades(on_warning=warnings.append)
    assert len(students) == 7
    assert len(warnings) == 3
