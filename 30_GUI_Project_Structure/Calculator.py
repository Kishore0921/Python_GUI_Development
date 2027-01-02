"""
Project: Python GUI Calculator
File: Python_GUI_Calculator.py
Purpose: Demonstrate Tkinter GUI concepts.
"""
# 1. IMPORT MODULES

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os


# 2. MAIN WINDOW

root = tk.Tk()
root.title("Python GUI Calculator")
root.geometry("750x850")
root.minsize(500, 600)
root.configure(bg="lightgreen")


# 3. APPLICATION VARIABLES

first_number_var = tk.StringVar()
second_number_var = tk.StringVar()

operation_var = tk.StringVar(value="Addition (+)")
quantity_var = tk.StringVar(value="1")

round_var = tk.BooleanVar(value=False)
details_var = tk.BooleanVar(value=False)

precision_var = tk.IntVar(value=2)

result_var = tk.StringVar(value="Result: 0")
last_answer_var = tk.DoubleVar(value=0.0)

user_name_var = tk.StringVar()

input_preview_var = tk.StringVar(
    value="Enter numbers to see the live preview."
)

settings_window = None
current_note_path = None

DATA_FILE = "calculator_data.json"

history_data = []
app_settings = {
    "name": "",
    "precision": 2,
    "round_result": False
}


# 4. JSON FILE HANDLING

def save_app_data():
    data = {
        "history": history_data,
        "settings": app_settings
    }

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        return True

    except OSError as error:
        messagebox.showerror("Save Error", str(error))
        return False


def load_app_data():
    global history_data, app_settings

    if not os.path.exists(DATA_FILE):
        return

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid application data format.")

        loaded_history = data.get("history", [])
        loaded_settings = data.get("settings", {})

        if not isinstance(loaded_history, list):
            loaded_history = []

        if not isinstance(loaded_settings, dict):
            loaded_settings = {}

        history_data = [
            item for item in loaded_history
            if isinstance(item, dict)
            and all(key in item for key in ("first", "second", "operation", "quantity", "answer", "calculation"))
        ]

        app_settings.update(loaded_settings)

        try:
            precision = int(app_settings.get("precision", 2))
        except (TypeError, ValueError):
            precision = 2

        app_settings["precision"] = max(0, min(5, precision))
        app_settings["round_result"] = bool(
            app_settings.get("round_result", False)
        )
        app_settings["name"] = str(app_settings.get("name", ""))

    except (json.JSONDecodeError, ValueError):
        messagebox.showwarning(
            "JSON Error",
            "The saved calculator data is invalid. Starting with fresh data."
        )

        history_data = []
        app_settings = {
            "name": "",
            "precision": 2,
            "round_result": False
        }

    except OSError as error:
        messagebox.showerror("Load Error", str(error))


# 5. INPUT VALIDATION

def validate_number(value):
    if value == "":
        return True

    if value in ("-", ".", "-."):
        return True

    try:
        float(value)
        return True

    except ValueError:
        return False


def validate_quantity(value):
    if value == "":
        return True

    return value.isdigit() and 1 <= int(value) <= 20


number_validation = root.register(validate_number)
quantity_validation = root.register(validate_quantity)


# 6. APPLICATION FUNCTIONS

def update_greeting():
    name = user_name_var.get().strip()

    if name:
        greeting_label.config(text=f"Welcome, {name}!")
    else:
        greeting_label.config(
            text="Welcome! Open Settings to enter your name."
        )


def update_input_preview(*args):
    input_preview_var.set(
        f"Current Inputs: {first_number_var.get()} and "
        f"{second_number_var.get()}"
    )


def update_precision(value):
    precision = int(float(value))
    precision_label.config(text=f"Decimal Places: {precision}")


def show_callback_message(title, message):
    messagebox.showinfo(title, message)


# 7. CALCULATOR FUNCTIONS

