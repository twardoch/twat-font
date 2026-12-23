# this_file: tests/test_commands.py
"""The twat-font CLI commands, run on a tiny generated font."""

from __future__ import annotations

from pathlib import Path

import pytest
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, woff2

import twat_font
from twat_font import __main__ as cli

needs_brotli = pytest.mark.skipif(not woff2.haveBrotli, reason="brotli is not installed (woff2 extra)")


@pytest.fixture
def font_path(tmp_path: Path) -> Path:
    """Build a two-glyph TrueType font covering 'A' and 'B'."""
    names = [".notdef", "A", "B"]
    builder = FontBuilder(1000, isTTF=True)
    builder.setupGlyphOrder(names)
    builder.setupCharacterMap({65: "A", 66: "B"})
    empty = TTGlyphPen(None).glyph()
    builder.setupGlyf(dict.fromkeys(names, empty))
    builder.setupHorizontalMetrics(dict.fromkeys(names, (500, 0)))
    builder.setupHorizontalHeader(ascent=800, descent=-200)
    builder.setupNameTable({"familyName": "Tiny", "styleName": "Regular"})
    builder.setupOS2()
    builder.setupPost()
    path = tmp_path / "tiny.ttf"
    builder.save(path)
    return path


def test_info_when_font_exists_then_reports_family(font_path: Path) -> None:
    assert "Tiny" in str(cli._info(str(font_path)))


def test_convert_when_output_is_woff_then_writes_woff_and_back(font_path: Path, tmp_path: Path) -> None:
    web = cli._convert(str(font_path), str(tmp_path / "out.woff"))
    assert TTFont(web).flavor == "woff"

    plain = cli._convert(web, str(tmp_path / "back.ttf"))
    assert TTFont(plain).flavor is None


@needs_brotli
def test_convert_when_output_is_woff2_then_writes_woff2(font_path: Path, tmp_path: Path) -> None:
    assert TTFont(cli._convert(str(font_path), str(tmp_path / "out.woff2"))).flavor == "woff2"


def test_convert_when_brotli_is_missing_then_names_the_extra(
    font_path: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(woff2, "haveBrotli", False)

    with pytest.raises(RuntimeError, match=r"twat-font\[woff2\]"):
        cli._convert(str(font_path), str(tmp_path / "out.woff2"))


@pytest.mark.parametrize("command", [cli._convert, cli._subset])
def test_command_when_output_exists_then_refuses_without_overwrite(command, font_path: Path, tmp_path: Path) -> None:
    output = tmp_path / "out.ttf"
    output.write_bytes(b"keep me")

    with pytest.raises(FileExistsError):
        command(str(font_path), str(output))
    assert output.read_bytes() == b"keep me"

    command(str(font_path), str(output), overwrite=True)
    assert "glyf" in TTFont(output)


def test_subset_when_text_given_then_drops_other_characters(font_path: Path, tmp_path: Path) -> None:
    output = cli._subset(str(font_path), str(tmp_path / "a.woff"), text="A")
    font = TTFont(output)

    assert font.flavor == "woff"
    assert font.getBestCmap() == {65: "A"}


def test_main_when_called_by_the_twat_host_then_runs_the_cli(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("sys.argv", ["twat font", "version"])

    twat_font.main()

    assert twat_font.__version__ in capsys.readouterr().out


def test_save_config_when_file_exists_then_refuses_without_overwrite(tmp_path: Path) -> None:
    path = tmp_path / "config.yaml"
    twat_font.save_config(twat_font.Config(), path)

    with pytest.raises(twat_font.InvalidConfigError):
        twat_font.save_config(twat_font.Config(), path)
    twat_font.save_config(twat_font.Config(), path, overwrite=True)


def test_convert_when_path_looks_numeric_then_preserves_name(font_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(font_path.parent)
    monkeypatch.setattr("sys.argv", ["twat-font-convert", font_path.name, "2024_01", "--overwrite=false"])
    cli.cmd_convert()
    assert "glyf" in TTFont("2024_01")


@pytest.mark.parametrize("flag", ["--unknown", "--help", "--overwrite=yes", "-g=A"])
def test_plugin_when_help_or_invalid_option_then_no_write(
    flag: str, font_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    output = font_path.with_name("out.ttf")
    monkeypatch.setattr("sys.argv", ["twat font", "subset", str(font_path), str(output), "--text=A", flag])
    if flag == "--help":
        twat_font.main()
    else:
        with pytest.raises(SystemExit) as exc:
            twat_font.main()
        assert exc.value.code == 2
    assert not output.exists()


def test_convert_when_save_fails_then_preserves_output(font_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def fail_save(self: TTFont, path: str | Path) -> None:
        Path(path).write_bytes(b"partial")
        msg = "write failed"
        raise OSError(msg)

    monkeypatch.setattr(TTFont, "save", fail_save)
    output = font_path.with_name("out.ttf")
    output.write_bytes(b"original")
    with pytest.raises(OSError, match="write failed"):
        cli._convert(str(font_path), str(output), overwrite=True)
    assert output.read_bytes() == b"original"


@pytest.mark.parametrize("command", ["convert", "subset"])
@pytest.mark.parametrize("target", ["source", "hardlink", "symlink", "existing"])
def test_cli_when_overwrite_is_unsafe_then_preserves_files(
    command: str, target: str, font_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    output = font_path.with_name("out.ttf")
    flag = "--overwrite"
    if target == "source":
        output = font_path
    elif target == "hardlink":
        output.hardlink_to(font_path)
    elif target == "symlink":
        output.symlink_to(font_path)
    else:
        output.write_bytes(b"keep me")
        flag = "--overwrite=false"

    original = font_path.read_bytes()
    previous = output.read_bytes()
    monkeypatch.setattr("sys.argv", ["twat-font", command, str(font_path), str(output), flag])
    with pytest.raises(SystemExit) as exc:
        cli.main()
    assert exc.value.code == 1
    assert font_path.read_bytes() == original
    assert output.read_bytes() == previous


def test_info_when_brotli_is_missing_then_names_the_extra(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    font = tmp_path / "tiny.woff2"
    font.write_bytes(b"wOF2")
    monkeypatch.setattr(woff2, "haveBrotli", False)
    with pytest.raises(RuntimeError, match=r"twat-font\[woff2\]"):
        cli._info(str(font))


def test_woff_when_named_woff2_then_reads_without_brotli(font_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(woff2, "haveBrotli", False)
    web = cli._convert(str(font_path), str(font_path.with_suffix(".woff2")), flavor="woff")
    assert TTFont(web).flavor == "woff"
    assert "Tiny" in str(cli._info(web))
    cli._convert(web, str(font_path.with_name("back.ttf")))


@pytest.mark.parametrize("command", [cli._info, cli._convert, cli._subset])
def test_woff2_when_named_ttf_then_names_the_extra(command, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    font = tmp_path / "tiny.ttf"
    font.write_bytes(b"wOF2")
    monkeypatch.setattr(woff2, "haveBrotli", False)
    args = [] if command is cli._info else [str(tmp_path / "out.ttf")]
    with pytest.raises(RuntimeError, match=r"twat-font\[woff2\]"):
        command(str(font), *args)
