"""
Topic: Tkinter Treeview
File: 24_Treeview.py
Purpose: Learn to display, insert, select, update and delete
         records using the ttk.Treeview widget.
"""

# 1. SHORT THEORY

# ttk.Treeview displays structured data in rows and columns.
# columns defines the data columns.
# headings() sets column headings.
# show="headings" hides the default tree column.
# insert() adds new records.
# selection() returns selected row IDs.
# item() reads or updates row information.
# delete() removes records.
# bind() handles selection events.


# 2. IMPORTS

import tkinter as tk
from tkinter import ttk, messagebox


# 3. MAIN WINDOW

root = tk.Tk()
root.title("Student Records")
root.geometry("700x500")
root.configure(bg="#eaf2f8")


# 4. TITLE

ttk.Label(
    root,
    text="Student Records Management",
    font=("Arial", 18, "bold")
).pack(pady=15)


# 5. INPUT VARIABLES

name_var = tk.StringVar()
age_var = tk.StringVar()
course_var = tk.StringVar()


# 6. INPUT FRAME

input_frame = ttk.Frame(root, padding=10)
input_frame.pack(fill="x", padx=15)

ttk.Label(input_frame, text="Name:").grid(row=0, column=0, padx=5)
ttk.Entry(
    input_frame,
    textvariable=name_var,
    width=18
).grid(row=0, column=1, padx=5)

ttk.Label(input_frame, text="Age:").grid(row=0, column=2, padx=5)
ttk.Entry(
    input_frame,
    textvariable=age_var,
    width=8
).grid(row=0, column=3, padx=5)

ttk.Label(input_frame, text="Course:").grid(row=0, column=4, padx=5)
ttk.Entry(
    input_frame,
    textvariable=course_var,
    width=15
).grid(row=0, column=5, padx=5)


# 7. TREEVIEW

columns = ("ID", "Name", "Age", "Course")

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=10,
    selectmode="browse"
)

tree.heading("ID", text="Student ID")
tree.heading("Name", text="Student Name")
tree.heading("Age", text="Age")
tree.heading("Course", text="Course")

tree.column("ID", width=80, anchor="center")
tree.column("Name", width=180, anchor="center")
tree.column("Age", width=80, anchor="center")
tree.column("Course", width=180, anchor="center")

tree.pack(fill="both", expand=True, padx=15, pady=10)


# 8. INSERT SAMPLE RECORDS

tree.insert("", tk.END, iid="S101", values=("S101", "Rahul", 20, "Python"))
tree.insert("", tk.END, iid="S102", values=("S102", "Priya", 21, "Java"))
tree.insert("", tk.END, iid="S103", values=("S103", "Arun", 19, "C++"))


# 9. ADD STUDENT

def add_student():
    name = name_var.get().strip()
    age = age_var.get().strip()
    course = course_var.get().strip()

    if not name or not age or not course:
        messagebox.showwarning("Missing Data", "Fill all fields.")
        return

    if not age.isdigit() or int(age) <= 0:
        messagebox.showerror("Invalid Age", "Enter a valid age.")
        return

    student_id = f"S{len(tree.get_children()) + 101}"

    tree.insert(
        "",
        tk.END,
        iid=student_id,
        values=(student_id, name, age, course)
    )

    name_var.set("")
    age_var.set("")
    course_var.set("")


# 10. READ SELECTED ROW

def read_student():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Selection", "Select a student first.")
        return

    student_id = selected[0]
    values = tree.item(student_id, "values")

    messagebox.showinfo(
        "Student Details",
        f"ID: {values[0]}\n"
        f"Name: {values[1]}\n"
        f"Age: {values[2]}\n"
        f"Course: {values[3]}"
    )


# 11. UPDATE SELECTED ROW

def update_student():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Selection", "Select a student first.")
        return

    name = name_var.get().strip()
    age = age_var.get().strip()
    course = course_var.get().strip()

    if not name or not age or not course:
        messagebox.showwarning("Missing Data", "Fill all fields.")
        return

    if not age.isdigit() or int(age) <= 0:
        messagebox.showerror("Invalid Age", "Enter a valid age.")
        return

    student_id = selected[0]

    tree.item(
        student_id,
        values=(student_id, name, age, course)
    )

    name_var.set("")
    age_var.set("")
    course_var.set("")


# 12. DELETE SELECTED ROW

def delete_student():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Selection", "Select a student first.")
        return

    if messagebox.askyesno("Delete", "Delete selected student?"):
        tree.delete(*selected)


# 13. SELECTION EVENT

def on_select(event):
    selected = tree.selection()

    if selected:
        values = tree.item(selected[0], "values")

        name_var.set(values[1])
        age_var.set(values[2])
        course_var.set(values[3])


tree.bind("<<TreeviewSelect>>", on_select)


# 14. BUTTONS

button_frame = ttk.Frame(root, padding=10)
button_frame.pack()

ttk.Button(
    button_frame,
    text="Add Student",
    command=add_student
).pack(side="left", padx=5)

ttk.Button(
    button_frame,
    text="Read Details",
    command=read_student
).pack(side="left", padx=5)

ttk.Button(
    button_frame,
    text="Update Student",
    command=update_student
).pack(side="left", padx=5)

ttk.Button(
    button_frame,
    text="Delete Student",
    command=delete_student
).pack(side="left", padx=5)


# 15. RUN APPLICATION

root.mainloop()