def calculate():
    try:
        num1 = float(first_number_var.get())
        num2 = float(second_number_var.get())
        quantity = int(quantity_var.get())

        selected = operation_var.get()

        if not 1 <= quantity <= 20:
            raise ValueError

        if selected == "Addition (+)":
            symbol = "+"
            answer = num1 + num2

        elif selected == "Subtraction (-)":
            symbol = "-"
            answer = num1 - num2

        elif selected == "Multiplication (×)":
            symbol = "×"
            answer = num1 * num2

        elif selected == "Division (÷)":
            symbol = "÷"

            if num2 == 0:
                messagebox.showerror(
                    "Division Error",
                    "Cannot divide by zero!"
                )
                return

            answer = num1 / num2

        else:
            messagebox.showwarning(
                "Warning",
                "Select a valid operation."
            )
            return

        answer *= quantity

        if round_var.get():
            answer = round(answer, precision_var.get())

        last_answer_var.set(answer)

        calculation = (
            f"({num1:g} {symbol} {num2:g}) × "
            f"{quantity} = {answer:g}"
        )

        if details_var.get():
            result_var.set(calculation)
        else:
            result_var.set(f"Result: {answer:g}")

        result_label.config(foreground="#196f3d")

        record = {
            "first": num1,
            "second": num2,
            "operation": selected,
            "quantity": quantity,
            "answer": answer,
            "calculation": calculation
        }

        history_data.append(record)

        display_history()
        save_app_data()

        status_label.config(text="Calculation completed successfully.")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter valid numbers and a quantity between 1 and 20."
        )


def clear_fields():
    first_number_var.set("")
    second_number_var.set("")
    operation_var.set("Addition (+)")
    quantity_var.set("1")

    round_var.set(False)
    details_var.set(False)

    result_var.set("Result: 0")
    last_answer_var.set(0.0)

    result_label.config(foreground="#196f3d")
    status_label.config(text="Calculator fields cleared.")


def new_calculation():
    clear_fields()


# 8. TREEVIEW HISTORY FUNCTIONS

def display_history():
    history_tree.delete(*history_tree.get_children())

    for index, record in enumerate(history_data):
        history_tree.insert(
            "",
            tk.END,
            iid=str(index),
            values=(
                record["first"],
                record["operation"],
                record["second"],
                record["quantity"],
                record["answer"]
            )
        )


def show_history(event=None):
    selected = history_tree.selection()

    if not selected:
        return

    index = int(selected[0])

    if 0 <= index < len(history_data):
        record = history_data[index]

        result_var.set(record["calculation"])
        result_label.config(foreground="#196f3d")


def remove_history():
    selected = history_tree.selection()

    if not selected:
        messagebox.showwarning(
            "Selection",
            "Select a history record first."
        )
        return

    if messagebox.askyesno(
        "Remove History",
        "Remove selected calculations?"
    ):
        indexes = sorted(
            [int(item) for item in selected],
            reverse=True
        )

        for index in indexes:
            del history_data[index]

        display_history()
        save_app_data()

        status_label.config(text="Selected history removed.")


def clear_history():
    if not history_data:
        messagebox.showinfo("History", "No history to clear.")
        return

    if messagebox.askyesno(
        "Clear History",
        "Delete all calculation history?"
    ):
        history_data.clear()

        display_history()
        save_app_data()

        status_label.config(text="Calculation history cleared.")


# 9. SETTINGS WINDOW

