"""Core abstractions and interfaces for code analysis."""

from .language import Language
from .cpg import CodePropertyGraph

__all__ = ["Language", "CodePropertyGraph"]
