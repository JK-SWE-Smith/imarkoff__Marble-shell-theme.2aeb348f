import os
import shutil

from scripts.utils.logger.logger import LoggerFactory


class GresourceMover:

    def __init__(self, source_file: str, destination_file: str,
        logger_factory: LoggerFactory):
        """TODO: Implement this function"""
        self.source_file = source_file
        self.destination_file = destination_file
        self.logger_factory = logger_factory
        self.logger = logger_factory.get_logger(__name__)

    def move(self):
        """TODO: Implement this function"""
        destination_dir = os.path.dirname(self.destination_file)
        if destination_dir and not os.path.exists(destination_dir):
            os.makedirs(destination_dir, exist_ok=True)
        
        self.logger.info(f"Moving file from {self.source_file} to {self.destination_file}")
        shutil.move(self.source_file, self.destination_file)
        self.logger.info(f"Successfully moved file to {self.destination_file}")
