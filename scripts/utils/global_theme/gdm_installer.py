from scripts.utils.global_theme.gdm_theme_prepare import GDMThemePrepare
from scripts.utils.global_theme.ubuntu_alternatives_updater import UbuntuGDMAlternativesUpdater
from scripts.utils.gresource.gresource import Gresource


class GDMThemeInstaller:
    """
    Handles the installation of GDM themes system-wide.

    This class manages:
    - Compiling prepared theme resources into a gresource file
    - Creating backups of original system files
    - Installing compiled themes via the alternatives system
    - Detecting if a theme is already installed
    """

    def __init__(self, gresource: Gresource, alternatives_updater:
        UbuntuGDMAlternativesUpdater):
        """
        :param gresource: Handler for gresource operations
        :param alternatives_updater: Handler for update-alternatives operations
        """
        self._gresource = gresource
        self._alternatives_updater = alternatives_updater
        self._backup_path = None
        self._compiled_path = None

    def is_installed(self) ->bool:
        """
        Check if the theme is installed
        by looking for the trigger in the gresource file.
        """
        return self._gresource.is_installed()

    def compile(self, themes: list[GDMThemePrepare], hue: int, color: str,
        sat: int=None):
        """
        Prepares themes for gresource and compiles them.
        :param themes: themes to be compiled
        :param hue: hue value for the theme
        :param color: the color name. in GDM will only be shown in logger
        :param sat: saturation value for the theme
        """
        self._generate_themes(themes, hue, color, sat)
        self._compiled_path = self._gresource.compile()

    def _generate_themes(self, themes: list[GDMThemePrepare], hue: int,
        color: str, sat: int=None):
        """Generate theme files for further compiling by gresource"""
        for theme in themes:
            theme.generate(hue, color, sat)

    def backup(self):
        """Backup the current gresource file."""
        self._backup_path = self._gresource.backup()

    def install(self):
        """
        Install the theme globally by moving the compiled gresource file to the destination.
        Also updates the alternatives for the gdm theme.
        """
        if self._compiled_path is None:
            raise RuntimeError("No compiled theme found. Call compile() first.")
        
        self._gresource.install(self._compiled_path)
        self._alternatives_updater.update(self._compiled_path)