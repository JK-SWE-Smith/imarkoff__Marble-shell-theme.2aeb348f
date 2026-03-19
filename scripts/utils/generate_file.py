import os
import shutil
from .gnome import gnome_version
from .get_version_folder import get_version_folders

def generate_file(folder, temp_folder, final_file):
    """
    Combines all files in a folder into a single file
    :param folder: source folder
    :param temp_folder: temporary folder
    :param final_file: location where file will be created
    """
    # Ensure temp_folder exists
    os.makedirs(temp_folder, exist_ok=True)
    
    # Get all files from the source folder
    files = []
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if os.path.isfile(filepath):
            files.append(filepath)
    
    # Sort files to ensure consistent ordering
    files.sort()
    
    # Create the final directory if it doesn't exist
    os.makedirs(os.path.dirname(final_file), exist_ok=True)
    
    # Combine all files into the final file
    with open(final_file, 'wb') as outfile:
        for filepath in files:
            with open(filepath, 'rb') as infile:
                shutil.copyfileobj(infile, outfile)