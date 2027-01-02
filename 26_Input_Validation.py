"""
Topic: Tkinter Input Validation
File: 26_Input_Validation.py
Purpose: Learn to validate user inputs, prevent invalid characters,
         check number ranges and validate forms before submission.
"""

# 1. SHORT THEORY

# Input validation ensures that users enter correct information.
# Empty inputs should be checked before processing.
# int() converts input into an integer.
# float() converts input into a decimal number.
# try-except handles invalid conversions.
# validate controls when Entry validation happens.
# validatecommand connects an Entry to a validation function.
# register() registers Python functions for Tkinter validation.
# messagebox displays validation errors.


# 2. IMPORTS

import tkinter as tk
from tkinter import ttk, messagebox


# 3. MAIN WINDOW

root = tk.Tk()
root.title("Input Validation")
root.geometry("500x550")
root.configure(bg="#eaf2f8")


# 4. TITLE

ttk.Label(
    root,
    text="Student Registration Form",
    font=("Arial", 18, "bold")
).pack(pady=15)


# 5. INPUT VARIABLES

name_var = tk.StringVar()
age_var = tk.StringVar()
email_var = tk.StringVar()
marks_var = tk.StringVar()


# 6. PREVENT INVALID CHARACTERS

def validate_integer_input(value):
    return value.isdigit() or value == ""


def validate_decimal_input(value):
    if value == "":
        return True

    try:
        float(value)
        return value.count(".") <= 1
    except ValueError:
        return False


integer_check = root.register(validate_integer_input)
decimal_check = root.register(validate_decimal_input)


# 7. REGISTRATION FORM

form_frame = ttk.Frame(root, padding=15)
form_frame.pack(fill="x", padx=20)


# Name

ttk.Label(form_frame, text="Name:").grid(
    row=0, column=0, sticky="w", pady=8
)

name_entry = ttk.Entry(
    form_frame,
    textvariable=name_var,
    width=30
)
name_entry.grid(row=0, column=1, pady=8)


# Age

ttk.Label(form_frame, text="Age:").grid(
    row=1, column=0, sticky="w", pady=8
)

age_entry = ttk.Entry(
    form_frame,
    textvariable=age_var,
    width=30,
    validate="key",
    validatecommand=(integer_check, "%P")
)
age_entry.grid(row=1, column=1, pady=8)


# Email

ttk.Label(form_frame, text="Email:").grid(
    row=2, column=0, sticky="w", pady=8
)

email_entry = ttk.Entry(
    form_frame,
    textvariable=email_var,
    width=30
)
email_entry.grid(row=2, column=1, pady=8)


# Marks

ttk.Label(form_frame, text="Marks:").grid(
    row=3, column=0, sticky="w", pady=8
)

marks_entry = ttk.Entry(
    form_frame,
    textvariable=marks_var,
    width=30,
    validate="key",
    validatecommand=(decimal_check, "%P")
)
marks_entry.grid(row=3, column=1, pady=8)


# 8. FORM VALIDATION

def submit_form():

    name = name_var.get().strip()
    age = age_var.get().strip()
    email = email_var.get().strip()
    marks = marks_var.get().strip()

    # Check Empty Inputs

    if not name or not age or not email or not marks:
        messagebox.showwarning(
            "Missing Input",
            "Please fill in all fields."
        )
        return

    # Validate Integer

    try:
        age_value = int(age)
    except ValueError:
        messagebox.showerror(
            "Invalid Age",
            "Age must be a whole number."
        )
        return

    # Validate Floating-Point Number

    try:
        marks_value = float(marks)
    except ValueError:
        messagebox.showerror(
            "Invalid Marks",
            "Marks must be a valid number."
        )
        return

    # Validate Ranges

    if not 18 <= age_value <= 60:
        messagebox.showerror(
            "Invalid Age",
            "Age must be between 18 and 60."
        )
        return

    if not 0 <= marks_value <= 100:
        messagebox.showerror(
            "Invalid Marks",
            "Marks must be between 0 and 100."
        )
        return

    # Validate Email

    if "@" not in email or "." not in email.split("@")[-1]:
        messagebox.showerror(
            "Invalid Email",
            "Enter a valid email address."
        )
        return

    # Display Successful Registration

    messagebox.showinfo(
        "Registration Successful",
        f"Name: {name}\n"
        f"Age: {age_value}\n"
        f"Email: {email}\n"
        f"Marks: {marks_value}"
    )


# 9. SUBMIT BUTTON

ttk.Button(
    root,
    text="Register",
    command=submit_form
).pack(pady=20)


# 10. RUN APPLICATION

root.mainloop()