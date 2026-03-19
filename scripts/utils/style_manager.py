import os

from scripts.utils import generate_file


import os

from scripts.utils import generate_file


class StyleManager:
    """Manages the style files for the theme."""

    def __init__(self, output_file: str):
        """
        :param output_file: The path to the output file where styles will be combined.
        """
        self.output_file = output_file

    def append_content(self, content: str):
        """
        Append content to the output file.
        :raises FileNotFoundError: if the file does not exist.
        """
        if not os.path.exists(self.output_file):
            raise FileNotFoundError(f"File {self.output_file} does not exist")
        
        with open(self.output_file, 'r', encoding='utf-8') as f:
            existing_content = f.read()
        
        with open(self.output_file, 'w', encoding='utf-8') as f:
            f.write(existing_content + content)

    def prepend_content(self, content: str):
        """
        Prepend content to the output file.
        :raises FileNotFoundError: if the file does not exist.
        """
        if not os.path.exists(self.output_file):
            raise FileNotFoundError(f"File {self.output_file} does not exist")
        
        with open(self.output_file, 'r', encoding='utf-8') as f:
            existing_content = f.read()
        
        with open(self.output_file, 'w', encoding='utf-8') as f:
            f.write(content + existing_content)

    def generate_combined_styles(self, sources_location: str, temp_folder: str):
        """
        Generate the combined styles file
        by merging all styles from the source location.
        """
        combined_content = ""
        
        # Get all style files from the sources location
        style_files = []
        for root, dirs, files in os.walk(sources_location):
            for file in files:
                if file.endswith('.css') or file.endswith('.scss') or file.endswith('.sass') or file.endswith('.less'):
                    style_files.append(os.path.join(root, file))
        
        # Sort files to maintain consistent order
        style_files.sort()
        
        # Combine all style files
        for style_file in style_files:
            with open(style_file, 'r', encoding='utf-8') as f:
                combined_content += f.read()
                combined_content += "\n"
        
        # Generate the combined file using the utility function
        generate_file(self.output_file, combined_content, temp_folder)