import json


import json


class ColorsDefiner:
    replacers: dict[str, dict[str, str | dict[str, int]]]
    colors: dict[str, dict[str, int]]

    def __init__(self, filename):
        """TODO: Implement this function"""
        with open(filename, 'r') as f:
            data = json.load(f)
        self.replacers = data.get('replacers', {})
        self.colors = data.get('colors', {})
