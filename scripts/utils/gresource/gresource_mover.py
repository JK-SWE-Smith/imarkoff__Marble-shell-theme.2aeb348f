import os
import shutil

from scripts.utils.logger.logger import LoggerFactory


class GresourceMover:
    def __init__(self, source_file: str, destination_file: str, logger_factory: LoggerFactory):
        self.source_file = source_file
        self.destination_file = destination_file
        self.logger_factory = logger_factory

    def move(self):
        """TODO: Implement this function"""
        logger = self.logger_factory.create_logger()
        try:
            shutil.move(self.source_file, self.destination_file)
            logger.info(f"Moved {self.source_file} to {self.destination_file}")
        except Exception as e:
            logger.error(f"Failed to move {self.source_file} to {self.destination_file}: {e}")
            raise
