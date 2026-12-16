# Exercise 01: Variables and Data Types
customer_id: str = "TC-001"
customer_name: str = "Alex"
tenure_months: int = 24
monthly_charge: int = 150_000
discount_rate: float = 0.10
is_active: bool = True

print(customer_id, type(customer_id))
print(monthly_charge, type(monthly_charge))
print(discount_rate, type(discount_rate))
print(is_active, type(is_active))

# Exercise 02: String Formatting
print(f"Customer ID    : {customer_id}")
print(f"Customer Name  : {customer_name}")
print(f"Tenure Months  : {tenure_months} Months")
print(f"Monthly Charge : Rp.{monthly_charge}")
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
