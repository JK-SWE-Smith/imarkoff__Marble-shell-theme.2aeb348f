import os

from scripts.types.installation_color import InstallationColor, InstallationMode
from scripts.utils import replace_keywords
from scripts.utils.theme.color_replacement_generator import ColorReplacementGenerator


class ThemeColorApplier:
    """Class to apply theme colors to files in a directory."""

    def __init__(self, color_replacement_generator: ColorReplacementGenerator):
        """Initialize the ThemeColorApplier with a color replacement generator."""
        self._color_replacement_generator = color_replacement_generator

    def apply(self, theme_color: InstallationColor, destination: str, mode:
        InstallationMode):
        """Apply theme colors to all files in the directory"""
        # Generate color replacements based on theme color and mode
        color_replacements = self._color_replacement_generator.generate(theme_color, mode)
        
        # Walk through all files in the destination directory
        for root, dirs, files in os.walk(destination):
            for file in files:
                file_path = os.path.join(root, file)
                # Apply color replacements to each file
                replace_keywords(file_path, color_replacements)
