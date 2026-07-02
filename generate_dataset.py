import os
import random
import pandas as pd
from faker import Faker

fake = Faker("en_IN")
random.seed(42)

os.makedirs("data", exist_ok=True)

customers = []
orders = []
payments = []

cities = ["Pune", "Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Nagpur", "Nashik"]
states = ["Maharashtra", "Maharashtra", "Delhi", "Karnataka", "Telangana", "Tamil Nadu", "Maharashtra", "Maharashtra"]

for i in range(1, 801):
    city = random.choice(cities)
    customers.append({
        "customer_id": i,
        "customer_name": fake.name(),
        "email": fake.email(),
        "city": city,
        "state": states[cities.index(city)],
        "signup_date": fake.date_between(start_date="-4y", end_date="-30d")
    })

for order_id in range(1, 4001):
    customer_id = random.randint(1, 800)
    order_amount = round(random.uniform(500, 75000), 2)
    order_date = fake.date_between(start_date="-24m", end_date="today")
    status = random.choices(
        ["Delivered", "Cancelled", "Returned"],
        weights=[82, 10, 8]
    )[0]

    orders.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "order_date": order_date,
        "order_amount": order_amount,
        "order_status": status
    })

    payments.append({
        "payment_id": order_id,
        "order_id": order_id,
        "payment_method": random.choice(["UPI", "Credit Card", "Debit Card", "Net Banking", "COD"]),
        "payment_status": "Paid" if status == "Delivered" else "Refunded",
        "payment_amount": order_amount if status == "Delivered" else 0
    })

pd.DataFrame(customers).to_csv("data/customers.csv", index=False)
pd.DataFrame(orders).to_csv("data/orders.csv", index=False)
pd.DataFrame(payments).to_csv("data/payments.csv", index=False)

print("Project 2 customer segmentation dataset generated successfully.")