def open_settings(event=None):
    global settings_window

    if settings_window is not None and settings_window.winfo_exists():
        settings_window.lift()
        settings_window.focus_force()
        return

    settings_window = tk.Toplevel(root)
    settings_window.title("Calculator Settings")
    settings_window.geometry("350x330")
    settings_window.resizable(False, False)
    settings_window.configure(bg="lightgreen")

    settings_window.transient(root)
    settings_window.grab_set()

    name_var = tk.StringVar(value=user_name_var.get())
    decimals_var = tk.IntVar(value=precision_var.get())
    round_setting_var = tk.BooleanVar(value=round_var.get())

    ttk.Label(
        settings_window,
        text="Calculator Settings",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    ttk.Label(
        settings_window,
        text="Enter your name:"
    ).pack()

    name_input = ttk.Entry(
        settings_window,
        textvariable=name_var,
        justify="center"
    )
    name_input.pack(pady=5)
    name_input.focus_set()

    ttk.Label(
        settings_window,
        text="Default decimal places:"
    ).pack(pady=(10, 0))

    ttk.Spinbox(
        settings_window,
        from_=0,
        to=5,
        textvariable=decimals_var,
        width=8,
        justify="center"
    ).pack(pady=5)

    ttk.Checkbutton(
        settings_window,
        text="Round results by default",
        variable=round_setting_var
    ).pack(pady=5)

    def close_settings():
        global settings_window

        if settings_window is not None and settings_window.winfo_exists():
            settings_window.grab_release()
            settings_window.destroy()

        settings_window = None
        root.focus_force()

    def save_settings():
        try:
            decimals = int(decimals_var.get())

        except (ValueError, tk.TclError):
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid decimal value.",
                parent=settings_window
            )
            return

        if not 0 <= decimals <= 5:
            messagebox.showerror(
                "Invalid Input",
                "Decimal places must be between 0 and 5.",
                parent=settings_window
            )
            return

        user_name_var.set(name_var.get().strip())
        precision_var.set(decimals)
        precision_scale.set(decimals)

        round_var.set(round_setting_var.get())

        app_settings["name"] = user_name_var.get()
        app_settings["precision"] = decimals
        app_settings["round_result"] = round_var.get()

        update_greeting()
        update_precision(decimals)

        save_app_data()

        status_label.config(text="Settings saved successfully.")

        close_settings()

    buttons_frame = ttk.Frame(settings_window)
    buttons_frame.pack(pady=15)

    ttk.Button(
        buttons_frame,
        text="Save",
        command=save_settings
    ).pack(side="left", padx=5)

    ttk.Button(
        buttons_frame,
        text="Close",
        command=close_settings
    ).pack(side="left", padx=5)

    settings_window.protocol("WM_DELETE_WINDOW", close_settings)

    settings_window.bind(
        "<Return>",
        lambda event: save_settings()
    )

    settings_window.bind(
        "<Escape>",
        lambda event: close_settings()
    )


# 10. FILE HANDLING - NOTES

