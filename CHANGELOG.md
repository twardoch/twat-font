---
this_file: CHANGELOG.md
---

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.0.1] - 2026-12-24

### Documentation

- The code is the same as in the previous version.
- The tests run on Windows as well as Linux and macOS.
- `AGENTS.md` describes the layout, rules, checks and release of this package.
- Finished and outdated entries are gone from the planning files.

## [3.0.0]

### Fixed

- `convert` and `subset` reject input aliases and require explicit overwrite permission for existing files.
- `info`, `convert` and `subset` check the input signature and selected output format before requiring Brotli.
- Restored help and version tests, corrected CI package paths and retired the binary build job.

### Removed

- The template `process_data` layer: `font_organizer.py`, the Click CLI in `cli.py`
  (`process`, `demo`, `config` commands), `LegacyConfig` and their tests.
- Unused dependencies `click`, `rich`, `pathlib` and `typing-extensions`; the broken
  `binary`, `fs` extras; `INSTALL.md`, `DEVELOPMENT.md` (copied from another project)
  and `WORK.md`.

### Changed

- Python 3.12 or newer is required.
- `CHANGELOG.md` history corrected (earlier entries came from `twat-video`).
- All entry points use the `twat>=3.0.0` launcher. Numeric-looking paths stay text.
  Help runs no command. Unknown, repeated and abbreviated options fail before dispatch.
  Use full names and `true` or `false` for explicit boolean values.
- `convert` and `subset` stage their output through the host before publishing it.
- `convert` and `subset` pick WOFF/WOFF2 from the output extension and refuse to replace
  an existing file without `--overwrite`; `save_config` needs `overwrite=True`.

### Added

- `woff2` extra.

## [v0.1.0] - 2025-06-01

### Added

- `src/twat_font/core/` sub-package with production-quality font management:
  - `Config` dataclass with `OrganizeConfig`, `ScanConfig`, and `SubsetConfig` sub-configs
  - `FontInfo` class for extracting metadata from TTF/OTF/WOFF/WOFF2 files
  - `FontManager` class for scanning, organising, and subsetting font collections
  - `FontMetadata` dataclass with `FontStyle` and `FontWeight` enums
  - Custom exceptions: `FontOrganizerError`, `FontNotFoundError`, `FontParseError`,
    `InvalidConfigError`
  - `load_config` / `save_config` helpers (YAML and JSON)
- Fire-based CLI entry point (`python -m twat_font`): `version`, `info`, `convert`, `subset`
  sub-commands via `fontTools`
- Click-based legacy CLI (`twat_font.cli`): `process`, `demo`, `config`, `version` commands
- `py.typed` marker — package is fully typed
- MkDocs + Material theme site (`mkdocs.yml`) with `mkdocstrings` API reference
- `pyproject.toml` with `hatchling` + `hatch-vcs` build system, `ruff`, `mypy`, and full
  test-extra dependency groups
- GitHub Actions CI (`push.yml`, `release.yml`)
- `twat.plugins` entry-point registration (`font = "twat_font"`)
- Comprehensive test suite: `test_cli.py`, `test_font_info.py`, `test_font_manager.py`,
  `test_font_organizer.py`, `test_integration.py`

## [v0.0.1] - 2025-02-15

### Added

- Initial project skeleton based on the standard `twat` plugin template
- Basic `font_organizer.py` module with placeholder `Config` dataclass and `process_data`
  function
- MIT Licence

[unreleased]: https://github.com/twardoch/twat_font/compare/v0.1.0...HEAD
[v0.0.1]: https://github.com/twardoch/twat_font/releases/tag/v0.0.1
[v0.1.0]: https://github.com/twardoch/twat_font/compare/v0.0.1...v0.1.0
