students = {
    "Алексей": [5, 4, 3, 5],
    "Мария": [4, 5, 5],
    "Иван": [3, 4, 2, 5, 4],
    "Олег": [5, 5, 5, 4],
    "Анна": [4, 4, 5, 5, 5]
}


def average(dictionary):
    return dict(map(
        lambda item: (item[0], round(sum(item[1]) / len(item[1]), 2)),
        dictionary.items()
    ))


def all_grades(dictionary):
    return sum(map(len, dictionary.values()))


if __name__ == "__main__":
    print(f"Всего оценок: {all_grades(students)}")

    print(average(students))
