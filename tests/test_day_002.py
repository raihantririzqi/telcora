"""Run the Day 002 assertions and check the displayed billing example."""

from pathlib import Path
from runpy import run_path

import pytest


def test_billing_exercise(capsys: pytest.CaptureFixture[str]) -> None:
    exercise = Path(__file__).resolve().parents[1] / "exercises" / "day_002_values_functions.py"
    values = run_path(str(exercise))
    lines = capsys.readouterr().out.splitlines()

    assert "Alex <class 'str'>" in lines
    assert "24 <class 'int'>" in lines
    assert "Monthly Charge : Rp150,000" in lines
    assert values["monthly_charge"] == 150_000
    assert values["new_charge"] == 200_000
