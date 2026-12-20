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
