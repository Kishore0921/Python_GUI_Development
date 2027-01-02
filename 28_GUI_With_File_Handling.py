
"""
Topic: GUI With File Handling
File: 28_GUI_With_File_Handling.py
Purpose: Learn file handling operations using Tkinter.
"""

# 1. SHORT THEORY
# File handling allows a GUI application to read, write and save data.
# Tkinter provides filedialog to open and save files.

# 2. IMPORT MODULES

import tkinter as tk
from tkinter import filedialog, messagebox


# 3. CREATE MAIN WINDOW

root = tk.Tk()
root.title("Persistent Notes Application")
root.geometry("700x550")
root.configure(bg="lightyellow")

current_file = None


# 4. CREATE FUNCTIONS

# Write content to a file
def write_file(file_path, content):
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        return True

    except OSError as error:
        messagebox.showerror("File Error", str(error))
        return False


# Read content from a file
def read_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    except FileNotFoundError:
        messagebox.showerror("Error", "File not found.")

    except OSError as error:
        messagebox.showerror("File Error", str(error))

    return None


# Append content to a file
def append_file(file_path, content):
    try:
        with open(file_path, "a", encoding="utf-8") as file:
            file.write(content)

        return True

    except OSError as error:
        messagebox.showerror("File Error", str(error))
        return False


# 5. CREATE NEW NOTE

def new_note():
    global current_file

    notes_text.delete("1.0", tk.END)
    current_file = None
    status_label.config(text="New note")


# 6. OPEN EXISTING FILE

def open_file():
    global current_file

    file_path = filedialog.askopenfilename(
        title="Open Note",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        content = read_file(file_path)

        if content is not None:
            notes_text.delete("1.0", tk.END)
            notes_text.insert("1.0", content)

            current_file = file_path
            status_label.config(text=f"Opened: {file_path}")


# 7. SAVE FILE

def save_file():
    global current_file

    if current_file is None:
        save_as_file()
        return

    content = notes_text.get("1.0", tk.END)

    if write_file(current_file, content):
        status_label.config(text=f"Saved: {current_file}")
        messagebox.showinfo("Success", "Note saved successfully!")


# 8. SAVE AS FILE

def save_as_file():
    global current_file

    file_path = filedialog.asksaveasfilename(
        title="Save Note",
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        content = notes_text.get("1.0", tk.END)

        if write_file(file_path, content):
            current_file = file_path
            status_label.config(text=f"Saved: {file_path}")
            messagebox.showinfo("Success", "Note saved successfully!")


# 9. APPEND CONTENT TO FILE

def append_note():
    if current_file is None:
        messagebox.showwarning(
            "Warning",
            "Save or open a file before appending."
        )
        return

    content = notes_text.get("1.0", tk.END).strip()

    if content:
        if append_file(current_file, "\n" + content):
            status_label.config(text="Content appended successfully")
            messagebox.showinfo("Success", "Content appended!")


# 10. CLEAR TEXT AREA

def clear_note():
    notes_text.delete("1.0", tk.END)
    status_label.config(text="Text area cleared")


# 11. CREATE MENU

menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)

file_menu.add_command(label="New", command=new_note)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_command(label="Save As", command=save_as_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.destroy)

menu_bar.add_cascade(label="File", menu=file_menu)

root.config(menu=menu_bar)


# 12. CREATE TITLE

title_label = tk.Label(
    root,
    text="MY NOTES",
    font=("Arial", 20, "bold"),
    bg="lightyellow"
)

title_label.pack(pady=10)


# 13. CREATE TEXT AREA

notes_text = tk.Text(
    root,
    font=("Arial", 12),
    wrap="word",
    undo=True
)

notes_text.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)


# 14. CREATE BUTTONS

button_frame = tk.Frame(root, bg="lightyellow")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="New",
    command=new_note
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Open",
    command=open_file
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Save",
    command=save_file
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Save As",
    command=save_as_file
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Append",
    command=append_note
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Clear",
    command=clear_note
).pack(side="left", padx=5)


# 15. STATUS LABEL

status_label = tk.Label(
    root,
    text="Ready",
    anchor="w",
    bg="lightyellow",
    font=("Arial", 9)
)

status_label.pack(fill="x", padx=15, pady=5)


# 16. RUN APPLICATION

root.mainloop()
