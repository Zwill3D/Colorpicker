from PIL import Image

class ColorCLS:
    def __init__(self, name, rgb, hex, hsl, hsv, oklch):
        self.name = name
        self.rgb = rgb
        self.hex = hex
        self.hsl = hsl
        self.hsv = hsv
        self.oklch = oklch

    def create_preview_img(self):
        img = Image.new("RGB", (100, 100), self.rgb)
        return img

    def set_name(self, name):
        self.name = name    

    