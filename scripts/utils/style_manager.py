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
            raise FileNotFoundError(f"The file {self.output_file} does not exist.")
        with open(self.output_file, 'a') as output:
            output.write('\n' + content)

    def prepend_content(self, content: str):
        """
        Prepend content to the output file.
        :raises FileNotFoundError: if the file does not exist.
        """
        with open(self.output_file, 'r') as output:
            main_content = output.read()
        with open(self.output_file, 'w') as output:
            output.write(content + '\n' + main_content)

    def generate_combined_styles(self, sources_location: str, temp_folder: str):
        """
        Generate the combined styles file
        by merging all styles from the source location.
        """
        if not os.path.exists(sources_location):
            raise FileNotFoundError(f"The sources location {sources_location} does not exist.")
    
        if not os.path.exists(temp_folder):
            os.makedirs(temp_folder)
    
        # Find all style files in sources_location
        style_extensions = ('.css', '.scss', '.less', '.sass')
        style_files = []
    
        for root, dirs, files in os.walk(sources_location):
            for file in files:
                if file.lower().endswith(style_extensions):
                    style_files.append(os.path.join(root, file))
    
        # Sort files to ensure consistent ordering
        style_files.sort()
    
        # Read and combine all style content
        combined_content = ""
        for style_file in style_files:
            with open(style_file, 'r', encoding='utf-8') as f:
                content = f.read()
                combined_content += content + '\n'
    
        # Write combined content to output file using generate_file utility
        generate_file(self.output_file, combined_content)