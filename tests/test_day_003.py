"""Run the Day 003 assertions and verify the collection examples."""

from pathlib import Path
from runpy import run_path


def test_collection_exercises() -> None:
    exercise = Path(__file__).resolve().parents[1] / "exercises" / "day_003_collections.py"
    values = run_path(str(exercise))

    assert values["customer_plan"] == ("C001", "Basic")
    assert values["plans"] == ["Basic", "Premium", "Basic"]
    assert values["unique_plans"] == {"Basic", "Premium"}

    original = values["customer_a"]
    assert values["customer_c"] is original
    assert original["plan"] == "Premium"
    assert values["customer_b"]["plan"] == "Basic"
    assert values["customer_d"] == original
    assert values["customer_d"] is not original