def open_notes():
    global current_note_path

    file_path = filedialog.askopenfilename(
        title="Open Notes",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        notes_text.config(state=tk.NORMAL)
        notes_text.delete("1.0", tk.END)
        notes_text.insert("1.0", content)

        current_note_path = file_path

        status_label.config(text=f"Opened: {file_path}")

    except FileNotFoundError:
        messagebox.showerror(
            "File Error",
            "The selected file was not found."
        )

    except OSError as error:
        messagebox.showerror("Open Error", str(error))


def save_notes():
    global current_note_path

    content = notes_text.get("1.0", "end-1c")

    if not content.strip():
        messagebox.showwarning(
            "Empty Notes",
            "Enter notes before saving."
        )
        return

    if current_note_path is None:
        save_notes_as()
        return

    try:
        with open(current_note_path, "w", encoding="utf-8") as file:
            file.write(content)

        status_label.config(text="Notes saved successfully.")

        messagebox.showinfo(
            "Saved",
            "Notes saved successfully."
        )

    except OSError as error:
        messagebox.showerror("Save Error", str(error))


def save_notes_as():
    global current_note_path

    content = notes_text.get("1.0", "end-1c")

    file_path = filedialog.asksaveasfilename(
        title="Save Notes",
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        current_note_path = file_path

        status_label.config(text=f"Saved: {file_path}")

        messagebox.showinfo(
            "Saved",
            "Notes saved successfully."
        )

    except OSError as error:
        messagebox.showerror("Save Error", str(error))


def append_notes():
    if current_note_path is None:
        messagebox.showwarning(
            "File Required",
            "Open or save a notes file first."
        )
        return

    content = notes_text.get("1.0", "end-1c")

    if not content.strip():
        messagebox.showwarning(
            "Empty Notes",
            "Enter content before appending."
        )
        return

    try:
        with open(current_note_path, "a", encoding="utf-8") as file:
            file.write("\n" + content)

        status_label.config(text="Notes appended successfully.")

    except OSError as error:
        messagebox.showerror("Append Error", str(error))


def clear_notes():
    if messagebox.askyesno(
        "Clear Notes",
        "Delete all text from the notes editor?"
    ):
        notes_text.config(state=tk.NORMAL)
        notes_text.delete("1.0", tk.END)

        current_note_path_clear()


def current_note_path_clear():
    global current_note_path
    current_note_path = None


# 11. TEXT EDITING FUNCTIONS

def select_all():
    notes_text.tag_add("sel", "1.0", "end-1c")
    notes_text.mark_set("insert", "1.0")
    notes_text.focus_set()


def cut_text():
    notes_text.event_generate("<<Cut>>")


def copy_text():
    notes_text.event_generate("<<Copy>>")


def paste_text():
    notes_text.event_generate("<<Paste>>")


def lock_notes():
    notes_text.config(state=tk.DISABLED)


def unlock_notes():
    notes_text.config(state=tk.NORMAL)


def select_folder():
    folder_path = filedialog.askdirectory(
        title="Select a Folder"
    )

    if folder_path:
        messagebox.showinfo(
            "Selected Folder",
            folder_path
        )


# 12. EVENT FUNCTIONS

def mouse_click(event):
    event_status_label.config(
        text=f"Left Click | X: {event.x}, Y: {event.y}"
    )


def right_click(event):
    event_status_label.config(
        text=f"Right Click | X: {event.x}, Y: {event.y}"
    )


def mouse_move(event):
    event_status_label.config(
        text=f"Mouse Position | X: {event.x}, Y: {event.y}"
    )


def key_press(event):
    event_status_label.config(
        text=f"Key Pressed: {event.keysym}"
    )


def key_release(event):
    event_status_label.config(
        text=f"Key Released: {event.keysym}"
    )


def focus_in(event):
    event_status_label.config(
        text=f"Focus In: {event.widget.winfo_class()}"
    )


def focus_out(event):
    event_status_label.config(
        text=f"Focus Out: {event.widget.winfo_class()}"
    )


def title_double_click(event):
    new_calculation()
    event_status_label.config(text="Calculator reset.")


# 13. CLOSE APPLICATION

def close_calculator():
    if messagebox.askyesno(
        "Exit",
        "Do you want to close the calculator?"
    ):
        save_app_data()
        root.destroy()


# 14. TTK STYLING

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "TButton",
    font=("Arial", 10),
    padding=6
)

style.configure(
    "TLabel",
    font=("Arial", 10)
)

style.configure(
    "Treeview",
    rowheight=25,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold")
)

style.map(
    "TButton",
    background=[
        ("active", "#b7e4c7")
    ]
)


# 15. MENU BAR

menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

file_menu = tk.Menu(menu_bar, tearoff=0)

file_menu.add_command(
    label="New Calculation",
    command=new_calculation,
    accelerator="Ctrl+N"
)

file_menu.add_command(
    label="Open Notes",
    command=open_notes,
    accelerator="Ctrl+O"
)

file_menu.add_command(
    label="Save Notes",
    command=save_notes,
    accelerator="Ctrl+S"
)

file_menu.add_command(
    label="Save Notes As",
    command=save_notes_as
)

file_menu.add_command(
    label="Select Folder",
    command=select_folder
)

file_menu.add_separator()

file_menu.add_command(
    label="Exit",
    command=close_calculator
)

menu_bar.add_cascade(
    label="File",
    menu=file_menu
)

edit_menu = tk.Menu(menu_bar, tearoff=0)

edit_menu.add_command(
    label="Cut",
    command=cut_text,
    accelerator="Ctrl+X"
)

edit_menu.add_command(
    label="Copy",
    command=copy_text,
    accelerator="Ctrl+C"
)

edit_menu.add_command(
    label="Paste",
    command=paste_text,
    accelerator="Ctrl+V"
)

edit_menu.add_separator()

edit_menu.add_command(
    label="Select All",
    command=select_all,
    accelerator="Ctrl+A"
)

menu_bar.add_cascade(
    label="Edit",
    menu=edit_menu
)

view_menu = tk.Menu(menu_bar, tearoff=0)

view_menu.add_command(
    label="Clear History",
    command=clear_history
)

menu_bar.add_cascade(
    label="View",
    menu=view_menu
)

window_menu = tk.Menu(menu_bar, tearoff=0)

window_menu.add_command(
    label="Settings",
    command=open_settings,
    accelerator="Ctrl+T"
)

menu_bar.add_cascade(
    label="Window",
    menu=window_menu
)

help_menu = tk.Menu(menu_bar, tearoff=0)

help_menu.add_command(
    label="About",
    command=lambda: messagebox.showinfo(
        "About",
        "Python GUI Calculator\nBuilt using Python and Tkinter."
    )
)

menu_bar.add_cascade(
    label="Help",
    menu=help_menu
)


# 16. KEYBOARD SHORTCUTS

root.bind("<Control-n>", lambda event: new_calculation())
root.bind("<Control-o>", lambda event: open_notes())
root.bind("<Control-s>", lambda event: save_notes())
root.bind("<Control-x>", lambda event: cut_text())
root.bind("<Control-c>", lambda event: copy_text())
root.bind("<Control-v>", lambda event: paste_text())
root.bind("<Control-a>", lambda event: select_all())
root.bind("<Control-t>", open_settings)


# 17. NOTEBOOK TABS

notebook = ttk.Notebook(root)

calculator_tab = ttk.Frame(notebook)
notes_tab = ttk.Frame(notebook)

notebook.add(
    calculator_tab,
    text="Calculator"
)

notebook.add(
    notes_tab,
    text="Notes"
)

notebook.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=8
)


