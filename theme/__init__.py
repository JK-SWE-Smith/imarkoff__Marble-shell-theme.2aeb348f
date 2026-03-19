import os


class SourceFolder:
    themes_folder = os.path.dirname(__file__)

    @property
    @property
    def gnome_shell(self):
        """TODO: Implement this function"""
        return os.path.join(self.themes_folder, 'gnome-shell')