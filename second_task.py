def analyze_numbers(filename: str) -> dict:
    numbers = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                # Пропускаем только строку, которую float() не смог преобразовать.
                try:
                    num = float(line.strip())
                    numbers.append(num)
                except ValueError:
                    print(f"Пропущено некорректное значение: {line.strip()}")
    except FileNotFoundError:
        return {"error": "Файл не найден"}

    # Без чисел нельзя посчитать среднее, минимум и максимум.
    if not numbers:
        return {"error": "Нет корректных чисел"}

    # Среднее — сумма, делённая на количество успешно прочитанных чисел.
    return {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers)
    }


# Самостоятельная работа импортирует функцию без запуска примера.
if __name__ == "__main__":
    print(analyze_numbers("numbers.txt"))
