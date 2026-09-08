from pathlib import Path
from todo import Todo

DATA_FILE_PATH = Path(__file__).parent / "todos_data_file.txt"

def save_todos(todo_list):
    with DATA_FILE_PATH.open('w') as file:
        for todo in todo_list:
            file.write(f"{todo.description}|{todo.completed_by}\n")
    print("Data saved!")

def load_todos():
    try:
        with DATA_FILE_PATH.open('r') as file:
            my_todos = []
            for line in file:
                clean_line = line.strip()
                if clean_line == "":
                    continue
                parts = clean_line.split("|")
                if len(parts) != 2:
                    continue
                # More to come ...
    except FileNotFoundError:
        return []