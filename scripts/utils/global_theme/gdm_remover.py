from scripts.utils.global_theme.ubuntu_alternatives_updater import UbuntuGDMAlternativesUpdater
from scripts.utils.gresource import GresourceBackupNotFoundError
from scripts.utils.gresource.gresource import Gresource
from scripts.utils.logger.console import Console, Color, Format
from scripts.utils.logger.logger import LoggerFactory


class GDMThemeRemover:
    """
    Responsible for safely removing installed GDM themes.

    This class handles:
    - Restoring original gresource files from backups
    - Removing theme alternatives from the system
    - Providing feedback about removal status
    """

    def __init__(self, gresource: Gresource, alternatives_updater:
        UbuntuGDMAlternativesUpdater, logger_factory: LoggerFactory):
        """
        :param gresource: Handler for gresource operations
        :param alternatives_updater: Handler for update-alternatives operations
        :param logger_factory: Factory for creating loggers
        """
        self.gresource = gresource
        self.alternatives_updater = alternatives_updater
        self.logger_factory = logger_factory
        self.remover_logger = GDMRemoverLogger(logger_factory)

    def remove(self):
        """Restores the gresource backup and removes the alternatives."""
        self.remover_logger.start_removing()
        try:
            self.gresource.restore_backup()
            self.alternatives_updater.remove()
            self.remover_logger.success_removing()
        except GresourceBackupNotFoundError:
            self.remover_logger.error_removing()

    def warn_not_installed(self):
        """Warns that the theme is not installed."""
        self.remover_logger.not_installed_warning()


class GDMRemoverLogger:

    def __init__(self, logger_factory: LoggerFactory):
        """Initialize the remover logger with a logger factory."""
        self.logger = logger_factory.create_logger(__name__)

    def start_removing(self):
        """Log that removal has started."""
        self.logger.info("Starting GDM theme removal...")

    def success_removing(self):
        """Log successful removal."""
        self.logger.success("GDM theme removed successfully.")

    def error_removing(self):
        """Log error during removal (backup not found)."""
        self.logger.error("Failed to remove GDM theme: backup not found.")

    def not_installed_warning(self):
        """Log warning that theme is not installed."""
        self.logger.warning("GDM theme is not installed.")