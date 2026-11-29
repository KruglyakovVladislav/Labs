#test_table.py
from table import row_sums, column_sums, diagonal_pattern, transform
m1 = [[1, 2, 3], [4, 5, 6]]
assert row_sums(m1) == [6, 15]
assert column_sums(m1) == [5, 7, 9]
m2 = [[7]]
assert row_sums(m2) == [7]
assert column_sums(m2) == [7]
assert diagonal_pattern(1) == [[0]]
m3 = [[1], [-1], [0]]
assert row_sums(m3) == [1, -1, 0]
assert column_sums(m3) == [0]
print("суммы строк и столбцов соответствуют условию")
assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []
print("в пустой матрице суммы и преобразование возвращают []")

assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0],
]
print("узор размера 3 точно совпадает с образцом")
control = [[-2, 0, 3], [4, -5, 6]]
assert transform(control) == [[-2, 0, 8], [9, -5, 11]]
print("transform (вариант7 положительные +5)")
original_copy = [row.copy() for row in control]
result = transform(control)
result[0][0] = 999
assert control == original_copy, "Исходная матрица была изменена!"
print("transform возвращает независимую копию")
before = [row.copy() for row in m1]
_ = row_sums(m1)
_ = column_sums(m1)
assert m1 == before, "row_sums/column_sums изменили матрицу!"
print("суммы не меняют исходную матрицу")