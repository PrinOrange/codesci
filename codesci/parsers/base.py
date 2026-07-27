from abc import ABC, abstractmethod

from codesci.core.cpg import CodePropertyGraph


class BaseParser(ABC):
    """Abstract base class for language-specific parsers."""

    @abstractmethod
    def parse(self, source_code: str, file_path: str = "") -> CodePropertyGraph:
        """Parse source code into a Code Property Graph.

        Args:
            source_code: The source code text to parse.
            file_path: Optional path to the source file (useful for diagnostics).

        Returns:
            A CodePropertyGraph instance.
        """
        ...

    @abstractmethod
    def parse_file(self, file_path: str) -> CodePropertyGraph:
        """Parse a source file into a Code Property Graph.

        Args:
            file_path: Path to the source file.

        Returns:
            A CodePropertyGraph instance.
        """
        ...
