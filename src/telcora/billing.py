"""Fixed-rate billing calculations for the Python exercises."""


def calculate_total_charges(monthly_charge: int, tenure_months: int) -> int:
    """Return total charges in rupiah for a nonnegative number of months."""
    if tenure_months < 0:
        raise ValueError("Tenure in months cannot be negative.")
    return monthly_charge * tenure_months
