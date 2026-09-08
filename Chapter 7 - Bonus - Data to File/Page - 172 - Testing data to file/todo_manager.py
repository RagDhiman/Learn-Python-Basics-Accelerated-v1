from todo import Todo
from todo_data import save_todos

def view_todos(todo_list):
    if not todo_list: print("No to-dos!")
    for index, todo_item in enumerate(todo_list):
        print(f"Id: {index} - To-do: {todo_item.description} - Completed-by: {todo_item.completed_by}")

def add_todo(todo_list):
    description = input("Enter the to-do description: ")
    new_todo = Todo(description)
    todo_list.append(new_todo)
    save_todos(todo_list)
    print("To-do added!")

def complete_todo(todo_list):
    try:
         view_todos(todo_list)
         to_complete_index = int(input("Enter to-do Id to complete: "))
         completed_by = input("Please enter completed by: ")
         selected_todo = todo_list[to_complete_index]
         selected_todo.complete_todo(completed_by)
         save_todos(todo_list)
         print("To-do complete!")
    except (ValueError, IndexError):
        print("Please enter a valid value!")