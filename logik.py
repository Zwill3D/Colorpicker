from pynput import mouse, keyboard
from mss import MSS
import colorsys
from coloraide import Color
import pyperclip as clip
import json

hotkey = keyboard.HotKey(keyboard.HotKey.parse("<ctrl>+<shift>+c"))

def load_colors(file, colors_dict): #Lädt den Inhalt der colors.json Datei ins colors_dict Dictionary
    with open(file, "r") as f:
        for line in f:
            entry = json.loads(line)
            colors_dict[entry[0]] = entry[1]

def save_colors(colors_dict, file="colors.json"): #Überschreibt die colors.json Datei mit dem Inhalt des colors_dict Dictionarys
    with open(file, "w") as f:
        for key, value in colors_dict.items():
            json.dump([key, value], f)
            f.write("\n")

def add_color_to_dict(colors_dict, color): #Fügt einen neuen Eintrag ins colors_dict Dictionary hinzu
    colors_dict[color[0]] = color

def set_current_color(colors_dict, current_color): #Setzt den aktuellen Farbwert auf den zuletzt hinzugefügten Eintrag im colors_dict Dictionary
    latest_key = list(colors_dict.keys())[-1]
    current_color[:] = colors_dict[latest_key]

def get_rgb(x, y): #Gibt RGB Farbwerte des Pixel an der Cursor Position aus
    with MSS() as sct:
        monitor = {"top": y, "left": x, "width": 1, "height": 1}
        r, g, b = sct.grab(monitor).rgb
    return (r,g,b)

def start_listener(colors_dict, current_color, on_color_update): #startet Listener für den nächsten Linksklick
    listener = mouse.Listener(
        on_click=lambda x, y, button, pressed: on_click(
            x, y, button, pressed, colors_dict, current_color, on_color_update
        )
    )
    listener.start()
    return listener

def on_click(x, y, button, pressed, colors_dict, current_color, on_color_update): #Gibt Farbwerte des ausgewählten Pixels in 5 Farbformaten aus
    if button == mouse.Button.left and pressed:
        rgb_val = get_rgb(x, y)
        #print(rgb_val)
        hex_val = f"#{rgb_val[0]:02X}{rgb_val[1]:02X}{rgb_val[2]:02X}"
        #print(hex_val)
        hsl1, hsl2, hsl3 = colorsys.rgb_to_hls(*(chan / 255 for chan in rgb_val))
        hsl_val = (int(hsl1 * 360), int(hsl3 * 100), int(hsl2 * 100))
        #print(hsl_val)
        hsv1, hsv2, hsv3 = colorsys.rgb_to_hsv(*(chan / 255 for chan in rgb_val))
        hsv_val = (int(hsv1 * 360), int(hsv2 * 100), int(hsv3 * 100))
        #print(hsv_val)
        oklch_val = Color(hex_val).convert("oklch").to_string(precision= 4) 
        #print(oklch_val)
        add_color_to_dict(colors_dict, (hex_val, rgb_val, hsl_val, hsv_val, oklch_val))
        set_current_color(colors_dict, current_color)
        print(colors_dict[hex_val])
        print(current_color)
        clip.copy(hex_val)
        on_color_update(current_color)
        return False