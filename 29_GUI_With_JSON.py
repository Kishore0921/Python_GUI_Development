
"""
Topic: GUI With JSON
File: 29_GUI_With_JSON.py
Purpose: Learn JSON handling and connect Tkinter forms with JSON storage.
"""

# 1. SHORT THEORY
# JSON stands for JavaScript Object Notation.
# It stores structured data using key-value pairs.
# Python dictionaries and lists can be converted into JSON.

# 2. IMPORT MODULES

import tkinter as tk
from tkinter import messagebox
import json
import os


# 3. FILE PATH

FILE_PATH = "tasks.json"


# 4. JSON FUNCTIONS

# Save Python data into JSON file
def save_json(tasks):
    try:
        with open(FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)

        return True

    except OSError as error:
        messagebox.showerror("File Error", str(error))
        return False


# Load data from JSON file
def load_json():
    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data

            messagebox.showerror(
                "JSON Error",
                "Invalid task data format."
            )
            return []

    except json.JSONDecodeError:
        messagebox.showerror(
            "JSON Error",
            "The JSON file is malformed."
        )
        return []

    except OSError as error:
        messagebox.showerror("File Error", str(error))
        return []


# 5. ADD NEW TASK

def add_task():
    task_name = task_entry.get().strip()

    if not task_name:
        messagebox.showwarning("Warning", "Enter a task.")
        return

    tasks.append({
        "id": get_next_id(),
        "task": task_name,
        "completed": False
    })

    if save_json(tasks):
        task_entry.delete(0, tk.END)
        display_tasks()


# 6. GENERATE TASK ID

def get_next_id():
    if not tasks:
        return 1

    return max(task["id"] for task in tasks) + 1


# 7. DISPLAY TASKS

def display_tasks():
    task_listbox.delete(0, tk.END)

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        task_listbox.insert(
            tk.END,
            f'{task["id"]}. {task["task"]} - {status}'
        )


# 8. GET SELECTED TASK

def get_selected_task():
    selection = task_listbox.curselection()

    if not selection:
        messagebox.showwarning(
            "Warning",
            "Select a task first."
        )
        return None

    return selection[0]


# 9. UPDATE TASK

def update_task():
    index = get_selected_task()

    if index is None:
        return

    new_name = task_entry.get().strip()

    if not new_name:
        messagebox.showwarning(
            "Warning",
            "Enter the updated task name."
        )
        return

    tasks[index]["task"] = new_name

    if save_json(tasks):
        task_entry.delete(0, tk.END)
        display_tasks()


# 10. DELETE TASK

def delete_task():
    index = get_selected_task()

    if index is None:
        return

    del tasks[index]

    if save_json(tasks):
        display_tasks()


# 11. MARK TASK AS COMPLETED

def complete_task():
    index = get_selected_task()

    if index is None:
        return

    tasks[index]["completed"] = True

    if save_json(tasks):
        display_tasks()


# 12. LOAD SELECTED TASK INTO ENTRY

def select_task(event):
    index = get_selected_task()

    if index is None:
        return

    task_entry.delete(0, tk.END)
    task_entry.insert(0, tasks[index]["task"])


# 13. CREATE MAIN WINDOW

root = tk.Tk()
root.title("JSON Task Manager")
root.geometry("550x500")
root.configure(bg="lightyellow")


# 14. LOAD EXISTING TASKS

tasks = load_json()


# 15. TITLE

title_label = tk.Label(
    root,
    text="MY TASK MANAGER",
    font=("Arial", 20, "bold"),
    bg="lightyellow"
)

title_label.pack(pady=15)


# 16. TASK ENTRY

task_entry = tk.Entry(
    root,
    font=("Arial", 13),
    width=35
)

task_entry.pack(pady=10)


# 17. BUTTON FRAME

button_frame = tk.Frame(root, bg="lightyellow")
button_frame.pack(pady=10)


tk.Button(
    button_frame,
    text="Add Task",
    command=add_task
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Update",
    command=update_task
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Delete",
    command=delete_task
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Complete",
    command=complete_task
).grid(row=0, column=3, padx=5)


# 18. TASK LISTBOX

task_listbox = tk.Listbox(
    root,
    font=("Arial", 12),
    width=50,
    height=12
)

task_listbox.pack(pady=15)

task_listbox.bind("<<ListboxSelect>>", select_task)


# 19. DISPLAY SAVED TASKS

display_tasks()


# 20. RUN APPLICATION

root.mainloop()
