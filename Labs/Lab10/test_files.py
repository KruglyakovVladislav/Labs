#test_files.py
from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix
with TemporaryDirectory() as directory:
    base = Path(directory)
    def write(text):
        path = base / "matrix.txt"
        path.write_text(text, encoding="utf-8")
        return path
    assert read_matrix(write("1 2\n7 -1\n")) == [[7, -1]]
    print("OK базовое чтение")

    assert read_matrix(write("1 1\n0\n")) == [[0]]
    print("OK матрица [[0]]")

    try:
        read_matrix(write(""))
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена: пустой файл"
    print("OK пустой файл")

    try:
        read_matrix(write("0 3\n"))
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена: заголовок 0 3"
    print("OK заголовок 0 3")
    try:
        read_matrix(write("1 2\n1\n"))
    except ValueError as error:
        assert "строка 2" in str(error).lower(), f"Нет номера строки: {error}"
    else:
        assert False, "Ошибка не обнаружена: мало чисел в строке 2"
    print("OK строка 2: мало чисел")
    try:
        read_matrix(write("1 2\n1 x\n"))
    except ValueError as error:
        assert "строка 2" in str(error).lower(), f"Нет номера строки: {error}"
        assert "x" in str(error), f"Не указана ячейка: {error}"
    else:
        assert False, "Ошибка не обнаружена: нечисловая ячейка"
    print("OK строка 2: нечисловая ячейка")
    try:
        read_matrix(write("1 1\n5\n5\n"))
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена: лишняя строка данных"
    print("OK лишние строки данных")
try:
    read_matrix(Path("нет_такого_файла.txt"))
except FileNotFoundError:
    pass
else:
    assert False, "Ошибка не обнаружена: отсутствующий файл"
print("OK отсутствующий файл")
