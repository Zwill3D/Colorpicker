import ctypes
import json
import gui

#Teilt windows mit das das Programm DPI aware ist, damit die Mausposition auch bei Skalierung korrekt gelesen werden kann
PROCESS_PER_MONITOR_DPI_AWARE = 2
ctypes.windll.shcore.SetProcessDpiAwareness(PROCESS_PER_MONITOR_DPI_AWARE)

colors_dict = {}

with open("colors.json", "r") as f:
    for line in f:
        entry = json.loads(line)
        colors_dict[entry[0]] = entry[1]

gui.run(colors_dict)

current_color = list(colors_dict.keys())[-1]
#print(current_color)