"""Fixed-rate billing calculations for the Python exercises."""


def calculate_total_charges(monthly_charge: int, tenure_months: int) -> int:
    """Return total charges in rupiah."""
    return monthly_charge * tenure_months
