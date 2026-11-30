from app.data_loader import load_grades
from app.report import print_report


def main():
    try:
        students = load_grades()
    except FileNotFoundError:
        print('Помилка: файл data/grades.csv не знайдено.')
        return
    except OSError as error:
        print(f'Помилка читання файлу: {error}')
        return
    except UnicodeError:
        print('Помилка: файл має бути в кодуванні UTF-8.')
        return
    print_report(students)


if __name__ == '__main__':
    main()
