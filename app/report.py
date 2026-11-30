from app.services import calculate_average, find_best


def print_report(students):
    print('\nРезультати:')
    print(f'Кількість коректних записів: {len(students)}')
    if not students:
        print('Немає коректних оцінок для розрахунку.')
        return
    print(f'Середня оцінка: {calculate_average(students):.2f}')
    print(f'Найвища оцінка: {find_best(students)}')