# 18. SCROLLABLE CALCULATOR AREA

calculator_canvas = tk.Canvas(
    calculator_tab,
    bg="lightgreen",
    highlightthickness=0
)

calculator_scrollbar = ttk.Scrollbar(
    calculator_tab,
    orient="vertical",
    command=calculator_canvas.yview
)

calculator_canvas.configure(
    yscrollcommand=calculator_scrollbar.set
)

calculator_scrollbar.pack(
    side="right",
    fill="y"
)

calculator_canvas.pack(
    side="left",
    fill="both",
    expand=True
)

main_frame = tk.Frame(
    calculator_canvas,
    bg="lightgreen"
)

frame_window = calculator_canvas.create_window(
    (0, 0),
    window=main_frame,
    anchor="nw"
)


def update_scroll_region(event):
    calculator_canvas.configure(
        scrollregion=calculator_canvas.bbox("all")
    )


def resize_calculator_frame(event):
    calculator_canvas.itemconfig(
        frame_window,
        width=event.width
    )


main_frame.bind(
    "<Configure>",
    update_scroll_region
)

calculator_canvas.bind(
    "<Configure>",
    resize_calculator_frame
)


def calculator_mousewheel(event):
    calculator_canvas.yview_scroll(
        int(-event.delta / 120),
        "units"
    )


calculator_canvas.bind_all(
    "<MouseWheel>",
    calculator_mousewheel
)


# 19. HEADER

header_frame = tk.Frame(
    main_frame,
    bg="lightgreen"
)

header_frame.pack(
    fill="x",
    padx=10,
    pady=5
)

title_label = tk.Label(
    header_frame,
    text="Python GUI Calculator",
    font=("Arial", 20, "bold"),
    fg="#154360",
    bg="lightgreen"
)

title_label.pack(pady=10)

title_label.bind(
    "<Double-Button-1>",
    title_double_click
)

greeting_label = tk.Label(
    header_frame,
    text="Welcome! Open Settings to enter your name.",
    font=("Arial", 11, "italic"),
    fg="#154360",
    bg="lightgreen"
)

greeting_label.pack()


# 20. INPUT FIELDS

input_frame = ttk.LabelFrame(
    main_frame,
    text="Number Inputs",
    padding=10
)

input_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

ttk.Label(
    input_frame,
    text="First Number:"
).grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)

first_entry = ttk.Entry(
    input_frame,
    width=25,
    justify="center",
    textvariable=first_number_var,
    validate="key",
    validatecommand=(number_validation, "%P")
)

first_entry.grid(
    row=0,
    column=1,
    padx=5,
    pady=5
)

ttk.Label(
    input_frame,
    text="Second Number:"
).grid(
    row=1,
    column=0,
    padx=5,
    pady=5
)

second_entry = ttk.Entry(
    input_frame,
    width=25,
    justify="center",
    textvariable=second_number_var,
    validate="key",
    validatecommand=(number_validation, "%P")
)

second_entry.grid(
    row=1,
    column=1,
    padx=5,
    pady=5
)

ttk.Label(
    input_frame,
    textvariable=input_preview_var
).grid(
    row=2,
    column=0,
    columnspan=2,
    pady=5
)

first_number_var.trace_add(
    "write",
    update_input_preview
)

second_number_var.trace_add(
    "write",
    update_input_preview
)


# 21. OPERATION DROPDOWN

operations = [
    "Addition (+)",
    "Subtraction (-)",
    "Multiplication (×)",
    "Division (÷)"
]

operation_frame = ttk.LabelFrame(
    main_frame,
    text="Operation",
    padding=10
)

operation_frame.pack(
    fill="x",
    padx=20,
    pady=5
)

