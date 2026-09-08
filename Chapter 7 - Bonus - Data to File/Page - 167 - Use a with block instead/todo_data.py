from pathlib import Path
from todo import Todo

DATA_FILE_PATH = Path(__file__).parent / "todos_data_file.txt"

def save_todos(todo_list):
    with DATA_FILE_PATH.open('w') as file:
        for todo in todo_list:
            file.write(f"{todo.description}|{todo.completed_by}\n")
    print("Data saved!")
