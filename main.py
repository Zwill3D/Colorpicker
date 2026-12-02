from pynput import mouse
import ctypes
from mss import MSS
import colorsys
from coloraide import Color
from classes import ColorCLS


# teilt windows mit das das Programm DPI aware ist, damit die Mausposition auch bei Skalierung korrekt gelesen werden kann
PROCESS_PER_MONITOR_DPI_AWARE = 2
ctypes.windll.shcore.SetProcessDpiAwareness(PROCESS_PER_MONITOR_DPI_AWARE)


mc = mouse.Controller()


def get_rgb(): #Gibt RGB Farbwerte des Pixel an der Cursor Position aus
    x, y = mc.position
    with MSS() as sct:
        monitor = {"top": y, "left": x, "width": 1, "height": 1}
        r, g, b = sct.grab(monitor).rgb
    return (r,g,b)

def save_color(ColorCLS): #Speichert die ausgewählte Farbe
    with open("colors.txt", "a") as f:
        f.write(f"{ColorCLS.name},{ColorCLS.rgb},{ColorCLS.hex},{ColorCLS.hsl},{ColorCLS.hsv},{ColorCLS.oklch}\n")


def on_click(x, y, button, pressed): #Gibt Farbwerte des ausgewählten Pixels in 5 Farbformaten aus
    if button == mouse.Button.left and pressed:
        rgb_val = get_rgb()
        print(rgb_val)
        hex_val = f"#{rgb_val[0]:02X}{rgb_val[1]:02X}{rgb_val[2]:02X}"
        print(hex_val)
        hsl1, hsl2, hsl3 = colorsys.rgb_to_hls(*(chan / 255 for chan in rgb_val))
        hsl_val = (hsl1 * 360, hsl3 * 100, hsl2 * 100)
        print(hsl_val)
        hsv1, hsv2, hsv3 = colorsys.rgb_to_hsv(*(chan / 255 for chan in rgb_val))
        hsv_val = (hsv1 * 360, hsv2 * 100, hsv3 * 100)
        print(hsv_val)
        oklch_val = Color(hex_val).convert("oklch").to_string()
        print(oklch_val)
        color = ColorCLS(hex_val, rgb_val, hex_val, hsl_val, hsv_val, oklch_val)
        save_color(color)
        return False

with mouse.Listener(on_click = on_click) as listener: #startet Listener für den nächsten Linksklick
    listener.join()