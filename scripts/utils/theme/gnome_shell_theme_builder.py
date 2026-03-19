import os.path

from scripts import config
from scripts.install.colors_definer import ColorsDefiner
from scripts.utils.color_converter.color_converter_impl import ColorConverterImpl
from scripts.utils.logger.console import Console
from scripts.utils.logger.logger import LoggerFactory
from scripts.utils.style_manager import StyleManager
from scripts.utils.theme.theme import Theme
from scripts.utils.theme.theme_color_applier import ThemeColorApplier
from scripts.utils.theme.color_replacement_generator import ColorReplacementGenerator
from scripts.utils.theme.theme_installer import ThemeInstaller
from scripts.utils.theme.theme_path_provider import ThemePathProvider
from scripts.utils.theme.theme_preparation import ThemePreparation
from scripts.utils.theme.theme_temp_manager import ThemeTempManager
from theme import SourceFolder


class GnomeShellThemeBuilder:
    """
    Builder for creating a Gnome Shell theme.

    Example:
        builder = GnomeShellThemeBuilder(colors_provider)
        theme = builder.with_mode("dark").filled().build()
        theme.prepare()
        theme.install(hue=200, name="MyTheme")
    """

    def __init__(self, colors_provider: ColorsDefiner):
        """Initialize the GnomeShellThemeBuilder with a colors provider."""
        self._colors_provider = colors_provider
        self._temp_folder = None
        self._theme_name = None
        self._mode = None
        self._filled = True
        self._logger_factory = None
        self._preparation = None
        self._installer = None
        self._style_manager = None
        self._color_converter = ColorConverterImpl()
        self._theme_path_provider = None
        self._theme_temp_manager = None

    def __update_paths(self):
        """Update derived paths when base folder or theme name changes"""
        if self._temp_folder and self._theme_name:
            self._theme_path_provider = ThemePathProvider(
                self._temp_folder, self._theme_name
            )
            self._theme_temp_manager = ThemeTempManager(
                self._theme_path_provider
            )

    def with_temp_folder(self, temp_folder: str):
        """Set the base temporary folder"""
        self._temp_folder = temp_folder
        self.__update_paths()
        return self

    def with_theme_name(self, theme_name: str):
        """Set the theme name"""
        self._theme_name = theme_name
        self.__update_paths()
        return self

    def with_mode(self, mode):
        """Set the theme mode (e.g., 'dark' or 'light')"""
        self._mode = mode
        return self

    def filled(self, filled=True):
        """Set whether the theme should be filled"""
        self._filled = filled
        return self

    def with_logger_factory(self, logger_factory: (LoggerFactory | None)):
        """Inject a logger factory for logging purposes."""
        self._logger_factory = logger_factory
        return self

    def with_preparation(self, preparation: (ThemePreparation | None)):
        """Inject a preparation instance for preparing the theme."""
        self._preparation = preparation
        return self

    def with_installer(self, installer: (ThemeInstaller | None)):
        """Inject an installer for installing the theme."""
        self._installer = installer
        return self

    def with_reset_dependencies(self):
        """Reset the dependencies for the theme preparation and installation."""
        self._preparation = None
        self._installer = None
        self._style_manager = None
        self._theme_path_provider = None
        self._theme_temp_manager = None
        return self

    def build(self) -> 'Theme':
        """
        Constructs and returns a Theme instance using the configured properties.

        This method resolves all necessary dependencies for the theme's preparation
        and installation. The returned Theme will have the mode and filled options set
        according to the builder's configuration.

        :return: Theme instance ready for preparation and installation
        """
        # Resolve dependencies
        preparation = self._resolve_preparation()
        installer = self._resolve_installer()

        # Create the theme with all dependencies
        theme = Theme(
            colors_provider=self._colors_provider,
            style_manager=self._style_manager,
            color_converter=self._color_converter,
            theme_preparation=preparation,
            theme_installer=installer,
            mode=self._mode,
            filled=self._filled
        )

        return theme

    def _resolve_preparation(self):
        """Resolve and return the preparation instance."""
        if self._preparation is not None:
            return self._preparation

        # Create default logger if not provided
        logger = None
        if self._logger_factory:
            logger = self._logger_factory.create_logger(Console)

        # Create style manager if not exists
        if self._style_manager is None:
            self._style_manager = StyleManager(
                colors_definer=self._colors_provider,
                color_converter=self._color_converter,
                logger=logger
            )

        # Create theme path provider if not exists
        if self._theme_path_provider is None:
            temp_folder = self._temp_folder or config.DEFAULT_TEMP_FOLDER
            theme_name = self._theme_name or config.DEFAULT_THEME_NAME
            self._theme_path_provider = ThemePathProvider(temp_folder, theme_name)

        # Create theme temp manager if not exists
        if self._theme_temp_manager is None:
            self._theme_temp_manager = ThemeTempManager(self._theme_path_provider)

        # Create color replacement generator
        color_replacement_generator = ColorReplacementGenerator(
            self._colors_provider, self._color_converter
        )

        # Create theme color applier
        theme_color_applier = ThemeColorApplier(
            self._style_manager, color_replacement_generator
        )

        # Create and return preparation
        self._preparation = ThemePreparation(
            source_folder=SourceFolder.GNOME_SHELL,
            theme_path_provider=self._theme_path_provider,
            theme_temp_manager=self._theme_temp_manager,
            theme_color_applier=theme_color_applier,
            logger=logger
        )

        return self._preparation

    def _resolve_installer(self):
        """Resolve and return the installer instance."""
        if self._installer is not None:
            return self._installer

        # Create default logger if not provided
        logger = None
        if self._logger_factory:
            logger = self._logger_factory.create_logger(Console)

        # Use existing theme path provider or create default
        if self._theme_path_provider is None:
            temp_folder = self._temp_folder or config.DEFAULT_TEMP_FOLDER
            theme_name = self._theme_name or config.DEFAULT_THEME_NAME
            self._theme_path_provider = ThemePathProvider(temp_folder, theme_name)

        # Create and return installer
        self._installer = ThemeInstaller(
            theme_path_provider=self._theme_path_provider,
            logger=logger
        )

        return self._installer