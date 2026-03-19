import os

from scripts.utils.files_labeler import FilesLabelerFactory
from scripts.utils.global_theme.gdm_theme_prepare import GDMThemePrepare
from scripts.utils.gresource.gresource import Gresource
from scripts.utils.logger.logger import LoggerFactory
from scripts.utils.theme.gnome_shell_theme_builder import GnomeShellThemeBuilder


class GDMThemePreparer:
    """
    GDM theme preparation module.

    This module contains classes responsible for extracting and processing
    GDM theme resources for later compilation and installation.

    The main class, GDMThemePreparer, orchestrates the extraction process
    and creates GDMThemePrepare objects representing processable themes.
    """

    def __init__(self, temp_folder: str, default_mode: (str | None),
        is_filled: bool, gresource: Gresource, theme_builder:
        GnomeShellThemeBuilder, logger_factory: LoggerFactory,
        files_labeler_factory: FilesLabelerFactory):
        """
        :param temp_folder: Temporary folder for extracted theme files
        :param default_mode: Default theme mode to use if not specified in CSS filename
        :param is_filled: Whether to generate filled (True) or dimmed (False) styles
        :param gresource: Gresource instance for managing gresource files
        :param theme_builder: Theme builder instance for creating themes
        :param logger_factory: Logger factory for logging messages
        :param files_labeler_factory: Factory for creating FilesLabeler instances
        """
        self._temp_folder = temp_folder
        self._default_mode = default_mode
        self._is_filled = is_filled
        self._gresource = gresource
        self._theme_builder = theme_builder
        self._logger_factory = logger_factory
        self._files_labeler_factory = files_labeler_factory
        self._use_backup = False

    def use_backup_as_source(self):
        """Use backup gresource file for extraction"""
        self._use_backup = True

    def prepare(self) ->list[GDMThemePrepare]:
        """
        Extract and prepare GDM themes for processing.
        :return: List of prepared theme objects ready for compilation
        """
        return self._find_themes()

    def _find_themes(self) ->list[GDMThemePrepare]:
        """TODO: Implement this function"""
        themes = []
        
        # Get the list of theme files from gresource
        theme_files = self._gresource.list_theme_files()
        
        for file_name in theme_files:
            # Determine the mode from filename or use default
            mode = self._default_mode
            if mode is None:
                # Try to extract mode from filename
                if 'filled' in file_name.lower():
                    mode = 'filled'
                elif 'dimmed' in file_name.lower():
                    mode = 'dimmed'
                else:
                    mode = 'filled' if self._is_filled else 'dimmed'
            
            # Setup the theme builder for this file
            self._setup_theme_builder(file_name, mode)
            
            # Create the theme object
            theme = self._create_theme(file_name)
            themes.append(theme)
        
        return themes

    def _create_theme(self, file_name: str) ->GDMThemePrepare:
        """Helper to create and prepare a theme"""
        logger = self._logger_factory.create_logger(__name__)
        files_labeler = self._files_labeler_factory.create_files_labeler()
        
        theme = GDMThemePrepare(
            temp_folder=self._temp_folder,
            file_name=file_name,
            gresource=self._gresource,
            theme_builder=self._theme_builder,
            files_labeler=files_labeler,
            logger=logger
        )
        
        return theme

    def _setup_theme_builder(self, file_name: str, mode: str):
        """TODO: Implement this function"""
        self._theme_builder.set_file_name(file_name)
        self._theme_builder.set_mode(mode)
        self._theme_builder.set_is_filled(self._is_filled)