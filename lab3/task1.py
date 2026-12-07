students = {
    "Алексей": [5, 4, 3, 5],
    "Мария": [4, 5, 5],
    "Иван": [3, 4, 2, 5, 4],
    "Олег": [5, 5, 5, 4],
    "Анна": [4, 4, 5, 5, 5]
}


def validate_students(dictionary):
    if not isinstance(dictionary, dict):
        raise TypeError("Данные должны быть словарём")

    if not dictionary:
        raise ValueError("Список студентов пуст")

    for name, grades in dictionary.items():

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя студента должно быть непустой строкой")

        if not isinstance(grades, list):
            raise TypeError(f"Оценки студента {name} должны быть списком")

        if not grades:
            raise ValueError(f"У студента {name} нет оценок")

        for grade in grades:
            if not isinstance(grade, int) or isinstance(grade, bool):
                raise TypeError(f"Оценки студента {name} должны быть целыми числами")

            if grade < 2 or grade > 5:
                raise ValueError(f"Оценка студента {name} должна быть от 2 до 5")


def average(dictionary):
    return dict(map(
        lambda item: (item[0], round(sum(item[1]) / len(item[1]), 2)),
        dictionary.items()
    ))


def all_grades(dictionary):
    return sum(map(len, dictionary.values()))


if __name__ == "__main__":
    try:
        validate_students(students)

        print(f"Всего оценок: {all_grades(students)}")
        print(average(students))

    except (ValueError, TypeError) as error:
        print("Ошибка:", error)
