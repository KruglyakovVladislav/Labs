#table.py
def row_sums(matrix):
    return [sum(row) for row in matrix]
def column_sums(matrix):
    if not matrix:
        return []
    columns = len(matrix[0])
    result = [0] * columns
    for row in matrix:
        for col_index in range(columns):
            result[col_index] += row[col_index]
    return result
def diagonal_pattern(size):
    if size < 1:
        raise ValueError("size должен быть >= 1")
    return [
        [
            0 if row == column else (1 if row < column else 2)
            for column in range(size)
        ]
        for row in range(size)
    ]
def transform(matrix):
    return [
        [x + 5 if x > 0 else x for x in row]
        for row in matrix
    ]