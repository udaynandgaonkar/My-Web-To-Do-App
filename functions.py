import os

# Define the path for your todo file
FILEPATH = os.path.join("My_Python_files", "todos.txt")

def get_todos(filepath=FILEPATH):
    """
    Read a text file and return the list of to-do items.
    If the file does not exist, create it automatically.
    """
    # Ensure the directory exists
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    try:
        with open(filepath, 'r') as file_local:
            todos_local = file_local.readlines()
    except FileNotFoundError:
        # If file doesn't exist, create an empty one
        with open(filepath, 'w') as file_local:
            pass
        todos_local = []
    return todos_local


def write_todos(todos_arg, filepath=FILEPATH):
    """
    Write the to-do items list in the text file.
    Overwrites the file with the current todos list.
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w') as file_local:
        file_local.writelines(todos_arg)

