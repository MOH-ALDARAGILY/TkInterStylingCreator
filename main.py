import tkinter as tk
from tkinter import font

TITLE = "Styling"

X_PADDING = 8
Y_PADDING = 10

root = tk.Tk()
root.title(TITLE)
root.geometry("600x410")

# Text frame
txt_fr = tk.Frame(root)
txt_fr.config(width=560, height=200, padx=X_PADDING, pady=Y_PADDING)
txt_fr.pack()

txt_fr.grid_propagate(False)
txt_fr.columnconfigure(0, weight=10)

current_font = font.Font(family="Helvetica", size=16)


# Text box
txt = tk.Text(txt_fr)
txt.config(font=current_font)
txt.insert(tk.END, "Type text here")
txt.grid(row=0, column=0)
txt.grid_rowconfigure(0, weight=1)
txt.grid_columnconfigure(0, weight=1)


def set_family(_):
    current_font.config(family=family_listbox.get(family_listbox.curselection()))


def set_size(_):
    current_font.config(size=size_listbox.get(size_listbox.curselection()))


def set_style(_):
    _styles = []
    for _style in style_listbox.curselection():
        _styles.append(style_listbox.get(_style))

    (
        current_font.config(weight="bold")
        if "Bold" in _styles
        else current_font.config(weight="normal")
    )
    (
        current_font.config(slant="italic")
        if "Italic" in _styles
        else current_font.config(slant="roman")
    )
    (
        current_font.config(underline=tk.TRUE)
        if "Underline" in _styles
        else current_font.config(underline=tk.FALSE)
    )
    (
        current_font.config(overstrike=tk.TRUE)
        if "Strike" in _styles
        else current_font.config(overstrike=tk.FALSE)
    )


def set_color(_):
    txt.config(fg=color_listbox.get(color_listbox.curselection()).lower())


# Font frame
font_fr = tk.Frame(root)
font_fr.config(pady=Y_PADDING)
font_fr.pack()

# Font
# Font family
# Font family frame
family_fr = tk.Frame(font_fr)
family_fr.config(padx=X_PADDING)
family_fr.pack(side=tk.LEFT)

# Font family label:
family_lbl = tk.Label(family_fr)
family_lbl.config(text="Family")
family_lbl.pack()

# Font family listbox
family_listbox = tk.Listbox(family_fr)
family_listbox.config(exportselection=tk.FALSE)

for family in font.families():
    family_listbox.insert(tk.END, family)

family_listbox.pack()
family_listbox.bind("<ButtonRelease-1>", set_family)

# Font size
# Font size frame
size_fr = tk.Frame(font_fr)
size_fr.config(padx=X_PADDING)
size_fr.pack(side=tk.LEFT)

# Font size label:
size_lbl = tk.Label(size_fr)
size_lbl.config(text="Size")
size_lbl.pack()

# Font family listbox
size_listbox = tk.Listbox(size_fr)

sizes = [
    10,
    12,
    14,
    16,
    18,
    20,
    22,
    24,
    26,
    28,
    32,
    34,
    36,
    38,
    40,
    42,
    44,
    46,
    48,
    50,
    52,
]

for size in sizes:
    size_listbox.insert(tk.END, size)

size_listbox.pack()
size_listbox.config(exportselection=tk.FALSE)
size_listbox.bind("<ButtonRelease-1>", set_size)


# Font style
# Font style frame
style_fr = tk.Frame(font_fr)
style_fr.config(padx=X_PADDING)
style_fr.pack(side=tk.LEFT)

# Font style label:
style_lbl = tk.Label(style_fr)
style_lbl.config(text="Style")
style_lbl.pack()

# Font style listbox
style_listbox = tk.Listbox(style_fr)
style_listbox.config(selectmode=tk.EXTENDED, exportselection=tk.FALSE)


styles = ["Regular", "Bold", "Italic", "Underline", "Strike"]

for style in styles:
    style_listbox.insert(tk.END, style)

style_listbox.pack()
style_listbox.bind("<ButtonRelease-1>", set_style)


# Font color
# Font color frame
color_fr = tk.Frame(font_fr)
color_fr.config(padx=X_PADDING)
color_fr.pack(side=tk.LEFT)

# Font color label:
color_lbl = tk.Label(color_fr)
color_lbl.config(text="Color")
color_lbl.pack()

# Font color listbox
color_listbox = tk.Listbox(color_fr)

colors = ["Black", "Red", "Orange", "Yellow", "Green", "Blue", "Indigo", "Violet"]

for color in colors:
    color_listbox.insert(tk.END, color)

color_listbox.pack()
style_listbox.config(exportselection=tk.FALSE)
color_listbox.bind("<ButtonRelease-1>", set_color)

root.mainloop()
