def remove_keywords(file, *args):
    """
    Remove keywords from a file
    :param file: file name
    :param args: keywords to remove
    """
    with open(file, 'r') as f:
        lines = f.readlines()
    
    # Filter out lines that contain any of the keywords
    filtered_lines = [line for line in lines if not any(keyword in line for keyword in args)]
    
    with open(file, 'w') as f:
        f.writelines(filtered_lines)
