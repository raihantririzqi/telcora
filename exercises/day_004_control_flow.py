from typing import TypedDict


class Customer(TypedDict):
    customer_id: str
    plan: str
    monthly_charge: int
    is_active: bool


# Exercise 01 — Boolean

customer_1: Customer = {
    "customer_id": "C001",
    "plan": "Basic",
    "monthly_charge": 100_000,
    "is_active": True,
}

customer_2: Customer = {
    "customer_id": "C002",
    "plan": "Premium",
    "monthly_charge": 250_000,
    "is_active": False,
}

customer_3: Customer = {
    "customer_id": "C003",
    "plan": "Basic",
    "monthly_charge": 100_000,
    "is_active": True,
}

customers: list[Customer] = [
    customer_1,
    customer_2,
    customer_3,
]

print(customer_1["is_active"])
print(type(customer_1["is_active"]))

a = True
b = False

print(a and b)
print(a or b)
print(not a)

for customer in customers:
    print(f"{customer['customer_id']} - {customer['is_active']}")


# Exercise 02 — Control Flow

is_active = True

if is_active:
    print("Customer is active")
else:
    print("Customer is inactive")

for customer in customers:
    if customer["is_active"]:
        print("Active")
    else:
        print("Inactive")

count = 0
count += 1
count += 1

print(count)

active_count = 0
inactive_count = 0


def count_subscriptions(
    records: list[Customer],
) -> tuple[int, int]:

    active_count = 0
    inactive_count = 0

    for customer in records:
        if customer["is_active"]:
            active_count += 1
        else:
            inactive_count += 1

    return active_count, inactive_count


result = count_subscriptions(customers)
print(result)

active, inactive = count_subscriptions(customers)

print(active)
print(inactive)


# Exercise 03 — List comprehension
def select_active(records: list[Customer]) -> list[Customer]:
    """Return active subscriptions in input order."""
    return [customer for customer in records if customer["is_active"]]


active_customers = select_active(customers)
print("Active customers:", [customer["customer_id"] for customer in active_customers])
