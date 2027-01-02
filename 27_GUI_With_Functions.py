"""
Topic: GUI with Functions
File: 27_GUI_With_Functions.py
Purpose: Learn to organize Tkinter applications using functions,
         separate GUI setup from application logic and reuse functions.
"""

# 1. SHORT THEORY
# Functions organize code into reusable blocks.
# Widget actions are connected using command=function.
# Functions can receive widget values as arguments.
# Functions can update widgets using config() and set().
# Helper functions perform repeated tasks.
# Shared state can be managed using Tkinter variables.
# Avoid unnecessary global variables.
# Separate GUI creation from application logic.

# 2. IMPORTS
import tkinter as tk
from tkinter import ttk, messagebox


# 3. APPLICATION FUNCTIONS
def validate_age(age):
    if not age:
        return "Age is required."
    if not (age.isascii() and age.isdigit()):
        return "Age must contain digits (0-9) only."
    if not 18 <= int(age) <= 60:
        return "Age must be between 18 and 60."
    return None


def validate_form(name, email, age):
    if not name:
        return "Name is required."
    if not email:
        return "Email is required."
    if "@" not in email or "." not in email.split("@")[-1]:
        return "Enter a valid email address (for example, kishore@example.com)."
    return validate_age(age)


def format_student_details(name, email, age):
    return (
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Age: {age}"
    )


# 4. MAIN APPLICATION
def main():
    # MAIN WINDOW (must be created before Tkinter variables)
    root = tk.Tk()
    root.title("GUI With Functions")
    root.geometry("450x450")

    # GUI STATE
    name_var = tk.StringVar(root)
    email_var = tk.StringVar(root)
    age_var = tk.StringVar(root)
    status_var = tk.StringVar(root, value="Waiting for submission")

    # HELPER FUNCTION - CREATE LABEL
    def create_label(parent, text, row):
        ttk.Label(
            parent,
            text=text
        ).grid(row=row, column=0, sticky="w", pady=8)

    # HELPER FUNCTION - CREATE ENTRY
    def create_entry(parent, variable, row):
        entry = ttk.Entry(
            parent,
            textvariable=variable,
            width=30
        )
        entry.grid(row=row, column=1, pady=8)
        return entry

    # UPDATE STATUS
    def update_status(message):
        status_var.set(message)

    # CLEAR FORM
    def clear_form():
        name_var.set("")
        email_var.set("")
        age_var.set("")
        result_label.config(text="Submitted details will appear here.")
        update_status("Form cleared")

    # SUBMIT FORM
    def submit_form():
        name = name_var.get().strip()
        email = email_var.get().strip()
        age = age_var.get().strip()

        error = validate_form(name, email, age)
        if error:
            messagebox.showerror("Invalid Input", error)
            update_status("Submission failed")
            return

        details = format_student_details(name, email, age)
        result_label.config(text=details)
        update_status("Form submitted successfully")

    # DISPLAY CUSTOM MESSAGE
    def show_message(message):
        messagebox.showinfo("Information", message)

    # 5. GUI SETUP
    main_frame = ttk.Frame(root, padding=20)
    main_frame.pack(fill="both", expand=True)

    ttk.Label(
        main_frame,
        text="Student Registration",
        font=("Arial", 18, "bold")
    ).pack(pady=15)

    form_frame = ttk.Frame(main_frame)
    form_frame.pack(pady=10)

    create_label(form_frame, "Name:", 0)
    create_entry(form_frame, name_var, 0)
    create_label(form_frame, "Email:", 1)
    create_entry(form_frame, email_var, 1)
    create_label(form_frame, "Age:", 2)
    create_entry(form_frame, age_var, 2)

    # BUTTONS
    button_frame = ttk.Frame(main_frame)
    button_frame.pack(pady=15)

    ttk.Button(
        button_frame,
        text="Submit",
        command=submit_form
    ).pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Clear",
        command=clear_form
    ).pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Help",
        command=lambda: show_message("Fill in all student details.")
    ).pack(side="left", padx=5)

    # RESULT LABEL
    result_label = ttk.Label(
        main_frame,
        text="Submitted details will appear here.",
        justify="left"
    )
    result_label.pack(pady=10)

    # STATUS LABEL
    ttk.Label(
        main_frame,
        textvariable=status_var
    ).pack(pady=5)

    root.mainloop()


# 6. START APPLICATION
if __name__ == "__main__":
    main()
