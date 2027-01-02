"""
Topic: Tkinter TTK Widgets
File: 22_TTK_Widgets.py
Purpose: Learn themed Tkinter widgets using the ttk module.
"""

# 1. SHORT THEORY

# ttk means Themed Tkinter.
# It provides modern-looking widgets with platform-based themes.
# Classic Tkinter widgets offer more direct styling options.
# ttk widgets use styles to customize their appearance.
# Use ttk for modern application interfaces.
# Use classic Tkinter for widgets needing specific styling options.

# 2. IMPORTS

import tkinter as tk
from tkinter import ttk


# 3. MAIN WINDOW

root = tk.Tk()
root.title("TTK Widgets")
root.geometry("500x600")


# 4. TTK LABEL

title_label = ttk.Label(
    root,
    text="Learning TTK Widgets",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)


# 5. TTK FRAME

main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill="both", expand=True, padx=10, pady=10)


# 6. TTK ENTRY

ttk.Label(main_frame, text="Enter your name:").pack(pady=5)

name_var = tk.StringVar()

name_entry = ttk.Entry(
    main_frame,
    textvariable=name_var,
    width=30
)
name_entry.pack(pady=5)


# 7. TTK BUTTON

def show_name():
    result_label.config(
        text=f"Hello, {name_var.get()}!"
    )


ttk.Button(
    main_frame,
    text="Submit",
    command=show_name
).pack(pady=10)

result_label = ttk.Label(main_frame, text="Your name will appear here.")
result_label.pack(pady=5)


# 8. TTK COMBOBOX

ttk.Label(main_frame, text="Select a course:").pack(pady=5)

course_var = tk.StringVar()

course_combo = ttk.Combobox(
    main_frame,
    textvariable=course_var,
    values=["Python", "Java", "C++", "JavaScript"],
    state="readonly"
)
course_combo.pack(pady=5)

course_combo.current(0)


# 9. TTK CHECKBUTTON

check_var = tk.BooleanVar()

ttk.Checkbutton(
    main_frame,
    text="I like programming",
    variable=check_var
).pack(pady=5)


# 10. TTK RADIOBUTTON

gender_var = tk.StringVar(value="Male")

ttk.Label(main_frame, text="Select an option:").pack(pady=5)

ttk.Radiobutton(
    main_frame,
    text="Male",
    variable=gender_var,
    value="Male"
).pack()

ttk.Radiobutton(
    main_frame,
    text="Female",
    variable=gender_var,
    value="Female"
).pack()


# 11. TTK NOTEBOOK - TABS

notebook = ttk.Notebook(main_frame)
notebook.pack(fill="x", pady=15)

tab1 = ttk.Frame(notebook, padding=10)
tab2 = ttk.Frame(notebook, padding=10)

notebook.add(tab1, text="Home")
notebook.add(tab2, text="About")

ttk.Label(
    tab1,
    text="Welcome to the Home Tab"
).pack()

ttk.Label(
    tab2,
    text="This is the About Tab"
).pack()


# 12. TTK PROGRESSBAR

ttk.Label(main_frame, text="Progress:").pack(pady=5)

progress = ttk.Progressbar(
    main_frame,
    orient="horizontal",
    length=250,
    mode="determinate",
    maximum=100
)
progress.pack(pady=5)

progress["value"] = 60


# 13. RUN APPLICATION

root.mainloop()