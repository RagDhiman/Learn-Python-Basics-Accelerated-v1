from pathlib import Path
from todo import Todo

DATA_FILE_PATH = Path(__file__).parent / "todos_data_file.txt"

def save_todos(todo_list):
    file = DATA_FILE_PATH.open('w')
    for todo in todo_list:
        file.write(f"{todo.description}|{todo.completed_by}\n")
    file.close()
    print("Data saved!")
