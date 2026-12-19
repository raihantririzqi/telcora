"""Day 005: Import the fixed-rate billing calculation."""

from telcora.billing import calculate_total_charges


def show_total(monthly_charge: int, tenure_months: int) -> None:
    """Display a billing result."""
    total = calculate_total_charges(monthly_charge, tenure_months)
    print(f"Total for {tenure_months} months: Rp{total:,}")


if __name__ == "__main__":
    show_total(150_000, 24)
