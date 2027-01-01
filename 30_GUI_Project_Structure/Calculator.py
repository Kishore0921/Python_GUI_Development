import tkinter as tk
from tkinter import ttk, messagebox, filedialog

# 1. Main Window

root = tk.Tk()
root.title("Python GUI Calculator")
root.geometry("500x850")
root.configure(bg="lightgreen")
root.minsize(350, 600)

# 1A. Tkinter Control Variables

first_number_var = tk.StringVar()
second_number_var = tk.StringVar()
operation_var = tk.StringVar(value="Addition (+)")
quantity_var = tk.StringVar(value="1")
round_var = tk.BooleanVar(value=False)
details_var = tk.BooleanVar(value=False)
precision_var = tk.IntVar(value=2)
result_var = tk.StringVar(value="Result:")
last_answer_var = tk.DoubleVar(value=0.0)
user_name_var = tk.StringVar(value="")

settings_window = None

# 2. Scrollable Area

canvas = tk.Canvas(root, bg="lightgreen", highlightthickness=0)
scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)

canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

main_frame = tk.Frame(canvas, bg="lightgreen")
frame_window = canvas.create_window((0, 0), window=main_frame, anchor="nw")

main_frame.bind(
    "<Configure>",
    lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.bind(
    "<Configure>",
    lambda event: canvas.itemconfig(frame_window, width=event.width)
)

canvas.bind_all(
    "<MouseWheel>",
    lambda event: canvas.yview_scroll(int(-event.delta / 120), "units")
)

# 3. Event Functions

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
    event_status_label.config(text="Double Click: Calculator Reset")


# 4. Calculator and Menu Functions

def show_callback_message(title, message):
    messagebox.showinfo(title, message)


def new_calculation():
    first_number_var.set("")
    second_number_var.set("")
    operation_var.set("Addition (+)")
    quantity_var.set("1")
    round_var.set(False)
    details_var.set(False)
    precision_scale.set(2)
    last_answer_var.set(0.0)
    result_var.set("Result:")
    result_label.config(fg="#196f3d")


def open_notes():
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

        messagebox.showinfo("Opened", "Notes opened successfully.")

    except OSError as error:
        messagebox.showerror("Open Error", str(error))


def save_notes():
    content = notes_text.get("1.0", "end-1c")

    if not content.strip():
        messagebox.showwarning("Empty Notes", "Enter notes before saving.")
        return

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

        messagebox.showinfo("Saved", "Notes saved successfully.")

    except OSError as error:
        messagebox.showerror("Save Error", str(error))


def select_folder():
    folder_path = filedialog.askdirectory(
        title="Select a Folder"
    )

    if folder_path:
        messagebox.showinfo("Selected Folder", folder_path)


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


def clear_history():
    if history_listbox.size() == 0:
        messagebox.showinfo("History", "No history to clear.")
        return

    if messagebox.askyesno("Clear History", "Delete all calculation history?"):
        history_listbox.delete(0, tk.END)


def close_calculator():
    if messagebox.askyesno("Exit", "Do you want to close the calculator?"):
        root.destroy()


# 4A. Multiple Windows - Settings Window

def open_settings(event=None):
    global settings_window

    if settings_window is not None and settings_window.winfo_exists():
        settings_window.lift()
        settings_window.focus_force()
        return

    settings_window = tk.Toplevel(root)
    settings_window.title("Calculator Settings")
    settings_window.geometry("320x300")
    settings_window.resizable(False, False)
    settings_window.configure(bg="lightgreen")

    settings_window.transient(root)
    settings_window.grab_set()

    tk.Label(
        settings_window,
        text="Settings Window",
        font=("Arial", 16, "bold"),
        fg="#154360",
        bg="lightgreen"
    ).pack(pady=15)

    name_var = tk.StringVar(value=user_name_var.get())
    decimals_var = tk.IntVar(value=precision_var.get())
    round_setting_var = tk.BooleanVar(value=round_var.get())

    tk.Label(
        settings_window,
        text="Enter your name:",
        bg="lightgreen"
    ).pack()

    name_input = tk.Entry(
        settings_window,
        textvariable=name_var,
        justify="center"
    )
    name_input.pack(pady=5)
    name_input.focus_set()

    tk.Label(
        settings_window,
        text="Default decimal places:",
        bg="lightgreen"
    ).pack(pady=(10, 0))

    tk.Spinbox(
        settings_window,
        from_=0,
        to=5,
        textvariable=decimals_var,
        width=8,
        justify="center"
    ).pack(pady=5)

    tk.Checkbutton(
        settings_window,
        text="Round results by default",
        variable=round_setting_var,
        bg="lightgreen"
    ).pack(pady=5)

    def save_settings():
        try:
            decimals = int(decimals_var.get())
        except (tk.TclError, ValueError):
            messagebox.showerror(
                "Invalid Input",
                "Decimal places must be a whole number between 0 and 5.",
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
        precision_scale.set(decimals)
        round_var.set(round_setting_var.get())
        update_greeting()

        event_status_label.config(text="Settings saved from Settings window")
        close_settings()

    def close_settings():
        global settings_window

        if settings_window is not None and settings_window.winfo_exists():
            settings_window.grab_release()
            settings_window.destroy()

        settings_window = None
        root.focus_force()

    buttons_row = tk.Frame(settings_window, bg="lightgreen")
    buttons_row.pack(pady=15)

    tk.Button(
        buttons_row,
        text="Save",
        width=8,
        bg="lightblue",
        command=save_settings
    ).pack(side="left", padx=5)

    tk.Button(
        buttons_row,
        text="Close",
        width=8,
        bg="orange",
        command=close_settings
    ).pack(side="left", padx=5)

    settings_window.protocol("WM_DELETE_WINDOW", close_settings)
    settings_window.bind("<Return>", lambda e: save_settings())
    settings_window.bind("<Escape>", lambda e: close_settings())


# 5. Menu Bar

menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

# File Menu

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
    label="Select Folder",
    command=select_folder
)

file_menu.add_separator()

export_menu = tk.Menu(file_menu, tearoff=0)
export_menu.add_command(
    label="Export Notes",
    command=save_notes
)

file_menu.add_cascade(label="Export", menu=export_menu)

file_menu.add_separator()
file_menu.add_command(label="Exit", command=close_calculator)

menu_bar.add_cascade(label="File", menu=file_menu)

# Edit Menu

edit_menu = tk.Menu(menu_bar, tearoff=0)

edit_menu.add_command(label="Cut", command=cut_text, accelerator="Ctrl+X")
edit_menu.add_command(label="Copy", command=copy_text, accelerator="Ctrl+C")
edit_menu.add_command(label="Paste", command=paste_text, accelerator="Ctrl+V")

edit_menu.add_separator()

edit_menu.add_command(
    label="Select All",
    command=select_all,
    accelerator="Ctrl+A"
)

menu_bar.add_cascade(label="Edit", menu=edit_menu)

# View Menu

view_menu = tk.Menu(menu_bar, tearoff=0)
view_menu.add_command(label="Clear History", command=clear_history)

menu_bar.add_cascade(label="View", menu=view_menu)

# Window Menu

window_menu = tk.Menu(menu_bar, tearoff=0)
window_menu.add_command(
    label="Settings",
    command=open_settings,
    accelerator="Ctrl+T"
)

menu_bar.add_cascade(label="Window", menu=window_menu)

# Help Menu

help_menu = tk.Menu(menu_bar, tearoff=0)

help_menu.add_command(
    label="About",
    command=lambda: messagebox.showinfo(
        "About",
        "Python GUI Calculator\nBuilt using Tkinter."
    )
)

menu_bar.add_cascade(label="Help", menu=help_menu)

# Keyboard Shortcuts

root.bind("<Control-n>", lambda event: new_calculation())
root.bind("<Control-o>", lambda event: open_notes())
root.bind("<Control-s>", lambda event: save_notes())
root.bind("<Control-x>", lambda event: cut_text())
root.bind("<Control-c>", lambda event: copy_text())
root.bind("<Control-v>", lambda event: paste_text())
root.bind("<Control-a>", lambda event: select_all())
root.bind("<Control-t>", open_settings)


# 6. Header

header_frame = tk.Frame(main_frame, bg="lightgreen")
header_frame.pack(fill="x", padx=10, pady=5)

title_label = tk.Label(
    header_frame,
    text="Python GUI Calculator",
    font=("Arial", 20, "bold"),
    fg="#154360",
    bg="lightgreen"
)
title_label.pack(pady=10)

title_label.bind("<Double-Button-1>", title_double_click)

greeting_label = tk.Label(
    header_frame,
    text="Welcome! Open Settings to enter your name.",
    font=("Arial", 11, "italic"),
    fg="#154360",
    bg="lightgreen"
)
greeting_label.pack()


def update_greeting():
    name = user_name_var.get()

    if name:
        greeting_label.config(text=f"Welcome, {name}!")
    else:
        greeting_label.config(text="Welcome! Open Settings to enter your name.")


user_name_var.trace_add("write", lambda *args: update_greeting())

description_label = tk.Label(
    header_frame,
    text="Enter two numbers and select an operation.",
    bg="white",
    font=("Arial", 11),
    padx=10,
    pady=5
)
description_label.pack(pady=5)


# 7. Input Fields

input_frame = tk.Frame(main_frame, bg="lightgreen")
input_frame.pack(pady=10)

tk.Label(
    input_frame,
    text="First Number:",
    bg="lightgreen"
).grid(row=0, column=0, padx=5, pady=5)

first_entry = tk.Entry(
    input_frame,
    width=25,
    justify="center",
    textvariable=first_number_var
)
first_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(
    input_frame,
    text="Second Number:",
    bg="lightgreen"
).grid(row=1, column=0, padx=5, pady=5)

second_entry = tk.Entry(
    input_frame,
    width=25,
    justify="center",
    textvariable=second_number_var
)
second_entry.grid(row=1, column=1, padx=5, pady=5)

# Live Input Display

input_preview_var = tk.StringVar(
    value="Enter numbers to see the live preview."
)

input_preview_label = tk.Label(
    input_frame,
    textvariable=input_preview_var,
    bg="lightgreen"
)
input_preview_label.grid(row=2, column=0, columnspan=2, pady=5)


def update_input_preview(*args):
    input_preview_var.set(
        f"Current Inputs: {first_number_var.get()} and {second_number_var.get()}"
    )


first_number_var.trace_add("write", update_input_preview)
second_number_var.trace_add("write", update_input_preview)


# 8. Operation Dropdown

operations = [
    "Addition (+)",
    "Subtraction (-)",
    "Multiplication (×)",
    "Division (÷)"
]

operation_combo = ttk.Combobox(
    main_frame,
    values=operations,
    state="readonly",
    width=25,
    textvariable=operation_var
)
operation_combo.pack(pady=10)
operation_combo.current(0)


# 9. Spinbox - Quantity

tk.Label(
    main_frame,
    text="Select Quantity:",
    bg="lightgreen"
).pack(pady=5)

quantity_spinbox = tk.Spinbox(
    main_frame,
    from_=1,
    to=20,
    textvariable=quantity_var,
    width=10
)
quantity_spinbox.pack(pady=5)


# 10. Checkbuttons

options_frame = tk.Frame(main_frame, bg="lightgreen")
options_frame.pack(pady=5)

tk.Checkbutton(
    options_frame,
    text="Round Result",
    variable=round_var,
    bg="lightgreen"
).pack(side="left", padx=5)

tk.Checkbutton(
    options_frame,
    text="Show Calculation",
    variable=details_var,
    bg="lightgreen"
).pack(side="left", padx=5)


# 11. Scale - Precision

precision_label = tk.Label(
    main_frame,
    text="Decimal Places: 2",
    bg="lightgreen"
)
precision_label.pack(pady=5)


def update_precision(value):
    precision_label.config(
        text=f"Decimal Places: {int(float(value))}"
    )


precision_scale = tk.Scale(
    main_frame,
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


# 12. Result

result_label = tk.Label(
    main_frame,
    textvariable=result_var,
    font=("Arial", 14, "bold"),
    fg="#196f3d",
    bg="white",
    width=35,
    height=2,
    relief="ridge"
)
result_label.pack(pady=10)

last_answer_label = tk.Label(
    main_frame,
    textvariable=last_answer_var,
    bg="lightgreen"
)
last_answer_label.pack(pady=2)


# 13. Calculation History

tk.Label(
    main_frame,
    text="Calculation History",
    font=("Arial", 12, "bold"),
    bg="lightgreen"
).pack(pady=5)

history_listbox = tk.Listbox(main_frame, width=45, height=5)
history_listbox.pack(pady=5)


def show_history(event):
    selected = history_listbox.curselection()

    if selected:
        result_var.set(history_listbox.get(selected[0]))
        result_label.config(fg="#196f3d")


history_listbox.bind("<<ListboxSelect>>", show_history)


# 14. Calculator Function

def calculate():
    try:
        num1 = float(first_entry.get())
        num2 = float(second_entry.get())
        quantity = int(quantity_spinbox.get())

        selected = operation_combo.get()

        if selected == "Addition (+)":
            symbol = "+"
            answer = num1 + num2

        elif selected == "Subtraction (-)":
            symbol = "-"
            answer = num1 - num2

        elif selected == "Multiplication (×)":
            symbol = "*"
            answer = num1 * num2

        elif selected == "Division (÷)":
            symbol = "/"

            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero!")
                return

            answer = num1 / num2

        else:
            messagebox.showwarning("Warning", "Select an operation.")
            return

        answer *= quantity

        if round_var.get():
            answer = round(answer, precision_var.get())

        last_answer_var.set(answer)

        calculation = (
            f"({num1:g} {symbol} {num2:g}) × {quantity} = {answer:g}"
        )

        if details_var.get():
            result_var.set(calculation)
        else:
            result_var.set(f"Result: {answer:g}")

        result_label.config(fg="#196f3d")

        history_listbox.insert(tk.END, calculation)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter valid numbers and quantity."
        )


# 15. Clear and History Functions

def clear_fields():
    if messagebox.askyesno("Clear", "Clear calculator fields?"):
        new_calculation()


def remove_history():
    selected = history_listbox.curselection()

    if not selected:
        messagebox.showwarning(
            "Selection",
            "Select a history item first."
        )
        return

    if messagebox.askyesno("Remove", "Remove selected calculation?"):
        for index in reversed(selected):
            history_listbox.delete(index)


# 16. Calculator Buttons

button_frame = tk.Frame(main_frame, bg="lightgreen")
button_frame.pack(pady=5)

tk.Button(
    button_frame,
    text="Calculate",
    command=calculate,
    bg="lightblue"
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    bg="orange"
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Callback Demo",
    command=lambda: show_callback_message(
        "Callback", "This button called a function with arguments."
    )
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Settings",
    command=open_settings,
    bg="khaki"
).pack(side="left", padx=5)

history_buttons = tk.Frame(main_frame, bg="lightgreen")
history_buttons.pack(pady=5)

tk.Button(
    history_buttons,
    text="Remove Selected",
    command=remove_history
).pack(side="left", padx=5)

tk.Button(
    history_buttons,
    text="Clear History",
    command=clear_history
).pack(side="left", padx=5)


# 17. Notes Editor

notes_frame = tk.Frame(
    main_frame,
    bg="lightgreen",
    relief="groove",
    bd=2,
    padx=10,
    pady=5
)
notes_frame.pack(padx=20, pady=5, fill="x")

tk.Label(
    notes_frame,
    text="Notes Editor",
    font=("Arial", 12, "bold"),
    bg="lightgreen"
).pack(pady=5)

notes_text = tk.Text(
    notes_frame,
    width=45,
    height=5,
    wrap=tk.WORD,
    font=("Arial", 10)
)
notes_text.pack(pady=5)


def clear_notes():
    if messagebox.askyesno("Clear Notes", "Delete all notes?"):
        notes_text.config(state=tk.NORMAL)
        notes_text.delete("1.0", tk.END)


def lock_notes():
    notes_text.config(state=tk.DISABLED)


def unlock_notes():
    notes_text.config(state=tk.NORMAL)


notes_buttons = tk.Frame(notes_frame, bg="lightgreen")
notes_buttons.pack(pady=5)

tk.Button(
    notes_buttons,
    text="Open Notes",
    command=open_notes
).pack(side="left", padx=3)

tk.Button(
    notes_buttons,
    text="Save Notes",
    command=save_notes
).pack(side="left", padx=3)

tk.Button(
    notes_buttons,
    text="Clear Notes",
    command=clear_notes
).pack(side="left", padx=3)

tk.Button(
    notes_buttons,
    text="Lock",
    command=lock_notes
).pack(side="left", padx=3)

tk.Button(
    notes_buttons,
    text="Unlock",
    command=unlock_notes
).pack(side="left", padx=3)


# 18. Event Status

event_status_label = tk.Label(
    main_frame,
    text="Event Status: Waiting for user action",
    bg="white",
    fg="#154360",
    font=("Arial", 9),
    width=50,
    wraplength=400
)
event_status_label.pack(pady=10)


# 19. Event Bindings

root.bind("<Button-1>", mouse_click)
root.bind("<Button-3>", right_click)
root.bind("<Motion>", mouse_move)

root.bind("<KeyPress>", key_press)
root.bind("<KeyRelease>", key_release)

first_entry.bind("<FocusIn>", focus_in)
first_entry.bind("<FocusOut>", focus_out)

second_entry.bind("<FocusIn>", focus_in)
second_entry.bind("<FocusOut>", focus_out)

notes_text.bind("<FocusIn>", focus_in)
notes_text.bind("<FocusOut>", focus_out)


# 20. Footer

tk.Button(
    main_frame,
    text="Close Calculator",
    bg="tomato",
    command=close_calculator
).pack(pady=15)


# 21. Event Loop

root.mainloop()