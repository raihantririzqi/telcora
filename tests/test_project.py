"""Check that the installed distribution exposes the intended package."""

from importlib.metadata import version

import telcora


def test_installed_package_is_importable() -> None:
    """Catch broken source-layout packaging instead of modifying sys.path."""
    assert telcora.__name__ == "telcora"
    assert version("telcora") == "0.1.0"