operation_combo = ttk.Combobox(
    operation_frame,
    values=operations,
    state="readonly",
    width=25,
    textvariable=operation_var
)

operation_combo.pack(pady=5)


# 22. QUANTITY SPINBOX

ttk.Label(
    main_frame,
    text="Select Quantity (1–20):"
).pack(pady=5)

quantity_spinbox = ttk.Spinbox(
    main_frame,
    from_=1,
    to=20,
    textvariable=quantity_var,
    width=10,
    justify="center",
    validate="key",
    validatecommand=(quantity_validation, "%P")
)

quantity_spinbox.pack(pady=5)


# 23. CHECKBUTTONS

options_frame = ttk.Frame(main_frame)

options_frame.pack(pady=8)

ttk.Checkbutton(
    options_frame,
    text="Round Result",
    variable=round_var
).pack(side="left", padx=10)

ttk.Checkbutton(
    options_frame,
    text="Show Calculation",
    variable=details_var
).pack(side="left", padx=10)


# 24. PRECISION SCALE

precision_frame = ttk.LabelFrame(
    main_frame,
    text="Result Precision",
    padding=10
)

precision_frame.pack(
    fill="x",
    padx=20,
    pady=5
)

precision_label = ttk.Label(
    precision_frame,
    text="Decimal Places: 2"
)

precision_label.pack(pady=5)

precision_scale = tk.Scale(
    precision_frame,
    from_=0,
    to=5,
    orient=tk.HORIZONTAL,
    resolution=1,
    variable=precision_var,
    command=update_precision,
    length=250,
    bg="lightgreen",
    highlightthickness=0
)

precision_scale.pack(pady=5)


# 25. RESULT DISPLAY

result_frame = ttk.LabelFrame(
    main_frame,
    text="Calculation Result",
    padding=10
)

result_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

result_label = tk.Label(
    result_frame,
    textvariable=result_var,
    font=("Arial", 14, "bold"),
    fg="#196f3d",
    bg="white",
    width=40,
    height=2,
    relief="ridge"
)

result_label.pack(pady=5)

ttk.Label(
    result_frame,
    text="Last Answer:"
).pack()

ttk.Label(
    result_frame,
    textvariable=last_answer_var,
    font=("Arial", 11, "bold")
).pack(pady=3)


# 26. CALCULATOR BUTTONS

button_frame = ttk.Frame(main_frame)

button_frame.pack(pady=10)

ttk.Button(
    button_frame,
    text="Calculate",
    command=calculate
).pack(side="left", padx=5)

ttk.Button(
    button_frame,
    text="Clear",
    command=clear_fields
).pack(side="left", padx=5)

ttk.Button(
    button_frame,
    text="Callback Demo",
    command=lambda: show_callback_message(
        "Callback",
        "This button called a function with arguments."
    )
).pack(side="left", padx=5)

ttk.Button(
    button_frame,
    text="Settings",
    command=open_settings
).pack(side="left", padx=5)


# 27. TREEVIEW CALCULATION HISTORY

history_frame = ttk.LabelFrame(
    main_frame,
    text="Calculation History",
    padding=10
)

history_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

history_columns = (
    "First",
    "Operation",
    "Second",
    "Quantity",
    "Answer"
)

history_tree = ttk.Treeview(
    history_frame,
    columns=history_columns,
    show="headings",
    height=7,
    selectmode="extended"
)

for column in history_columns:
    history_tree.heading(
        column,
        text=column
    )

    history_tree.column(
        column,
        width=110,
        anchor="center"
    )

history_vertical_scrollbar = ttk.Scrollbar(
    history_frame,
    orient="vertical",
    command=history_tree.yview
)

history_horizontal_scrollbar = ttk.Scrollbar(
    history_frame,
    orient="horizontal",
    command=history_tree.xview
)

history_tree.configure(
    yscrollcommand=history_vertical_scrollbar.set,
    xscrollcommand=history_horizontal_scrollbar.set
)

history_tree.grid(
    row=0,
    column=0,
    sticky="nsew"
)

history_vertical_scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)

history_horizontal_scrollbar.grid(
    row=1,
    column=0,
    sticky="ew"
)

history_frame.grid_rowconfigure(
    0,
    weight=1
)

history_frame.grid_columnconfigure(
    0,
    weight=1
)

history_tree.bind(
    "<<TreeviewSelect>>",
    show_history
)

