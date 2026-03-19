import os.path
from typing import Optional

from scripts import config
from scripts.install.colors_definer import ColorsDefiner
from scripts.types.installation_color import InstallationMode
from scripts.utils.alternatives_updater import AlternativesUpdater, PathString
from scripts.utils.command_runner.subprocess_command_runner import SubprocessCommandRunner
from scripts.utils.files_labeler import FilesLabelerFactoryImpl
from scripts.utils.global_theme.gdm import GDMTheme
from scripts.utils.global_theme.gdm_installer import GDMThemeInstaller
from scripts.utils.global_theme.gdm_preparer import GDMThemePreparer
from scripts.utils.global_theme.gdm_remover import GDMThemeRemover
from scripts.utils.global_theme.ubuntu_alternatives_updater import UbuntuGDMAlternativesUpdater
from scripts.utils.gresource.gresource import Gresource
from scripts.utils.logger.console import Console
from scripts.utils.logger.logger import LoggerFactory
from scripts.utils.theme.gnome_shell_theme_builder import GnomeShellThemeBuilder


class GDMThemeBuilder:
    """
    Builder class for creating GDMTheme instances with configurable components.

    This class follows the Builder pattern to create a GDMTheme with all necessary
    dependencies. Dependencies can be injected via the with_* methods or will be
    automatically resolved during build() if not provided.

    Example usage:
        builder = GMDThemeBuilder(colors_provider)
        theme = builder.with_mode("dark").with_filled(True).build()
    """

    def __init__(self, colors_provider: ColorsDefiner):
        """
        :param colors_provider: A provider for color definitions.
        """
        self._colors_provider = colors_provider
        self._mode: InstallationMode | None = None
        self._is_filled = True
        self._logger_factory: LoggerFactory | None = None
        self._gresource: Gresource | None = None
        self._ubuntu_gdm_alternatives_updater: UbuntuGDMAlternativesUpdater | None = None
        self._preparer: GDMThemePreparer | None = None
        self._installer: GDMThemeInstaller | None = None
        self._remover: GDMThemeRemover | None = None

    def with_mode(self, mode: (InstallationMode | None)) ->'GDMThemeBuilder':
        """Set the mode for the theme."""
        self._mode = mode
        return self

    def with_filled(self, is_filled=True) ->'GDMThemeBuilder':
        """Set the filled state for the theme."""
        self._is_filled = is_filled
        return self

    def with_logger_factory(self, logger_factory: LoggerFactory
        ) ->'GDMThemeBuilder':
        """Inject a logger factory for logging purposes."""
        self._logger_factory = logger_factory
        return self

    def with_gresource(self, gresource: Gresource) ->'GDMThemeBuilder':
        """Inject a gresource instance for managing gresource files."""
        self._gresource = gresource
        return self

    def with_ubuntu_gdm_alternatives_updater(self, alternatives_updater:
        UbuntuGDMAlternativesUpdater) ->'GDMThemeBuilder':
        """Inject an alternatives updater for managing GDM alternatives."""
        self._ubuntu_gdm_alternatives_updater = alternatives_updater
        return self

    def with_preparer(self, preparer: GDMThemePreparer) ->'GDMThemeBuilder':
        """Inject a preparer for preparing the theme."""
        self._preparer = preparer
        return self

    def with_installer(self, installer: GDMThemeInstaller) ->'GDMThemeBuilder':
        """Inject an installer for installing the theme."""
        self._installer = installer
        return self

    def with_remover(self, remover: GDMThemeRemover) ->'GDMThemeBuilder':
        """Inject a remover for removing the theme."""
        self._remover = remover
        return self

    def build(self) ->GDMTheme:
        """
        Build the GDMTheme object with the configured components.

        Automatically resolves any dependencies that haven't been explicitly
        provided through with_* methods. The order of resolution ensures
        that dependencies are created before they're needed.

        :return: A fully configured GDMTheme instance ready for use
        """
        # Resolve all dependencies in order
        self._resolve_logger_factory()
        self._resolve_gresource()
        self._resolve_ubuntu_gdm_alternatives_updater()
        self._resolve_preparer()
        self._resolve_installer()
        self._resolve_remover()

        # Create and return the GDMTheme with all resolved dependencies
        return GDMTheme(
            colors_provider=self._colors_provider,
            mode=self._mode,
            is_filled=self._is_filled,
            logger_factory=self._logger_factory,
            gresource=self._gresource,
            ubuntu_gdm_alternatives_updater=self._ubuntu_gdm_alternatives_updater,
            preparer=self._preparer,
            installer=self._installer,
            remover=self._remover
        )

    def _resolve_logger_factory(self):
        """Instantiate a default Console logger if not explicitly provided."""
        if self._logger_factory is None:
            self._logger_factory = Console()

    def _resolve_gresource(self):
        """
        Create a Gresource handler if not explicitly provided.
        Uses configuration values for file paths and destinations.
        """
        if self._gresource is None:
            self._gresource = Gresource(
                logger_factory=self._logger_factory,
                gnome_shell_theme_builder=None
            )

    def _resolve_ubuntu_gdm_alternatives_updater(self):
        """Create an UbuntuGDMAlternativesUpdater if not explicitly provided."""
        if self._ubuntu_gdm_alternatives_updater is None:
            self._ubuntu_gdm_alternatives_updater = UbuntuGDMAlternativesUpdater(
                logger_factory=self._logger_factory,
                alternatives_updater=None
            )

    def _resolve_preparer(self):
        """Create a GDMThemePreparer if not explicitly provided."""
        if self._preparer is None:
            self._preparer = GDMThemePreparer(
                colors_provider=self._colors_provider,
                logger_factory=self._logger_factory,
                gnome_shell_theme_builder=None
            )

    def _resolve_installer(self):
        """Create a GDMThemeInstaller if not explicitly provided."""
        if self._installer is None:
            self._installer = GDMThemeInstaller(
                colors_provider=self._colors_provider,
                logger_factory=self._logger_factory,
                gresource=self._gresource,
                ubuntu_gdm_alternatives_updater=self._ubuntu_gdm_alternatives_updater
            )

    def _resolve_remover(self):
        """Create a GDMThemeRemover if not explicitly provided."""
        if self._remover is None:
            self._remover = GDMThemeRemover(
                logger_factory=self._logger_factory,
                gresource=self._gresource,
                ubuntu_gdm_alternatives_updater=self._ubuntu_gdm_alternatives_updater
            )