import os.path

from scripts import config
from scripts.utils.alternatives_updater import AlternativesUpdater


class UbuntuGDMAlternativesUpdater:
    """
    Manages update-alternatives for Ubuntu GDM themes.

    This class handles:
    - Creating alternatives for GDM theme files
    - Setting installed theme as the active alternative
    - Removing theme alternatives during uninstallation
    """

    def __init__(self, alternatives_updater: AlternativesUpdater):
        """
        :param alternatives_updater: Handler for update-alternatives operations
        """
        self._alternatives_updater = alternatives_updater
        self._destination_dir = config.GDM_THEME_DESTINATION_DIR
        self._destination_file = config.GDM_THEME_DESTINATION_FILE

    def _update_gresource_paths(self):
        """Update the gresource paths for GDM theme."""
        gresource_paths = [
            os.path.join(self._destination_dir, self._destination_file),
            os.path.join(self._destination_dir, 'gresource', self._destination_file),
        ]
        for path in gresource_paths:
            if os.path.exists(path):
                self._alternatives_updater.update_gresource(path)

    def with_custom_destination(self, destination_dir: str,
        destination_file: str):
        """Set custom destination directory and file for the theme."""
        self._destination_dir = destination_dir
        self._destination_file = destination_file
        return self

    def install_and_set(self, priority: int=0):
        """
        Add theme as an alternative and set it as active.

        This creates a system alternative for the GDM theme and
        makes it the active selection with the specified priority.

        :param priority: Priority level for the alternative (higher wins in conflicts)
        """
        theme_path = os.path.join(self._destination_dir, self._destination_file)
        self._alternatives_updater.install(theme_path, priority)
        self._alternatives_updater.set(theme_path)
        self._update_gresource_paths()

    def remove(self):
        """
        Remove the theme alternative from the system.

        This removes the previously installed alternative, allowing
        the system to fall back to the default GDM theme.
        """
        theme_path = os.path.join(self._destination_dir, self._destination_file)
        self._alternatives_updater.remove(theme_path)
