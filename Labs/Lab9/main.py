#main.py
from table import row_sums, column_sums, diagonal_pattern, transform
print("--- Ввод матрицы ---")
while True:
    try:
        rows_count = int(input("Количество строк: "))
        if rows_count >= 1:
            break
        print("Нужна хотя бы одна строка.")
    except ValueError:
        print("Введите целое число.")

matrix = []
for i in range(rows_count):
    while True:
        parts = input(f"Строка {i + 1} (числа через пробел): ").split()
        try:
            row = [int(p) for p in parts]
        except ValueError:
            print("Ошибочный элемент: используйте целые числа.")
            continue
        if not row:
            print("Строка не может быть пустой (нужен хотя бы один столбец).")
            continue
        if matrix and len(row) != len(matrix[0]):
            print(f"Длина строки должна быть {len(matrix[0])}, как у первой.")
            continue
        matrix.append(row)
        break
print("\nМатрица:")
for row in matrix:
    print(" ".join(str(x) for x in row))
print(f"Суммы строк: {row_sums(matrix)}")
print(f"Суммы столбцов: {column_sums(matrix)}")
print("\n--- Диагональный узор ---")
while True:
    try:
        size = int(input("Положительный размер узора: "))
        if size >= 1:
            break
        print("Размер должен быть положительным.")
    except ValueError:
        print("Введите целое число.")
pattern = diagonal_pattern(size)
print("\nУзор:")
for row in pattern:
    print(" ".join(str(x) for x in row))
print("\n--- Преобразование: положительные +5 ---")

new_matrix = transform(matrix)

print("Исходная матрица:")
for row in matrix:
    print(" ".join(str(x) for x in row))

print("Новая матрица:")
for row in new_matrix:
    print(" ".join(str(x) for x in row))
