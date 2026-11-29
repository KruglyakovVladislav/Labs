from pathlib import Path
from table import row_sums, column_sums
from files_lab import read_matrix, variant_sum

folder = Path(__file__).resolve().parent
matrix_path = folder / "matrix.txt"
report_path = folder / "report.txt"

def read_positive_integer():
    while True:
        text = input("Введите целое число больше нуля: ").strip()
        try:
            value = int(text)
        except ValueError:
            print("Это не целое число.")
            continue
        if value <= 0:
            print("Число должно быть больше нуля.")
            continue
        return value

def main():
    size = read_positive_integer()
    print(f"Принято число: {size}")

    try:
        matrix = read_matrix(matrix_path)
    except FileNotFoundError:
        print(f"Файл {matrix_path.name} не найден.")
        return
    except UnicodeError:
        print("Не удалось прочитать файл: неверная кодировка (нужен UTF-8).")
        return
    except ValueError as error:
        print(f"Неверный формат входного файла: {error}")
        return
    except OSError as error:
        print(f"Ошибка доступа к файлу: {error}")
        return

    row_totals = row_sums(matrix)
    column_totals = column_sums(matrix)
    variant = variant_sum(matrix)

    try:
        with open(report_path, "w", encoding="utf-8") as file:
            file.write("Суммы строк: " + " ".join(map(str, row_totals)) + "\n")
            file.write("Суммы столбцов: " + " ".join(map(str, column_totals)) + "\n")
            file.write(f"Результат варианта: {variant}\n")
    except OSError as error:
        print(f"Не удалось записать отчёт: {error}")
        return

    print(f"Отчёт записан: {report_path.name}")
    for row in matrix:
        print(" ".join(str(value) for value in row))

if __name__ == "__main__":
    main()