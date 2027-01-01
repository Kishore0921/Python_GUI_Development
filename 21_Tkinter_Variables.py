
"""
Topic: Tkinter Variables
File: 21_Tkinter_Variables.py
Purpose: Understand Tkinter control variables and connect
         Python variables with widgets for dynamic GUI updates.
"""

# ============================================================
# 1. SHORT THEORY
# ============================================================

"""
Tkinter control variables are special variables used to
connect Python data with Tkinter widgets.

They allow widgets to share data and update automatically
when the variable value changes.

Types of Tkinter Control Variables:

1. StringVar()
   - Stores string or text values.

2. IntVar()
   - Stores integer values.

3. DoubleVar()
   - Stores floating-point values.

4. BooleanVar()
   - Stores True or False values.

Important Methods:

- get(): Reads the current variable value.
- set(): Updates the variable value.
- trace_add(): Monitors changes in a variable.

Connecting Variables to Widgets:

- textvariable: Connects variables to Entry and Label.
- variable: Connects variables to Checkbutton and Radiobutton.

Variable Tracing:

- trace_add("write", callback) monitors variable changes.
- The callback executes whenever the variable is updated.
- *args accepts the additional callback arguments.

Why are Tkinter Variables used?

- To connect widgets with Python variables.
- To share data between multiple widgets.
- To automatically update widget values.
- To create dynamic and interactive GUI applications.

Basic Application Structure:

1. Import Tkinter.
2. Create the root window.
3. Create control variables.
4. Connect variables to widgets.
5. Read or update values using get() and set().
6. Monitor changes using trace_add().
7. Start the event loop using mainloop().
"""


# ============================================================
# 2. IMPORTS
# ============================================================

import tkinter as tk

# tkinter: Python's standard GUI library.
# tk: Alias used to access Tkinter classes and methods.


# ============================================================
# 3. WORKING EXAMPLE — TKINTER VARIABLES
# ============================================================

# Create the main application window.
root = tk.Tk()

# Configure the window.
root.title("Tkinter Variables")
root.geometry("500x550")
root.configure(bg="lightblue")


# A. CREATE CONTROL VARIABLES

# StringVar stores text.
name_var = tk.StringVar(value="")

# IntVar stores integer values.
age_var = tk.IntVar(value=20)

# DoubleVar stores decimal values.
salary_var = tk.DoubleVar(value=15000.5)

# BooleanVar stores True or False.
agree_var = tk.BooleanVar(value=False)


# B. STRINGVAR — NAME INPUT

tk.Label(
    root,
    text="Enter Your Name",
    bg="lightblue"
).pack(pady=5)

name_entry = tk.Entry(
    root,
    textvariable=name_var
)

name_entry.pack()


# C. INTVAR — AGE INPUT

tk.Label(
    root,
    text="Enter Your Age",
    bg="lightblue"
).pack(pady=5)

age_entry = tk.Entry(
    root,
    textvariable=age_var
)

age_entry.pack()


# D. DOUBLEVAR — SALARY INPUT

tk.Label(
    root,
    text="Enter Salary",
    bg="lightblue"
).pack(pady=5)

salary_entry = tk.Entry(
    root,
    textvariable=salary_var
)

salary_entry.pack()


# E. BOOLEANVAR — CHECKBUTTON

tk.Checkbutton(
    root,
    text="I Agree",
    variable=agree_var,
    bg="lightblue"
).pack(pady=10)


# F. SHARING VARIABLES BETWEEN WIDGETS

# Both Entry and Label use the same StringVar.
tk.Label(
    root,
    text="Your Name:",
    bg="lightblue"
).pack()

tk.Label(
    root,
    textvariable=name_var,
    bg="lightblue"
).pack()


# G. VARIABLE TRACING — LIVE INPUT DISPLAY

def update_display(*args):
    display_label.config(
        text=f"Hello, {name_var.get()}!"
    )


# Monitor changes in name_var.
name_var.trace_add("write", update_display)


# Display label.
display_label = tk.Label(
    root,
    text="Start typing your name...",
    bg="lightblue",
    font=("Arial", 12)
)

display_label.pack(pady=15)


# H. GET VALUES

def show_values():

    print("Name:", name_var.get())
    print("Age:", age_var.get())
    print("Salary:", salary_var.get())
    print("Agreement:", agree_var.get())


# I. SET VALUES

def update_values():

    name_var.set("Kishore")
    age_var.set(21)
    salary_var.set(25000.5)
    agree_var.set(True)


# J. BUTTONS

tk.Button(
    root,
    text="Show Values",
    command=show_values
).pack(pady=5)

tk.Button(
    root,
    text="Update Values",
    command=update_values
).pack(pady=5)


# Start the event loop.
root.mainloop()


# ============================================================
# 4. IMPORTANT THINGS TO BE MEMORIZED
# ============================================================

"""
Syntax                      Meaning
------------------------------------------------------------
tk.StringVar()              Create a string control variable
tk.IntVar()                 Create an integer control variable
tk.DoubleVar()              Create a decimal control variable
tk.BooleanVar()             Create a Boolean control variable
variable.get()              Read the current value
variable.set(value)         Update the variable value
variable.trace_add()        Monitor variable changes
textvariable=variable       Connect variable to a widget
variable=variable           Connect selection variable to widget

Important Rules:

1. StringVar() stores string values.
2. IntVar() stores integer values.
3. DoubleVar() stores floating-point values.
4. BooleanVar() stores True or False.
5. Use get() to read a control variable.
6. Use set() to update a control variable.
7. Use textvariable to connect Entry and Label widgets.
8. Use variable to connect Checkbutton and Radiobutton widgets.
9. Multiple widgets can share the same control variable.
10. trace_add("write", callback) monitors variable changes.
11. Use *args in trace callbacks to accept callback arguments.
12. Create control variables after initializing the root window.

Remember:

get()        -> Read value
set()        -> Update value
trace_add()  -> Monitor changes
"""


