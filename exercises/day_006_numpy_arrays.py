"""Day 006: Work with synthetic subscriptions in NumPy."""

import numpy as np

# Each row holds [monthly charge in rupiah, tenure in months].
rows = [
    [150_000, 24],
    [200_000, 12],
    [100_000, 6],
]

# Guided example: one customer is a vector with two elements.
first = np.array(rows[0], dtype=np.int64)
print("First customer:", first)
print("Shape:", first.shape)
print("Data type:", first.dtype)
print("Monthly charge:", first[0])
print("Months:", first[1])

# Exercise 01 — Creating NumPy Arrays
subscriptions = np.array(rows, dtype=np.int64)
print("Original:", subscriptions)
print("Shape:", subscriptions.shape)
print("Original dtype:", subscriptions.dtype)
print("Second customer's tenure:", subscriptions[1, 1])

# Exercise 02 — Broadcasting
factors = np.array([0.9, 2])

print("Factors:", factors)
print("Factors shape:", factors.shape)

# The two factors match the two columns, so NumPy applies them to each row.
adjusted = subscriptions * factors

with np.printoptions(suppress=True):
    print("Adjusted:", adjusted)
print("Adjusted dtype:", adjusted.dtype)

# Exercise 03 — Manual Calculation & Testing
# 150,000 × 0.9 = 135,000 rupiah and 24 × 2 = 48 months.
expected = np.array([135_000, 48])

actual = adjusted[0]

print("Expected:", expected)
with np.printoptions(suppress=True):
    print("Actual:", actual)

np.testing.assert_allclose(actual, expected)

assert adjusted.shape == subscriptions.shape

np.testing.assert_array_equal(
    subscriptions,
    np.array(rows, dtype=np.int64),
)

print("All tests passed!")
