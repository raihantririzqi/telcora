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
