import json
import tkinter as tk
from pathlib import Path
from tkinter import ttk
from logic import find_records, statistics, validate_records
from storage import load_records

folder = Path(__file__).resolve().parent
data_path = folder / "data.json"
records = []
info = None
listbox = None
search_entry = None

def refresh(records_to_show):
    listbox.delete(0, tk.END)
    for record in sorted(records_to_show, key=lambda r: r["id"]):
        status = "проведена" if record["completed"] else "не проведена"
        listbox.insert(
            tk.END,
            f"{record['id']}. {record['title']} — {record['category']}, "
            f"{record['amount']} участн., {status}",
        )

def on_search():
    query = search_entry.get()
    try:
        found = find_records(records, query)
    except ValueError as error:
        info.set(str(error))
        return
    if found:
        info.set(f"Найдено записей: {len(found)}")
    else:
        info.set("Ничего не найдено.")
    refresh(found)

def on_show_all():
    info.set(f"Показаны все записи ({len(records)})")
    refresh(records)

def main():
    global records, info, listbox, search_entry

    try:
        if data_path.exists():
            records = load_records(data_path)
            validate_records(records)
        else:
            records = []
    except (json.JSONDecodeError, UnicodeError, ValueError, OSError) as error:
        print(f"Не удалось загрузить data.json: {error}")
        print("Исправьте файл отдельно и запустите gui.py заново.")
        return
    stats = statistics(records)
    root = tk.Tk()
    root.title("План настольных игр")
    info = tk.StringVar(
        value=f"Записей: {stats['total']}, проведено: {stats['completed']}, "
              f"сумма участников: {stats['amount_total']}"
    )
    ttk.Label(root, textvariable=info).pack(padx=12, pady=(10, 4))
    search_row = ttk.Frame(root)
    search_row.pack(padx=12, pady=4, fill="x")
    ttk.Label(search_row, text="Поиск:").pack(side="left")
    search_entry = ttk.Entry(search_row)
    search_entry.pack(side="left", padx=6, fill="x", expand=True)
    ttk.Button(search_row, text="Найти", command=on_search).pack(side="left", padx=(6, 0))
    ttk.Button(root, text="Показать все", command=on_show_all).pack(pady=4)
    listbox = tk.Listbox(root, width=60, height=12)
    listbox.pack(padx=12, pady=(4, 10), fill="both", expand=True)
    refresh(records)
    root.mainloop()
if __name__ == "__main__":
    main()