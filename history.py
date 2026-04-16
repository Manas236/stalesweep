import os
import time
import re

def _glob_to_regex(glob_pattern: str) -> str:
    """
    Converts a Unix shell-style wildcard pattern (glob) to a regular expression pattern.
    Supports '*' for zero or more characters and '?' for any single character.
    Note: This simple converter does not support character classes like '[seq]' or '[!seq]'.
    """
    # Escape all characters that have special meaning in regex.
    # This ensures that literal characters in the glob pattern (like '.', '+', etc.)
    # are treated as such in the resulting regular expression.
    regex_pattern = re.escape(glob_pattern)

    # Replace the escaped glob wildcards with their regex equivalents.
    # '\*' becomes '.*' (matches zero or more characters).
    regex_pattern = regex_pattern.replace(r'\*', '.*')
    # '\?' becomes '.' (matches any single character).
    regex_pattern = regex_pattern.replace(r'\?', '.')

    # Add anchors to ensure the regex matches the entire string.
    # This behaves similarly to how fnmatch typically works for simple patterns,
    # ensuring the whole filename must match the pattern.
    return '^' + regex_pattern + '$'

class FileInfo:
    """Represents information about a file that StaleSweep might process."""

    def __init__(self, filepath: str):
        """
        Initializes a FileInfo object.

        Args:
            filepath: The absolute path to the file.
        """
        if not os.path.isfile(filepath):
            raise ValueError(f"Provided path '{filepath}' is not a file.")

        self.filepath = os.path.abspath(filepath)
        self.filename = os.path.basename(filepath)
        self.directory = os.path.dirname(filepath)
        self.size = os.path.getsize(filepath)
        self.creation_time = os.path.getctime(filepath)
        self.modification_time = os.path.getmtime(filepath)
        self.access_time = os.path.getatime(filepath)

    def __repr__(self) -> str:
        """Provides a developer-friendly representation of the FileInfo object."""
        return (f"FileInfo(filepath='{self.filepath}', size={self.size}, "
                f"modified={time.ctime(self.modification_time)})")

    def __str__(self) -> str:
        """Provides a user-friendly string representation of the FileInfo object."""
        return (f"'{self.filepath}' "
                f"({self.size / (1024*1024):.2f} MB, "
                f"Modified: {time.ctime(self.modification_time)})")

    def is_older_than(self, days: int) -> bool:
        """
        Checks if the file was last modified more than a specified number of days ago.

        Args:
            days: The number of days to check against.

        Returns:
            True if the file is older than the specified duration, False otherwise.
        """
        cutoff_time = time.time() - (days * 24 * 60 * 60)
        return self.modification_time < cutoff_time

    def matches_extension(self, extensions: list[str]) -> bool:
        """
        Checks if the file's extension is present in a given list of extensions.
        The comparison is case-insensitive.

        Args:
            extensions: A list of file extensions (e.g., ['.tmp', '.log']).

        Returns:
            True if the file's extension matches any in the list, False otherwise.
        """
        if not extensions:
            return True  # If no extensions are specified, all files match by default

        _, ext = os.path.splitext(self.filename)
        return ext.lower() in [e.lower() for e in extensions]

    def is_within_size_range(self, min_size_bytes: int | None, max_size_bytes: int | None) -> bool:
        """
        Checks if the file's size falls within the specified minimum and maximum size.

        Args:
            min_size_bytes: The minimum file size in bytes. If None, no minimum is enforced.
            max_size_bytes: The maximum file size in bytes. If None, no maximum is enforced.

        Returns:
            True if the file size is within the range, False otherwise.
        """
        if min_size_bytes is not None and self.size < min_size_bytes:
            return False
        if max_size_bytes is not None and self.size > max_size_bytes:
            return False
        return True

    def matches_filename_pattern(self, patterns: list[str]) -> bool:
        """
        Checks if the file's name matches any of the provided filename patterns (glob-like).
        This implementation uses Python's `re` module for pattern matching, converting
        glob-style patterns ('*', '?') to regular expressions.

        Args:
            patterns: A list of filename patterns (e.g., ['*.temp*', 'log_*.old']).

        Returns:
            True if the filename matches any pattern, False otherwise.
        """
        if not patterns:
            return True  # If no patterns are specified, all files match by default

        for pattern in patterns:
            # Convert the glob pattern to a regular expression.
            regex_pattern = _glob_to_regex(pattern)
            # Use re.fullmatch to ensure the entire filename matches the regex pattern.
            if re.fullmatch(regex_pattern, self.filename):
                return True
        return False