from pynput import mouse
import ctypes
from mss import MSS


# teilt windows mit das das Programm DPI aware ist, damit die Mausposition auch bei Skalierung korrekt gelesen werden kann
PROCESS_PER_MONITOR_DPI_AWARE = 2
ctypes.windll.shcore.SetProcessDpiAwareness(PROCESS_PER_MONITOR_DPI_AWARE)


mc = mouse.Controller()


def read_color(): #liest die Farbe des Pixels an der aktuellen Mausposition aus und gibt sie in der Konsole aus
    print(format(mc.position))

def on_click(x,y,button, pressed, injected): #Führt die Funktion read_color() aus, wenn die linke Maustaste gedrückt wird
    if button == mouse.Button.left and pressed:
        read_color()
        return False

with mouse.Listener(on_click = on_click) as listener: #startet den Listener, der auf Mausklicks wartet
    listener.join()

