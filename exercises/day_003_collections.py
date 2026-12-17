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

# Exercise 02: Tuple
customer_plan = ("C001", "Basic")

print(customer_plan)
print(type(customer_plan))

print(customer_plan[0])
print(customer_plan[1])

customer_plan = (customer_1["customer_id"], customer_1["plan"])

customer_id, plan = customer_plan

print(customer_id)
print(plan)

# Exercise 03: Set
plans: list[str] = []

for customer in customers:
    plans.append(customer["plan"])

print(plans)

unique_plans = set(plans)

print(unique_plans)

print(len(unique_plans))

# Exercise 04: Identity vs Equality
customer_a = {"customer_id": "C001", "plan": "Basic"}

customer_b = {"customer_id": "C001", "plan": "Basic"}

print(customer_a == customer_b)
print(customer_a is customer_b)

customer_c = customer_a

print(customer_a == customer_c)
print(customer_a is customer_c)

customer_c["plan"] = "Premium"

print(customer_a)
print(customer_b)
print(customer_c)

customer_d = customer_a.copy()

print(customer_a == customer_d)
print(customer_a is customer_d)

# Exercise 05: Verification
plans_list = ["Basic", "Premium", "Ultra"]
plans_set = {"Basic", "Premium", "Ultra"}

print("Ultra" in plans_list)
print("Ultra" in plans_set)

print(hash("Basic"))
print(hash("Premium"))
print(hash("Ultra"))

print(hash("C001"))
print(hash(100_000))
print(hash(("C001", "Basic")))

assert len(customers) == 3
assert customers[0]["customer_id"] == "C001"

assert len(unique_plans) == 2
assert "Basic" in unique_plans
assert "Premium" in unique_plans

print("All tests passed!")
