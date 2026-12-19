"""Run the Day 004 examples and check that filtering respects input order."""

from copy import deepcopy
from pathlib import Path
from runpy import run_path


def test_subscription_exercises() -> None:
    exercise = Path(__file__).resolve().parents[1] / "exercises" / "day_004_control_flow.py"
    values = run_path(str(exercise))
    assert [customer["customer_id"] for customer in values["active_customers"]] == ["C001", "C003"]

    # Reverse the active records and use a different plan to catch filtering by plan.
    records = [
        {**values["customer_3"], "plan": "Premium"},
        values["customer_1"],
    ]
    original = deepcopy(records)
    assert values["count_subscriptions"](records) == (2, 0)
    assert values["select_active"](records) == original
    assert records == original
