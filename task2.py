
import re
from decimal import Decimal


def parse_purchase(line):
    # Ищем последний разделитель
    separators = [" --- ", " - "]
    positions = [(line.rfind(sep), sep) for sep in separators]
    position, separator = max(positions, key=lambda x: x[0])

    if position == -1:
        return None

    name, price_text = line.rsplit(separator, 1)

    if not name or name.startswith(" ") or name.endswith(" "):
        return None

    pattern = r"(\d{1,3}(?: \d{3})+|\d+)(?:,(\d{2}))? (руб|коп)\."

    match = re.fullmatch(pattern, price_text)

    if match is None:
        return None

    rubles, kopecks, unit = match.groups()

    rubles = rubles.replace(" ", "")
    price = Decimal(rubles)

    if kopecks is not None:
        price += Decimal(kopecks) / 100

    if unit == "коп":
        price /= 100

    return name, price


def main():
    try:
        n = int(input())
    except ValueError:
        print("Некорректное количество строк")
        return

    if n < 0:
        print("Некорректное количество строк")
        return

    purchases = []
    invalid = 0

    for _ in range(n):
        line = input()
        purchase = parse_purchase(line)

        if purchase is None:
            invalid += 1
        else:
            purchases.append(purchase)

    expensive = sorted(
        filter(lambda p: p[1] >= Decimal("1000"), purchases),
        key=lambda p: (-p[1], p[0])
    )

    for name, price in expensive:
        print(f"{name}: {price:.2f}")

    total = sum(
        map(lambda p: p[1], purchases),
        Decimal("0")
    )

    print(f"Итого: {total:.2f}")
    print(f"Некорректных строк: {invalid}")


if __name__ == "__main__":
    main()
