# this_file: src/twat_font/__init__.py
"""twat-font: Font organization and management."""

from .__version__ import __version__

from twat_font.core import (
    Config,
    FontInfo,
    FontManager,
    FontMetadata,
    FontStyle,
    FontWeight,
    FontOrganizerError,
    FontNotFoundError,
    FontParseError,
    InvalidConfigError,
    load_config,
    save_config,
)


def main() -> None:
    """Entry point for ``twat font``: run the same CLI as ``twat-font``."""
    from twat_font.__main__ import main as cli_main

    cli_main()


__all__ = [
    "Config",
    "FontInfo",
    "FontManager",
    "FontMetadata",
    "FontNotFoundError",
    "FontOrganizerError",
    "FontParseError",
    "FontStyle",
    "FontWeight",
    "InvalidConfigError",
    "__version__",
    "load_config",
    "main",
    "save_config",
]
