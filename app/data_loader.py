import csv
from app.config import DATA_PATH
from app.exceptions import InvalidGradeError


def load_grades():
    students = []
    with DATA_PATH.open(encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                name = row['student']
                grade = int(row['grade'])
                if not 1 <= grade <= 12:
                    raise InvalidGradeError('оцінка має бути від 1 до 12')
                students.append((name, grade))
            except (ValueError, TypeError):
                print(f'Попередження: рядок {reader.line_num} — некоректне число.')
            except KeyError:
                print(f'Попередження: рядок {reader.line_num} — відсутнє потрібне поле.')
            except InvalidGradeError as error:
                print(f'Попередження: рядок {reader.line_num} — {error}.')
    return students
