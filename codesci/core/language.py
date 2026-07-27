from enum import Enum


class Language(Enum):
    """Supported programming languages."""

    C = "c"
    CPP = "cpp"

    @classmethod
    def from_extension(cls, ext: str) -> "Language":
        """Resolve a language from a file extension."""
        mapping = {
            ".c": cls.C,
            ".h": cls.C,
            ".cpp": cls.CPP,
            ".cc": cls.CPP,
            ".cxx": cls.CPP,
            ".hpp": cls.CPP,
            ".hh": cls.CPP,
            ".hxx": cls.CPP,
        }
        if ext not in mapping:
            raise ValueError(f"Unsupported file extension: {ext}")
        return mapping[ext]
