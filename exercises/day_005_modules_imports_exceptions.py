"""Day 005: Import a calculation and handle invalid input at the call site."""

from telcora.billing import calculate_total_charges


def show_total(monthly_charge: int, tenure_months: int) -> None:
    """Display a billing result or explain why the duration is invalid."""
    try:
        total = calculate_total_charges(monthly_charge, tenure_months)
    except ValueError as error:
        print(f"Invalid duration: {error}")
    else:
        print(f"Total for {tenure_months} months: Rp{total:,}")


if __name__ == "__main__":
    show_total(150_000, 24)
    show_total(150_000, -1)
    show_total(150_000, 0)
