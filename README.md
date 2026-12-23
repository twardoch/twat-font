---
this_file: README.md
---

# twat-font

Inspect, convert and subset font files. A plugin for the
[twat](https://pypi.org/project/twat/) ecosystem, built on
[fontTools](https://github.com/fonttools/fonttools).

Requires Python 3.12 or newer.

## Installation

```bash
pip install twat-font             # TTF, OTF, WOFF
pip install "twat-font[woff2]"    # adds brotli for WOFF2
```

Both install the `twat` host (3.0.0 or newer).

## Command line

```bash
twat-font version
twat-font info font.ttf
twat-font convert font.ttf font.woff2
twat-font subset font.ttf small.woff --text "Hello"
twat-font subset font.ttf letters.ttf --unicodes 0041,0042
twat-font subset font.ttf glyphs.ttf --glyphs "A B C"
```

`twat font ...` and `python -m twat_font ...` run the same commands.
`twat-font-version`, `twat-font-info`, `twat-font-convert` and
`twat-font-subset` are standalone commands.
Use full option names such as `--text` and `--overwrite=false`.
Adding `--help` shows usage without running the command.

The output extension picks the web format: `.woff` and `.woff2` produce those
formats, anything else produces a plain sfnt. `convert` also takes `--flavor`.
An existing output file is never replaced unless you pass `--overwrite`.
The input font cannot be the output, even through a symbolic or hard link.

## Python API

Scanning, analysis and duplicate detection are available from Python only.

```python
from twat_font import FontInfo, FontManager

print(FontInfo("font.ttf").get_info_dict())

manager = FontManager()
fonts = manager.scan_directory("fonts", recursive=True)
report = manager.analyze_fonts(fonts)
duplicates = manager.find_duplicates(fonts)
system_fonts = manager.scan_system_fonts()
```

`load_config` and `save_config` read and write YAML or JSON settings;
`save_config` needs `overwrite=True` to replace a file.

## Development

```bash
uvx hatch test
uvx ruff check src tests
uvx ruff format --check src tests
```

## License

MIT, see [LICENSE](LICENSE).
