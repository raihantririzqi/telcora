"""Check that the installed distribution exposes the intended package."""

from importlib.metadata import version

import telcomind


def test_installed_package_is_importable() -> None:
    """Catch broken source-layout packaging instead of modifying sys.path."""
    assert telcomind.__name__ == "telcomind"
    assert version("telcomind") == "0.1.0"
