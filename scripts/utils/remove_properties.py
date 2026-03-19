def remove_properties(file, *args):
    """
    Remove properties from a file
    :param file: file name
    :param args: properties to remove
    """
    removed = []
    properties = {}
    comment_lines = []
    blank_lines = []
    
    try:
        with open(file, 'r') as f:
            for line in f:
                stripped = line.strip()
                if not stripped:
                    blank_lines.append(line)
                elif stripped.startswith('#') or stripped.startswith('!'):
                    comment_lines.append(line)
                elif '=' in stripped or ':' in stripped:
                    separator = '=' if '=' in stripped else ':'
                    key = stripped.split(separator)[0].strip()
                    properties[key] = line
                else:
                    comment_lines.append(line)
    except FileNotFoundError:
        return removed
    
    if args:
        for prop in args:
            if prop in properties:
                removed.append(prop)
                del properties[prop]
    else:
        removed = list(properties.keys())
        properties = {}
    
    try:
        with open(file, 'w') as f:
            for line in comment_lines:
                f.write(line)
            for line in blank_lines:
                f.write(line)
            for line in properties.values():
                f.write(line)
    except IOError:
        pass
    
    return removed