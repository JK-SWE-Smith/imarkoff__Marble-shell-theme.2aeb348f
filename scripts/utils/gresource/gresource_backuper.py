import os
import shutil

from scripts.utils.gresource import GresourceBackupNotFoundError
from scripts.utils.logger.logger import LoggerFactory


class GresourceBackuperManager:
    def __init__(self, destination_file: str, logger_factory: LoggerFactory):
        self.destination_file = destination_file
        self._backup_file = f"{destination_file}.backup"
        self._backuper = GresourceBackuper(destination_file, self._backup_file, logger_factory)

    def has_trigger(self, trigger: str) -> bool:
        return self._backuper.has_trigger(trigger)

    def backup(self):
        self._backuper.backup()

    def restore(self):
        self._backuper.restore()

    def get_backup(self) -> str:
        return self._backuper.get_backup()


class GresourceBackuper:

    def __init__(self, destination_file: str, backup_file: str,
        logger_factory: LoggerFactory):
        self.destination_file = destination_file
        self.backup_file = backup_file
        self.logger_factory = logger_factory
        self._triggers = set()
        self._logger = logger_factory.create_logger(self.__class__.__name__)

    def has_trigger(self, trigger: str) -> bool:
        """TODO: Implement this function"""
        return trigger in self._triggers

    def get_backup(self) -> str:
        """TODO: Implement this function"""
        return self.backup_file

    def backup(self):
        """TODO: Implement this function"""
        if os.path.exists(self.destination_file):
            shutil.copy2(self.destination_file, self.backup_file)
            self._logger.info(f"Backed up {self.destination_file} to {self.backup_file}")
        else:
            self._logger.warning(f"Source file {self.destination_file} does not exist")

    def restore(self):
        """TODO: Implement this function"""
        if os.path.exists(self.backup_file):
            shutil.copy2(self.backup_file, self.destination_file)
            self._logger.info(f"Restored {self.destination_file} from {self.backup_file}")
        else:
            raise GresourceBackupNotFoundError(f"Backup file {self.backup_file} not found")
