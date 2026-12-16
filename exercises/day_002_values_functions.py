# Exercise 01: Variables and Data Types
customer_id: str = "TC-001"
customer_name: str = "Alex"
tenure_months: int = 24
monthly_charge: int = 150_000
discount_rate: float = 0.10
is_active: bool = True

print(customer_id, type(customer_id))
print(customer_name, type(customer_name))
print(tenure_months, type(tenure_months))
print(monthly_charge, type(monthly_charge))
print(discount_rate, type(discount_rate))
print(is_active, type(is_active))

# Exercise 02: String Formatting
print(f"Customer ID    : {customer_id}")
print(f"Customer Name  : {customer_name}")
print(f"Tenure Months  : {tenure_months} Months")
print(f"Monthly Charge : Rp{monthly_charge:,}")
print(f"Discount Rate  : {discount_rate * 100:.2f}%")
print(f"Is Active      : {is_active}")

# Exercise 03: Arithmetic Operations
total_charge = monthly_charge * tenure_months
annual_charges = monthly_charge * 12
discount_amount = monthly_charge * discount_rate
net_charges = monthly_charge - discount_amount
tenure_years = tenure_months / 12

print(total_charge)
print(annual_charges)
print(discount_amount)
print(net_charges)
print(tenure_years)


# Exercise 04: Calculate Total Charges
def calculate_total_charges(monthly_charge: int, tenure_months: int) -> int:
    total = monthly_charge * tenure_months
    return total


result = calculate_total_charges(150_000, 24)

print(result)


# Exercise 05 — Calculate Annual Charges
def calculate_annual_charges(monthly_charge: int) -> int:
    return monthly_charge * 12


print(calculate_annual_charges(100_000))


# Exercise 06: Calculate Discount
def calculate_discount(monthly_charge: int, discount_rate: float) -> float:
    return monthly_charge * discount_rate


print(calculate_discount(150_000, 0.10))


# Exercise 07: Calculate Net Charges
def calculate_net_charges(monthly_charge: int, discount_rate: float) -> float:
    discount = calculate_discount(monthly_charge, discount_rate)

    return monthly_charge - discount


print(calculate_net_charges(150_000, 0.10))


# Exercise 08: Convert Months to Years
def convert_months_to_years(tenure_months: int) -> float:
    return tenure_months / 12


print(convert_months_to_years(18))

# Exercise 09: Scope and Immutability
monthly_charge = 150_000


def change_charge(charge: int) -> int:
    charge = 200_000
    return charge


new_charge = change_charge(monthly_charge)

print(monthly_charge)
print(new_charge)

# Exercise 10: Pure Functions and Testing
assert calculate_total_charges(150_000, 24) == 3_600_000
assert calculate_total_charges(100_000, 12) == 1_200_000
assert calculate_total_charges(200_000, 0) == 0

assert calculate_annual_charges(150_000) == 1_800_000
assert calculate_annual_charges(100_000) == 1_200_000
assert calculate_annual_charges(0) == 0

assert calculate_discount(150_000, 0.10) == 15_000.0
assert calculate_discount(200_000, 0.25) == 50_000.0
assert calculate_discount(100_000, 0.0) == 0.0

assert calculate_net_charges(150_000, 0.10) == 135_000.0
assert calculate_net_charges(200_000, 0.25) == 150_000.0
assert calculate_net_charges(100_000, 1.0) == 0.0

assert convert_months_to_years(24) == 2.0
assert convert_months_to_years(18) == 1.5
assert convert_months_to_years(0) == 0.0

print("All tests passed!")
