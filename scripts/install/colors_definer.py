import json


class ColorsDefiner:
    # TODO: Create a class for each replacer
    replacers: dict[ str, # ACCENT-COLOR
        dict[ str, # default, light/dark
            str | dict[str, int] # random string, s/l/a
        ]
    ]
    # TODO: Create a class for each color
    colors: dict[str, dict[str, int]]

    def __init__(self, filename):
        """TODO: Implement this function"""
        with open(filename, 'r') as f:
            data = json.load(f)
        self.replacers = data.get('replacers', {})
        self.colors = data.get('colors', {})
