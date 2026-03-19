class GresourceBackupNotFoundError(FileNotFoundError):
    def __init__(self, location: str = None):
        if location:
            super().__init__(f"Gresource backup file not found: {location}")
        else:
            super().__init__("Gresource backup file not found.")


class MissingDependencyError(Exception):
    def __init__(self, dependency: str):
        super().__init__(f"Missing required dependency: {dependency}")
        self.dependency = dependency


def raise_gresource_error(tool: str, e: Exception):
    """Raise an appropriategresource error based on the exception type."""
    if isinstance(e, FileNotFoundError):
        raise GresourceBackupNotFoundError() from e
    elif isinstance(e, (ImportError, ModuleNotFoundError)):
        raise MissingDependencyError(tool) from e
    else:
        raise
