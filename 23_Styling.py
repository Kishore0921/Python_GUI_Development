"""
Topic: Tkinter Styling
File: 23_Styling.py
Purpose: Learn how to style classic Tkinter and ttk widgets,
         customize fonts, colors, themes, padding and widget states.
"""

# 1. SHORT THEORY

# Classic Tkinter widgets can be styled using widget options.
# ttk widgets use ttk.Style() for styling.
# Fonts control text appearance.
# Foreground controls text color.
# Background controls widget background color.
# Padding controls space inside and around widgets.
# theme_use() changes the ttk theme.
# Widget-specific styles customize individual widget types.
# State styles control active, disabled and selected appearances.


# 2. IMPORTS

import tkinter as tk
from tkinter import ttk


# 3. MAIN WINDOW

root = tk.Tk()
root.title("Tkinter Styling")
root.geometry("550x650")
root.configure(bg="#eaf2f8")


# 4. COLOR SCHEME

BG_COLOR = "#eaf2f8"
PRIMARY_COLOR = "#154360"
BUTTON_COLOR = "#2874a6"
TEXT_COLOR = "#ffffff"
ACCENT_COLOR = "#d4efdf"


# 5. CLASSIC TKINTER STYLING

classic_label = tk.Label(
    root,
    text="Classic Tkinter Styling",
    font=("Arial", 18, "bold"),
    fg=PRIMARY_COLOR,
    bg=BG_COLOR
)
classic_label.pack(pady=10)

classic_button = tk.Button(
    root,
    text="Classic Button",
    font=("Arial", 11, "bold"),
    fg="white",
    bg=BUTTON_COLOR,
    activebackground="#1b4f72",
    activeforeground="white",
    padx=15,
    pady=8,
    relief="flat"
)
classic_button.pack(pady=5)


# 6. TTK STYLE

style = ttk.Style()

# Available themes can be checked using:
print("Available themes:", style.theme_names())

# Change theme
style.theme_use("clam")


# 7. TTK WIDGET STYLING

style.configure(
    "Custom.TLabel",
    font=("Arial", 16, "bold"),
    foreground=PRIMARY_COLOR,
    background=BG_COLOR,
    padding=10
)

style.configure(
    "Custom.TButton",
    font=("Arial", 11, "bold"),
    foreground="white",
    background=BUTTON_COLOR,
    padding=10
)

style.configure(
    "Custom.TEntry",
    font=("Arial", 11),
    padding=8
)

ttk.Label(
    root,
    text="TTK Styled Widgets",
    style="Custom.TLabel"
).pack(pady=10)

ttk.Button(
    root,
    text="Styled TTK Button",
    style="Custom.TButton"
).pack(pady=5)

ttk.Entry(
    root,
    style="Custom.TEntry",
    width=30
).pack(pady=5)


# 8. WIDGET-SPECIFIC STYLES

style.configure(
    "Custom.TFrame",
    background=ACCENT_COLOR,
    padding=15
)

content_frame = ttk.Frame(
    root,
    style="Custom.TFrame"
)
content_frame.pack(fill="x", padx=30, pady=15)

ttk.Label(
    content_frame,
    text="This is a styled frame.",
    background=ACCENT_COLOR,
    foreground=PRIMARY_COLOR
).pack()


# 9. ACTIVE AND DISABLED STATES

style.map(
    "Custom.TButton",
    background=[
        ("disabled", "#bdc3c7"),
        ("pressed", "#1b4f72"),
        ("active", "#3498db")
    ],
    foreground=[
        ("disabled", "#7f8c8d"),
        ("!disabled", "white")
    ]
)

disabled_button = ttk.Button(
    root,
    text="Disabled Button",
    style="Custom.TButton",
    state="disabled"
)
disabled_button.pack(pady=5)


# 10. SELECTED STATE

style.configure(
    "Custom.TRadiobutton",
    font=("Arial", 10),
    padding=5
)

choice_var = tk.StringVar(value="Python")

ttk.Radiobutton(
    root,
    text="Python",
    variable=choice_var,
    value="Python",
    style="Custom.TRadiobutton"
).pack()

ttk.Radiobutton(
    root,
    text="Java",
    variable=choice_var,
    value="Java",
    style="Custom.TRadiobutton"
).pack()


# 11. CLEAN APPLICATION LAYOUT

bottom_frame = ttk.Frame(root, padding=15)
bottom_frame.pack(fill="x", padx=20, pady=10)

ttk.Label(
    bottom_frame,
    text="Consistent fonts, colors and spacing",
    font=("Arial", 10)
).pack(pady=5)

ttk.Button(
    bottom_frame,
    text="Close Application",
    command=root.destroy
).pack(pady=5)


# 12. RUN APPLICATION

root.mainloop()