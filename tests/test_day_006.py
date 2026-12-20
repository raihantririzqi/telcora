"""Check every subscription in the Day 006 broadcasting exercise."""

from pathlib import Path
from runpy import run_path

import numpy as np


def test_subscription_broadcasting() -> None:
    exercise = Path(__file__).resolve().parents[1] / "exercises" / "day_006_numpy_arrays.py"
    values = run_path(str(exercise))
    original = values["subscriptions"]
    adjusted = values["adjusted"]

    assert original.shape == adjusted.shape == (3, 2)
    assert original.dtype == np.int64
    assert values["factors"].shape == (2,)
    np.testing.assert_array_equal(original, [[150_000, 24], [200_000, 12], [100_000, 6]])
    np.testing.assert_allclose(adjusted, [[135_000, 48], [180_000, 24], [90_000, 12]])
