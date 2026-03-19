import os
from abc import ABC, abstractmethod
from typing import Tuple, TypeAlias

LabeledFileGroup: TypeAlias = Tuple[str, str]


class FilesLabelerFactory(ABC):
    @abstractmethod
    def create(self, temp_folder: str, *files_to_update_references: str) -> 'FilesLabeler':
        pass


class FilesLabelerFactoryImpl(FilesLabelerFactory):
    def create(self, temp_folder: str, *files_to_update_references: str) -> 'FilesLabeler':
        return FilesLabeler(temp_folder, *files_to_update_references)


import os
from abc import ABC, abstractmethod
from typing import Tuple, TypeAlias

LabeledFileGroup: TypeAlias = Tuple[str, str]


class FilesLabelerFactory(ABC):
    @abstractmethod
    def create(self, temp_folder: str, *files_to_update_references: str) -> 'FilesLabeler':
        pass


class FilesLabelerFactoryImpl(FilesLabelerFactory):
    def create(self, temp_folder: str, *files_to_update_references: str) -> 'FilesLabeler':
        return FilesLabeler(temp_folder, *files_to_update_references)


class FilesLabeler:

    def __init__(self, directory: str, *files_to_update_references: str):
        """
        Initialize the working directory and files to change
        """
        self.directory = directory
        self.files_to_update_references = list(files_to_update_references)

    def append_label(self, label: str):
        """
        Append a label to all files in the directory
        and update references in the files
        """
        labeled_files = self._label_files(label)
        self._update_references(labeled_files)

    def _label_files(self, label: str) -> list[LabeledFileGroup]:
        """Label all files in the directory by appending the label before the extension"""
        labeled_files = []
        
        for filename in os.listdir(self.directory):
            filepath = os.path.join(self.directory, filename)
            if os.path.isfile(filepath):
                # Split filename into name and extension
                name, ext = os.path.splitext(filename)
                # Create new name with label inserted before extension
                new_name = f"{name}{label}{ext}"
                new_path = os.path.join(self.directory, new_name)
                # Rename the file
                os.rename(filepath, new_path)
                # Track the original and new names
                labeled_files.append((filename, new_name))
        
        return labeled_files

    def _update_references(self, labeled_files: list[LabeledFileGroup]):
        """Update references in the specified files"""
        for filename in self.files_to_update_references:
            filepath = os.path.join(self.directory, filename)
            if os.path.isfile(filepath):
                # Read the file content
                with open(filepath, 'r') as f:
                    content = f.read()
                
                # Update references in the content
                updated_content = self._update_references_in_file(content, labeled_files)
                
                # Write the updated content back
                with open(filepath, 'w') as f:
                    f.write(updated_content)

    @staticmethod
    def _update_references_in_file(file_content: str, labeled_files: list[
        LabeledFileGroup]) -> str:
        """Replace old file names with new labeled names in file content"""
        for old_name, new_name in labeled_files:
            file_content = file_content.replace(old_name, new_name)
        
        return file_content