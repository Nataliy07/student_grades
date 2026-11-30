import csv
from app.config import DATA_PATH
from app.exceptions import InvalidGradeError


def validate_grade(value):
    grade = int(value)
    if not 1 <= grade <= 12:
        raise InvalidGradeError('оцінка має бути від 1 до 12')
    return grade


def load_grades(on_warning=print, strict=False):
    students = []
    with DATA_PATH.open(encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        if strict and not {'student', 'grade'}.issubset(reader.fieldnames or []):
            raise KeyError('student / grade')
        for row in reader:
            try:
                name = row['student']
                grade = validate_grade(row['grade'])
                students.append((name, grade))
            except (ValueError, TypeError):
                if strict:
                    raise
                on_warning(f'Попередження: рядок {reader.line_num} — некоректне число.')
            except KeyError:
                if strict:
                    raise
                on_warning(f'Попередження: рядок {reader.line_num} — відсутнє потрібне поле.')
            except InvalidGradeError as error:
                if strict:
                    raise
                on_warning(f'Попередження: рядок {reader.line_num} — {error}.')
    return students
