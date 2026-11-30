def calculate_average(students):
    return sum(grade for name, grade in students) / len(students)


def find_best(students):
    return max(grade for name, grade in students)
