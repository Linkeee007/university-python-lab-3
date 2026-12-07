
import re


def validate(text):
    if re.fullmatch(r"[A-Za-z]+", text) is None:
        raise ValueError("Допускаются только латинские буквы")

    return text


def encode(text):
    return re.sub(
        r"([A-Za-z])\1*",
        lambda match: match.group(1) + str(len(match.group(0))),
        text
    )


def decode(text):
    return re.sub(
        r"([A-Za-z])(\d+)",
        lambda match: match.group(1) * int(match.group(2)),
        text
    )


def main():
    original = input()

    try:
        validate(original)
    except ValueError as error:
        print(error)
        return

    encoded = encode(original)
    decoded = decode(encoded)

    print("Исходная строка:", original)
    print("Закодированная строка:", encoded)
    print("Раскодированная строка:", decoded)
    print("Проверка:", original == decoded)


if __name__ == "__main__":
    main()
