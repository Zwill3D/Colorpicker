import ctypes
import gui
from logik import load_colors, start_listener, on_c
from pynput import keyboard

#Teilt windows mit das das Programm DPI aware ist, damit die Mausposition auch bei Skalierung korrekt gelesen werden kann
PROCESS_PER_MONITOR_DPI_AWARE = 2
ctypes.windll.shcore.SetProcessDpiAwareness(PROCESS_PER_MONITOR_DPI_AWARE)

colors_dict = {}
current_color = []

load_colors("colors.json", colors_dict)

gui.run(colors_dict, current_color)

with keyboard.Listener(on_press = start_listener(colors_dict, current_color)) as listener:
    listener.join()