history_buttons = ttk.Frame(main_frame)

history_buttons.pack(pady=5)

ttk.Button(
    history_buttons,
    text="Remove Selected",
    command=remove_history
).pack(side="left", padx=5)

ttk.Button(
    history_buttons,
    text="Clear History",
    command=clear_history
).pack(side="left", padx=5)


# 28. NOTES TAB

notes_frame = ttk.Frame(
    notes_tab,
    padding=10
)

notes_frame.pack(
    fill="both",
    expand=True
)

ttk.Label(
    notes_frame,
    text="Calculator Notes Editor",
    font=("Arial", 16, "bold")
).pack(pady=10)

notes_area_frame = ttk.Frame(notes_frame)

notes_area_frame.pack(
    fill="both",
    expand=True
)

notes_text = tk.Text(
    notes_area_frame,
    wrap=tk.WORD,
    font=("Arial", 11),
    undo=True
)

notes_vertical_scrollbar = ttk.Scrollbar(
    notes_area_frame,
    orient="vertical",
    command=notes_text.yview
)

notes_horizontal_scrollbar = ttk.Scrollbar(
    notes_area_frame,
    orient="horizontal",
    command=notes_text.xview
)

notes_text.configure(
    yscrollcommand=notes_vertical_scrollbar.set,
    xscrollcommand=notes_horizontal_scrollbar.set
)

notes_text.grid(
    row=0,
    column=0,
    sticky="nsew"
)

notes_vertical_scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)

notes_horizontal_scrollbar.grid(
    row=1,
    column=0,
    sticky="ew"
)

notes_area_frame.grid_rowconfigure(
    0,
    weight=1
)

notes_area_frame.grid_columnconfigure(
    0,
    weight=1
)

notes_buttons = ttk.Frame(notes_frame)

notes_buttons.pack(pady=10)

ttk.Button(
    notes_buttons,
    text="Open",
    command=open_notes
).pack(side="left", padx=4)

ttk.Button(
    notes_buttons,
    text="Save",
    command=save_notes
).pack(side="left", padx=4)

ttk.Button(
    notes_buttons,
    text="Save As",
    command=save_notes_as
).pack(side="left", padx=4)

ttk.Button(
    notes_buttons,
    text="Append",
    command=append_notes
).pack(side="left", padx=4)

ttk.Button(
    notes_buttons,
    text="Clear",
    command=clear_notes
).pack(side="left", padx=4)

ttk.Button(
    notes_buttons,
    text="Lock",
    command=lock_notes
).pack(side="left", padx=4)

ttk.Button(
    notes_buttons,
    text="Unlock",
    command=unlock_notes
).pack(side="left", padx=4)


# 29. EVENT STATUS

status_label = ttk.Label(
    root,
    text="Ready",
    anchor="w"
)

status_label.pack(
    fill="x",
    padx=10,
    pady=3
)

event_status_label = ttk.Label(
    root,
    text="Event Status: Waiting for user action",
    anchor="w"
)

event_status_label.pack(
    fill="x",
    padx=10,
    pady=3
)


# 30. EVENT BINDINGS

root.bind(
    "<Button-1>",
    mouse_click
)

root.bind(
    "<Button-3>",
    right_click
)

root.bind(
    "<Motion>",
    mouse_move
)

root.bind(
    "<KeyPress>",
    key_press
)

root.bind(
    "<KeyRelease>",
    key_release
)

first_entry.bind(
    "<FocusIn>",
    focus_in
)

first_entry.bind(
    "<FocusOut>",
    focus_out
)

second_entry.bind(
    "<FocusIn>",
    focus_in
)

second_entry.bind(
    "<FocusOut>",
    focus_out
)

notes_text.bind(
    "<FocusIn>",
    focus_in
)

notes_text.bind(
    "<FocusOut>",
    focus_out
)


# 31. LOAD SAVED APPLICATION DATA

load_app_data()

user_name_var.set(app_settings["name"])
precision_var.set(app_settings["precision"])
round_var.set(app_settings["round_result"])

precision_scale.set(app_settings["precision"])
update_precision(app_settings["precision"])

update_greeting()
update_input_preview()
display_history()


# 32. WINDOW CLOSE EVENT

root.protocol(
    "WM_DELETE_WINDOW",
    close_calculator
)


# 33. RUN APPLICATION

root.mainloop()
