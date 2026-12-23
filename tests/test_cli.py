# this_file: tests/test_cli.py
"""Exercise the Fire CLI via python -m twat_font."""

import subprocess
import sys


def _run_fire(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "twat_font", *args],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


def test_fire_help_exits_zero() -> None:
    """twat-font --help should exit 0 and print help text."""
    result = _run_fire("--help")
    assert result.returncode == 0, result.stderr
    help_text = result.stdout + result.stderr
    assert help_text, "Expected help text on stdout or stderr"
    assert "twat-font" in help_text or "COMMAND" in help_text


def test_fire_version_subcommand() -> None:
    """twat-font version should print a semver string."""
    result = _run_fire("version")
    assert result.returncode == 0, result.stderr
    out = result.stdout.strip()
    assert out, "Expected version string"
    parts = out.split(".")
    assert len(parts) >= 2, f"Unexpected version format: {out!r}"


def test_fire_info_help() -> None:
    """twat-font info --help should exit 0."""
    result = _run_fire("info", "--help")
    assert result.returncode == 0, result.stderr


def test_fire_convert_help() -> None:
    """twat-font convert --help should exit 0."""
    result = _run_fire("convert", "--help")
    assert result.returncode == 0, result.stderr


def test_fire_subset_help() -> None:
    """twat-font subset --help should exit 0."""
    result = _run_fire("subset", "--help")
    assert result.returncode == 0, result.stderr
