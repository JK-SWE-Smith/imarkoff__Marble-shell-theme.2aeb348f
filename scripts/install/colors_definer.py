import json


class ColorsDefiner:
    replacers: dict[ str,
        dict[ str,
            str | dict[str, int]
        ]
    ]
    colors: dict[str, dict[str, int]]

    def __init__(self, filename):
        colors_dict = json.load(open(filename))
        self.replacers = colors_dict["colors"]
        self.colors = colors_dict["elements"]
