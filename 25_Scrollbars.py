"""
Topic: Tkinter Scrollbars
File: 25_Scrollbars.py
Purpose: Learn vertical and horizontal scrollbars and connect
         them to Listbox, Text, Canvas and Treeview widgets.
"""

# 1. SHORT THEORY

# Scrollbars allow users to navigate content that exceeds widget size.
# tk.Scrollbar() creates a scrollbar.
# orient="vertical" creates a vertical scrollbar.
# orient="horizontal" creates a horizontal scrollbar.
# yscrollcommand connects a widget to a vertical scrollbar.
# xscrollcommand connects a widget to a horizontal scrollbar.
# yview() and xview() control widget scrolling.
# Scrollbars can be connected to Listbox, Text, Canvas and Treeview.


# 2. IMPORTS

import tkinter as tk
from tkinter import ttk


# 3. MAIN WINDOW

root = tk.Tk()
root.title("Tkinter Scrollbars")
root.geometry("650x650")


# 4. SCROLLBAR WITH LISTBOX

tk.Label(
    root,
    text="Scrollable Listbox",
    font=("Arial", 12, "bold")
).pack(pady=5)

list_frame = ttk.Frame(root)
list_frame.pack(padx=10, pady=5)

listbox = tk.Listbox(
    list_frame,
    width=35,
    height=5
)

list_scrollbar = ttk.Scrollbar(
    list_frame,
    orient="vertical",
    command=listbox.yview
)

listbox.configure(
    yscrollcommand=list_scrollbar.set
)

listbox.pack(side="left", fill="both", expand=True)
list_scrollbar.pack(side="right", fill="y")

for i in range(1, 31):
    listbox.insert(tk.END, f"List Item {i}")


# 5. SCROLLBAR WITH TEXT

tk.Label(
    root,
    text="Scrollable Notes Area",
    font=("Arial", 12, "bold")
).pack(pady=5)

text_frame = ttk.Frame(root)
text_frame.pack(fill="both", expand=True, padx=15, pady=5)

notes_text = tk.Text(
    text_frame,
    wrap="none",
    width=50,
    height=8
)

text_y_scrollbar = ttk.Scrollbar(
    text_frame,
    orient="vertical",
    command=notes_text.yview
)

text_x_scrollbar = ttk.Scrollbar(
    text_frame,
    orient="horizontal",
    command=notes_text.xview
)

notes_text.configure(
    yscrollcommand=text_y_scrollbar.set,
    xscrollcommand=text_x_scrollbar.set
)

notes_text.grid(row=0, column=0, sticky="nsew")
text_y_scrollbar.grid(row=0, column=1, sticky="ns")
text_x_scrollbar.grid(row=1, column=0, sticky="ew")

text_frame.rowconfigure(0, weight=1)
text_frame.columnconfigure(0, weight=1)

notes_text.insert(
    "1.0",
    "Welcome to Tkinter Scrollbars!\n" * 30
)


# 6. SCROLLBAR WITH CANVAS

tk.Label(
    root,
    text="Scrollable Canvas",
    font=("Arial", 12, "bold")
).pack(pady=5)

canvas_frame = ttk.Frame(root)
canvas_frame.pack(fill="x", padx=15, pady=5)

canvas = tk.Canvas(
    canvas_frame,
    height=100,
    bg="lightyellow"
)

canvas_scrollbar = ttk.Scrollbar(
    canvas_frame,
    orient="vertical",
    command=canvas.yview
)

canvas.configure(
    yscrollcommand=canvas_scrollbar.set,
    scrollregion=(0, 0, 400, 500)
)

canvas.pack(side="left", fill="both", expand=True)
canvas_scrollbar.pack(side="right", fill="y")

for i in range(10):
    canvas.create_text(
        180,
        20 + i * 45,
        text=f"Canvas Item {i + 1}",
        font=("Arial", 12)
    )


# 7. SCROLLABLE TREEVIEW

tk.Label(
    root,
    text="Scrollable Treeview",
    font=("Arial", 12, "bold")
).pack(pady=5)

tree_frame = ttk.Frame(root)
tree_frame.pack(fill="both", expand=True, padx=15, pady=5)

tree = ttk.Treeview(
    tree_frame,
    columns=("ID", "Name"),
    show="headings",
    height=5
)

tree.heading("ID", text="ID")
tree.heading("Name", text="Name")

tree.column("ID", width=80)
tree.column("Name", width=180)

tree_y_scrollbar = ttk.Scrollbar(
    tree_frame,
    orient="vertical",
    command=tree.yview
)

tree_x_scrollbar = ttk.Scrollbar(
    tree_frame,
    orient="horizontal",
    command=tree.xview
)

tree.configure(
    yscrollcommand=tree_y_scrollbar.set,
    xscrollcommand=tree_x_scrollbar.set
)

tree.grid(row=0, column=0, sticky="nsew")
tree_y_scrollbar.grid(row=0, column=1, sticky="ns")
tree_x_scrollbar.grid(row=1, column=0, sticky="ew")

tree_frame.rowconfigure(0, weight=1)
tree_frame.columnconfigure(0, weight=1)

for i in range(1, 31):
    tree.insert(
        "",
        tk.END,
        values=(i, f"Student {i}")
    )


# 8. RUN APPLICATION

root.mainloop()