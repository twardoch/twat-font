# this_file: src/twat_font/__main__.py
"""Fire CLI entry point for twat-font."""

from __future__ import annotations

from pathlib import Path

import fire

_WEB_FLAVORS = {".woff": "woff", ".woff2": "woff2"}


def _version() -> str:
    """Print the installed twat-font version."""
    from twat_font.__version__ import __version__

    return __version__


def _info(font_path: str) -> dict:
    """Show metadata for the font file at FONT_PATH.

    Args:
        font_path: Path to a .ttf/.otf/.woff/.woff2 font file.
    """
    from twat_font.core.font_info import FontInfo

    info = FontInfo(Path(font_path).expanduser().resolve())
    return info.get_info_dict()


def _prepare(font_path: str, output: str, flavor: str | None, overwrite: bool) -> tuple[Path, Path, str | None]:
    """Resolve paths and the target flavor, refusing to clobber or to fail halfway.

    Returns:
        Source path, destination path and flavor (``None`` means plain sfnt).
    """
    from twat_font.core.font_info import require_brotli

    src = Path(font_path).expanduser().resolve()
    dst = Path(output).expanduser().resolve()
    if dst.exists():
        if src.samefile(dst):
            msg = f"{dst} is the input font"
            raise FileExistsError(msg)
        if overwrite is not True:
            msg = f"{dst} exists; pass --overwrite to replace it"
            raise FileExistsError(msg)
    flavor = flavor or _WEB_FLAVORS.get(dst.suffix.lower())
    if flavor == "woff2" or src.suffix.lower() == ".woff2":
        require_brotli()
    return src, dst, flavor


def _convert(
    font_path: str,
    output: str,
    *,
    flavor: str | None = None,
    overwrite: bool = False,
) -> str:
    """Convert a font file to another format using fontTools.

    Args:
        font_path: Path to the source font file.
        output: Destination path; a .woff or .woff2 extension selects that format.
        flavor: Optional woff/woff2 flavor override.
        overwrite: Replace OUTPUT if it already exists.
    """
    from fontTools.ttLib import TTFont

    src, dst, flavor = _prepare(font_path, output, flavor, overwrite)
    font = TTFont(src, recalcBBoxes=False)
    font.flavor = flavor
    font.save(str(dst))
    return str(dst)


def _subset(
    font_path: str,
    output: str,
    *,
    text: str = "",
    unicodes: str = "",
    glyphs: str = "",
    overwrite: bool = False,
) -> str:
    """Subset a font to the given characters/unicodes/glyphs via fontTools.

    Args:
        font_path: Path to the source font file.
        output: Destination path for the subsetted font.
        text: Characters to keep (e.g. "Hello world").
        unicodes: Comma-separated hex codepoints (e.g. "0041,0042").
        glyphs: Space-separated glyph names (e.g. "A B C").
        overwrite: Replace OUTPUT if it already exists.
    """
    from fontTools import subset as ft_subset

    src, dst, flavor = _prepare(font_path, output, None, overwrite)

    args = [str(src), f"--output-file={dst}"]
    if flavor:
        args.append(f"--flavor={flavor}")
    if text:
        args.append(f"--text={text}")
    if unicodes:
        args.append(f"--unicodes={unicodes}")
    if glyphs:
        args.append(f"--glyphs={glyphs}")

    ft_subset.main(args)
    return str(dst)


COMMANDS: dict[str, object] = {
    "version": _version,
    "info": _info,
    "convert": _convert,
    "subset": _subset,
}


def main() -> None:
    """twat-font: font inspection and transformation utilities."""
    fire.Fire(COMMANDS, name="twat-font")


def cmd_version() -> None:
    """twat-font version."""
    fire.Fire(_version, name="twat-font-version")


def cmd_info() -> None:
    """Show font metadata."""
    fire.Fire(_info, name="twat-font-info")


def cmd_convert() -> None:
    """Convert a font to another format."""
    fire.Fire(_convert, name="twat-font-convert")


def cmd_subset() -> None:
    """Subset a font to specific characters."""
    fire.Fire(_subset, name="twat-font-subset")


if __name__ == "__main__":
    main()
