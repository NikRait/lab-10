def filter_errors(filename: str) -> None:
    try:
        # Читаем по одной строке; with закрывает файл даже при ошибке.
        with open(filename, "r", encoding="utf-8") as file:
            # Нумерацию ведём с единицы по всему файлу, включая пропущенные строки.
            for line_num, line in enumerate(file, 1):
                # Ищем подстроку с учётом регистра, как в примере со слайда.
                if "ERROR" in line:
                    print(f"Строка {line_num}: {line.strip()}")
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")


# При импорте файла фильтр не запускается.
if __name__ == "__main__":
    filter_errors("app.log")
