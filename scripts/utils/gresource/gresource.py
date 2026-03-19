import os

from scripts.utils.alternatives_updater import PathString
from scripts.utils.command_runner.command_runner import CommandRunner
from scripts.utils.gresource.gresource_backuper import GresourceBackuperManager
from scripts.utils.gresource.gresource_compiler import GresourceCompiler
from scripts.utils.gresource.gresource_extractor import GresourceExtractor
from scripts.utils.gresource.gresource_mover import GresourceMover
from scripts.utils.logger.logger import LoggerFactory


class Gresource:
    """Orchestrator for gresource files."""

    def __init__(self, gresource_file: str, temp_folder: PathString,
        destination: PathString, logger_factory: LoggerFactory, runner:
        CommandRunner):
        """
        :param gresource_file: The name of the gresource file to be processed.
        :param temp_folder: The temporary folder where resources will be extracted.
        :param destination: The destination folder where the compiled gresource file will be saved.
        """
        self.gresource_file = gresource_file
        self.temp_folder = temp_folder
        self.destination = destination
        self.logger_factory = logger_factory
        self.runner = runner

        # Initialize the various managers
        self.extractor = GresourceExtractor(gresource_file, temp_folder, logger_factory, runner)
        self.compiler = GresourceCompiler(temp_folder, destination, logger_factory, runner)
        self.mover = GresourceMover(gresource_file, destination, logger_factory, runner)
        self.backuper = GresourceBackuperManager(gresource_file, logger_factory, runner)

    def has_trigger(self, trigger: str) -> bool:
        """
        Check if the trigger is present in the gresource file.
        Used to detect if the theme is already installed.
        :param trigger: The trigger to check for.
        :return: True if the trigger is found, False otherwise.
        """
        return self.extractor.has_trigger(trigger)

    def use_backup_gresource(self):
        """Use the backup gresource file instead of the current one."""
        self.backuper.use_backup()

    def extract(self):
        """Extract resources from the gresource file to the temp folder."""
        self.extractor.extract()

    def compile(self):
        """Compile resources from the temp folder into a gresource file."""
        self.compiler.compile()

    def backup(self):
        """Backup the current gresource file."""
        self.backuper.backup()

    def restore(self):
        """Restore the gresource file from backup."""
        self.backuper.restore()

    def move(self):
        """Move the compiled gresource file to the destination."""
        self.mover.move()
