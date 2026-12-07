from pynput import mouse
from mss import MSS
import colorsys
from coloraide import Color
import pyperclip as clip


def get_rgb(x, y): #Gibt RGB Farbwerte des Pixel an der Cursor Position aus
    with MSS() as sct:
        monitor = {"top": y, "left": x, "width": 1, "height": 1}
        r, g, b = sct.grab(monitor).rgb
    return (r,g,b)

def start_listener(colors_dict): #startet Listener für den nächsten Linksklick
    listener = mouse.Listener(
        on_click=lambda x, y, button, pressed: on_click(
            x, y, button, pressed, colors_dict
        )
    )
    listener.start()
    return listener

def on_click(x, y, button, pressed, colors_dict): #Gibt Farbwerte des ausgewählten Pixels in 5 Farbformaten aus
    if button == mouse.Button.left and pressed:
        rgb_val = get_rgb(x, y)
        #print(rgb_val)
        hex_val = f"#{rgb_val[0]:02X}{rgb_val[1]:02X}{rgb_val[2]:02X}"
        #print(hex_val)
        hsl1, hsl2, hsl3 = colorsys.rgb_to_hls(*(chan / 255 for chan in rgb_val))
        hsl_val = (hsl1 * 360, hsl3 * 100, hsl2 * 100)
        #print(hsl_val)
        hsv1, hsv2, hsv3 = colorsys.rgb_to_hsv(*(chan / 255 for chan in rgb_val))
        hsv_val = (hsv1 * 360, hsv2 * 100, hsv3 * 100)
        #print(hsv_val)
        oklch_val = Color(hex_val).convert("oklch").to_string()
        #print(oklch_val)
        #color = ColorCLS(hex_val, rgb_val, hex_val, hsl_val, hsv_val, oklch_val)
        colors_dict[hex_val] = (rgb_val, hex_val, hsl_val, hsv_val, oklch_val)
        print(colors_dict[hex_val])
        clip.copy(hex_val)
        return False