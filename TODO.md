---
this_file: TODO.md
---

# TODO

Test against the local host checkout before release with
`PYTHONPATH="$(cd ../../../src && pwd):$PWD/src" python -m pytest` in an environment with host metadata installed.

- [ ] CLI commands for directory scan, analysis and duplicate detection (Python API exists)
- [ ] Organise fonts into folders by family, style or weight
- [ ] Analysis reports (CSV, HTML)
- [ ] Predefined character sets for subsetting
