"""Unit tests for diffchooser_app.py."""

from diffpy.diffchooser import __version__
from diffpy.diffchooser.diffchooser_app import main


def test_main_version(capsys):
    main(["--version"])
    actual = capsys.readouterr().out.strip()
    expected = f"diffpy.diffchooser {__version__}"
    assert actual == expected
