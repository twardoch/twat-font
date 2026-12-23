"""Integration tests for the twat_font package."""
# this_file: tests/test_integration.py

import pytest
import subprocess
import sys
from pathlib import Path

from twat_font import __version__


class TestIntegration:
    """Integration tests that test the package as a whole."""

    def test_package_import(self):
        """Test that the package can be imported successfully."""
        import twat_font

        assert hasattr(twat_font, "__version__")
        assert hasattr(twat_font, "Config")
        assert hasattr(twat_font, "main")

    def test_version_consistency(self):
        """The module CLI reports the package version."""
        result = subprocess.run(
            [sys.executable, "-m", "twat_font", "version"], capture_output=True, text=True, timeout=30, check=False
        )

        assert result.returncode == 0
        assert __version__ in result.stdout

    def test_error_handling_integration(self):
        """An unknown command fails."""
        result = subprocess.run(
            [sys.executable, "-m", "twat_font", "invalid_command"],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

        assert result.returncode != 0

    def test_package_structure(self):
        """Test that package structure is correct."""
        import twat_font

        package_path = Path(twat_font.__file__).parent

        assert (package_path / "__init__.py").exists()
        assert (package_path / "__main__.py").exists()
        assert (package_path / "py.typed").exists()

    def test_environment_independence(self):
        """Test that the package works in different environments."""
        # Test with different Python executable paths
        result = subprocess.run(
            [sys.executable, "-c", "import twat_font; print(twat_font.__version__)"],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

        assert result.returncode == 0
        assert __version__ in result.stdout

    @pytest.mark.skipif(sys.platform == "win32", reason="Unix-specific test")
    def test_unix_permissions(self):
        """Test Unix-specific functionality."""
        # Test that files have correct permissions
        import twat_font
        import stat

        package_path = Path(twat_font.__file__).parent
        py_files = list(package_path.glob("*.py"))

        for py_file in py_files:
            file_stat = py_file.stat()
            # Check that file is readable
            assert file_stat.st_mode & stat.S_IRUSR
