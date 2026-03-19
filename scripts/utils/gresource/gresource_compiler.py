import textwrap
from pathlib import Path

from scripts.utils.command_runner.command_runner import CommandRunner
from scripts.utils.gresource import raise_gresource_error
from scripts.utils.logger.logger import LoggerFactory


class GresourceCompiler:

    def __init__(self, source_folder: str, target_file: str, logger_factory:
        LoggerFactory, runner: CommandRunner):
        """Initialize the GresourceCompiler with source folder, target file, logger factory, and command runner."""
        self.source_folder = Path(source_folder)
        self.target_file = Path(target_file)
        self.logger_factory = logger_factory
        self.runner = runner
        self.logger = logger_factory.create_logger(self.__class__.__name__)

    def compile(self):
        """Compile the resources."""
        self.logger.info("Starting resource compilation")
        
        # Get files to include
        files = self._get_files_to_include()
        
        # Generate the XML
        xml_content = self._generate_gresource_xml(files)
        
        # Create the XML file
        xml_file = self._create_gresource_xml(xml_content)
        
        # Compile resources
        self._compile_resources(xml_file)
        
        self.logger.info("Resource compilation completed")

    def _create_gresource_xml(self, xml_content: str) -> Path:
        """Create the gresource XML file."""
        import tempfile
        
        xml_file = Path(tempfile.mktemp(suffix='.gresource.xml'))
        xml_file.write_text(xml_content)
        self.logger.debug(f"Created temporary XML file: {xml_file}")
        return xml_file

    def _generate_gresource_xml(self, files: list) -> str:
        """Generate the gresource XML content."""
        xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
        xml += '<gresources>\n'
        xml += '  <gresource prefix="/com/example/app">\n'
        
        for file_path in files:
            relative_path = file_path.relative_to(self.source_folder)
            xml += f'    <file>{relative_path}</file>\n'
        
        xml += '  </gresource>\n'
        xml += '</gresources>\n'
        
        self.logger.debug(f"Generated XML content with {len(files)} files")
        return xml

    def _get_files_to_include(self) -> list:
        """Get all files to include in the resources."""
        files = []
        for file_path in self.source_folder.rglob('*'):
            if file_path.is_file():
                files.append(file_path)
        self.logger.debug(f"Found {len(files)} files to include")
        return files

    def _compile_resources(self, xml_file: Path):
        """Compile the resources using glib-compile-resources."""
        self.logger.info(f"Compiling resources from {xml_file} to {self.target_file}")
        
        command = [
            'glib-compile-resources',
            '--target', str(self.target_file),
            '--sourcedir', str(self.source_folder),
            str(xml_file)
        ]
        
        self._try_compile_resources(command)

    def _try_compile_resources(self, command: list):
        """Try to compile resources with error handling."""
        try:
            self.runner.run(command)
        except Exception as e:
            self.logger.error(f"Failed to compile resources: {e}")
            raise_gresource_error(f"Failed to compile resources: {e}")
