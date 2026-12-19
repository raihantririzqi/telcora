"""Verify the installed billing module and the Day 005 caller."""

import subprocess
import sys
from pathlib import Path

import pytest

from telcora.billing import calculate_total_charges


@pytest.mark.parametrize(
    ("months", "expected"),
    [(24, 3_600_000), (0, 0)],
)
def test_total_charges(months: int, expected: int) -> None:
    assert calculate_total_charges(150_000, months) == expected


def test_negative_duration() -> None:
    with pytest.raises(ValueError, match="Tenure in months cannot be negative"):
        calculate_total_charges(150_000, -1)


def test_installed_import_and_error_recovery(tmp_path: Path) -> None:
    exercise = (
        Path(__file__).resolve().parents[1] / "exercises" / "day_005_modules_imports_exceptions.py"
    )
    # Isolated mode excludes the script directory and ignores PYTHONPATH.
    result = subprocess.run(
        [sys.executable, "-I", str(exercise)],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
    )
    assert result.stdout.splitlines() == [
        "Total for 24 months: Rp3,600,000",
        "Invalid duration: Tenure in months cannot be negative.",
        "Total for 0 months: Rp0",
    ]
