from codesci.core.cpg import CodePropertyGraph
from codesci.parsers.base import BaseParser


class CppParser(BaseParser):
    """Parser for the C++ programming language."""

    def parse(self, source_code: str, file_path: str = "") -> CodePropertyGraph:
        """Parse C++ source code into a Code Property Graph."""
        cpg = CodePropertyGraph(language="cpp", file_path=file_path)
        # TODO: implement Tree-Sitter based parsing
        return cpg

    def parse_file(self, file_path: str) -> CodePropertyGraph:
        """Parse a C++ source file into a Code Property Graph."""
        with open(file_path, "r", encoding="utf-8") as f:
            source_code = f.read()
        return self.parse(source_code, file_path=file_path)
