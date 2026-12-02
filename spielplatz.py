def save_to_file(self, filename="colors.txt"):
        with open(filename, "a") as f:
            f.write(f"{self.name},{self.rgb},{self.hex},{self.hsl},{self.hsv},{self.oklch}\n")