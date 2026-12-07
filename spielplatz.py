import json

def save_to_file(self, file="colors.json"):
        with open(file, "r") as f:
            for line in f:
                entry = json.loads(line)
                colors_dict[entry[0]] = entry[1]

def build_color_library():
    for i in colors_dict:
        pass