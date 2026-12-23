# this_file: tests/test_cli.py
"""Exercise the CLI via python -m twat_font."""

import subprocess
import sys

import pytest


@pytest.mark.parametrize("args", ["--help", "info --help", "convert --help", "subset --help", "version"])
def test_module_cli(args: str) -> None:
    result = subprocess.run(
        [sys.executable, "-m", "twat_font", *args.split()],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    if "--help" in args:
        assert "twat-font" in result.stdout
    else:
        assert "." in result.stdout.strip()
