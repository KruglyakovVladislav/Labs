#files_lab.py
def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()

    if not lines:
        raise ValueError("Файл пуст")

    header = lines[0].split()
    if len(header) != 2:
        raise ValueError(
            f"Строка 1: в заголовке должно быть два числа, получено {len(header)}"
        )
    try:
        rows, cols = int(header[0]), int(header[1])
    except ValueError:
        raise ValueError("Строка 1: в заголовке должны быть целые числа")
    if rows < 1 or cols < 1:
        raise ValueError("Строка 1: размеры должны быть положительными")

    data_lines = lines[1:]
    if len(data_lines) != rows:
        raise ValueError(
            f"Ожидалось {rows} строк данных, найдено {len(data_lines)}"
        )

    matrix = []
    for line_number, line in enumerate(data_lines, start=2):
        cells = line.split()
        if len(cells) != cols:
            raise ValueError(
                f"Строка {line_number}: ожидалось {cols} чисел, получено {len(cells)}"
            )
        row = []
        for cell in cells:
            try:
                row.append(int(cell))
            except ValueError:
                raise ValueError(
                    f"Строка {line_number}: нечисловая ячейка «{cell}»"
                )
        matrix.append(row)

    return matrix

def variant_sum(matrix):
    return sum(
        value
        for row in matrix
        for value in row
        if -2 <= value <= 3
    )
