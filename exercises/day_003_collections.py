# Exercise 01: List and Dictionary
customer_1 = {"customer_id": "C001", "plan": "Basic", "monthly_charge": 100_000}

customer_2 = {"customer_id": "C002", "plan": "Premium", "monthly_charge": 250_000}

customer_3 = {"customer_id": "C003", "plan": "Basic", "monthly_charge": 100_000}

print(customer_1["customer_id"])
print(customer_1["plan"])
print(customer_1["monthly_charge"])

customers = [customer_1, customer_2, customer_3]


print(customers[0])
print(customers[0]["customer_id"])
print(customers[1]["plan"])

for customer in customers:
    print(customer["customer_id"])
