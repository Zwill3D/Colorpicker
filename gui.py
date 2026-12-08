import tkinter as tk
from tkinter import ttk
import pyperclip
from logik import start_listener, save_colors, load_colors

def run(colors_dict, current_color):

    root = tk.Tk()  
    root.title("Colorpicker")
    root.geometry("480x360")
    root["bg"] = "#CFB485"

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")

    tab_colorpicker = ttk.Frame(notebook)
    tab_color_library = ttk.Frame(notebook)

    notebook.add(tab_colorpicker, text="Colorpicker")
    notebook.add(tab_color_library, text="Farbbibliothek")

    #Tab Frames
    FrameColorpicker = tk.Frame(tab_colorpicker, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    FrameColorLibrary = tk.Frame(tab_color_library, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    FrameColorpicker.pack(fill="both", expand=True)
    FrameColorLibrary.pack(fill="both", expand=True)

    #FrameLabels
    frame_labels = tk.Frame(FrameColorpicker, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_labels.grid(row=0, column=0, columnspan=6)

    label_clr = ttk.Label(frame_labels, text="Farbvorschau", font=("Helvetica", 16), foreground="#171717", background="#94683B", padding=3)
    label_clr.grid(row=0, column=0)

    label_values = ttk.Label(frame_labels, text="Farbwerte", font=("Helvetica", 16), foreground="#171717", background="#94683B", padding=3)
    label_values.grid(row=0, column=1)

    #FrameColor
    frame_color = tk.Frame(FrameColorpicker, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_color.grid(row=1, column=0, columnspan=2, rowspan=5)

    canvas_color = tk.Canvas(frame_color, width=150, height=150, bg="white")
    canvas_color.grid(row=0, column=0, padx=5, pady=5)

    combobox_colors = ttk.Combobox(frame_color, values=("peter", "klaus", "maya", "ulfred"), state="readonly", width=20) 
    combobox_colors.grid(row=1, column=0, padx=5, pady=5)
    combobox_colors.set("Farbkatalog")

    #FrameColorValues
    frame_color_values = tk.Frame(FrameColorpicker, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_color_values.grid(row=1, column=2, columnspan=4, rowspan=5)

    #FrameRGB
    frame_1 = tk.Frame(frame_color_values, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_1.grid(row=1, column=2, columnspan=4)

    label_1 = ttk.Label(frame_1, text="RGB:", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_1.pack(side="left", padx=5, pady=5)

    label_1_value = ttk.Label(frame_1, text="(0, 0, 0)", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_1_value.pack(side="left", padx=5, pady=5)

    button_1_copy = ttk.Button(frame_1, text="Copy", command=lambda: pyperclip.copy(label_1_value.cget("text")))
    button_1_copy.pack(side="right", padx=5, pady=5)

    #FrameHEX
    frame_2 = tk.Frame(frame_color_values, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_2.grid(row=2, column=2, columnspan=4)

    label_2 = ttk.Label(frame_2, text="HEX:", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_2.pack(side="left", padx=5, pady=5)

    label_2_value = ttk.Label(frame_2, text="#000000", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_2_value.pack(side="left", padx=5, pady=5)

    button_2_copy = ttk.Button(frame_2, text="Copy", command=lambda: pyperclip.copy(label_2_value.cget("text")))
    button_2_copy.pack(side="right", padx=5, pady=5)

    #FrameHSL
    frame_3 = tk.Frame(frame_color_values, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_3.grid(row=3, column=2, columnspan=4)

    label_3 = ttk.Label(frame_3, text="HSL:", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_3.pack(side="left", padx=5, pady=5)

    label_3_value = ttk.Label(frame_3, text="(0, 0, 0)", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_3_value.pack(side="left", padx=5, pady=5)

    button_3_copy = ttk.Button(frame_3, text="Copy", command=lambda: pyperclip.copy(label_3_value.cget("text")))
    button_3_copy.pack(side="right", padx=5, pady=5)

    #FrameHSV
    frame_4 = tk.Frame(frame_color_values, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_4.grid(row=4, column=2, columnspan=4)

    label_4 = ttk.Label(frame_4, text="HSV:", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_4.pack(side="left", padx=5, pady=5)

    label_4_value = ttk.Label(frame_4, text="(0, 0, 0)", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_4_value.pack(side="left", padx=5, pady=5)

    button_4_copy = ttk.Button(frame_4, text="Copy", command=lambda: pyperclip.copy(label_4_value.cget("text")))
    button_4_copy.pack(side="right", padx=5, pady=5)

    #FrameOKLCH
    frame_5 = tk.Frame(frame_color_values, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_5.grid(row=5, column=2, columnspan=4)

    label_5 = ttk.Label(frame_5, text="OKLCH:", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_5.pack(side="left", padx=5, pady=5)

    label_5_value = ttk.Label(frame_5, text="(0, 0, 0)", font=("Helvetica", 12), foreground="#171717", background="#CFB485", padding=3)
    label_5_value.pack(side="left", padx=5, pady=5)

    button_5_copy = ttk.Button(frame_5, text="Copy", command=lambda: pyperclip.copy(label_5_value.cget("text")))
    button_5_copy.pack(side="right", padx=5, pady=5)

    def update_color_values(current_color):
        canvas_color.config(bg=current_color[0])
        label_1_value.config(text=current_color[1])
        label_2_value.config(text=current_color[0])
        label_3_value.config(text=current_color[2])
        label_4_value.config(text=current_color[3])
        label_5_value.config(text=current_color[4])

    #FrameButtons
    frame_buttons = tk.Frame(FrameColorpicker, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_buttons.grid(row=6, column=0, columnspan=7, pady=5)

    button_save_color = ttk.Button(frame_buttons, text="Farbe speichern") 
    button_save_color.pack(side="left", padx=5, pady=5)

    button_pick_color = ttk.Button(
        frame_buttons,
        text="Farbe erkennen",
        command=lambda: start_listener(
            colors_dict,
            current_color,
            lambda color: root.after(0, update_color_values, color),
        ),
    )
    button_pick_color.pack(side="left", padx=5, pady=5)

    #FrameSearch
    frame_search = tk.Frame(FrameColorLibrary, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_search.pack(fill="x")

    entry_search = ttk.Entry(frame_search, width=30)
    entry_search.pack(side="left", padx=5, pady=5)

    button_search = ttk.Button(frame_search, text="Farbe suchen")
    button_search.pack(side="left", padx=5, pady=5)

    #FrameColorLibrary
    frame_color_library = tk.Frame(FrameColorLibrary, relief="solid", bd=0, highlightthickness=2, highlightbackground="#BE2226", highlightcolor="#BE2226", background="#F25826")
    frame_color_library.pack(fill="both", expand=True)

    canvas_color_library = tk.Canvas(frame_color_library, bg="#CFB485")

    root.mainloop()
