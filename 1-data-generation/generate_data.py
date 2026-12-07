
from faker import Faker
from pymongo import MongoClient
import random

fake = Faker("en_IN")

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017")
db = client["bank_loans"]
collection = db["loan_applications"]

# Sample data
cities = [
    "Lahore", "Karachi", "Islamabad", "Faisalabad",
    "Rawalpindi", "Multan", "Peshawar", "Sialkot"
]

loan_types = ["Personal", "Business", "Agriculture", "Home"]
statuses = ["Pending", "Approved", "Rejected"]

# Generate 80 customers
customers = []

for i in range(1, 3001):
    customer = {
        "customer_id": f"CUS{i:04d}",
        "customer": {
            "full_name": fake.name(),
            "father_name": fake.name_male(),
            "cnic": f"{i:05d}-{i:07d}-{random.randint(1, 9)}",
            "date_of_birth": fake.date_of_birth(
                minimum_age=21,
                maximum_age=65
            ).isoformat(),
            "phone_number": f"03{random.randint(0, 49):02d}-{random.randint(1000000, 9999999)}",
            "city": random.choice(cities)
        }
    }
    customers.append(customer)

# Generate 100 loan applications
applications = []

for i in range(1, 5001):
    customer = random.choice(customers)

    application = {
        "application_id": f"APP{i:06d}",
        "customer_id": customer["customer_id"],
        "customer": customer["customer"],
        "loan": {
            "loan_type": random.choice(loan_types),
            "requested_amount": random.choice([
                100000, 200000, 300000, 500000,
                750000, 1000000, 1500000, 2000000
            ])
        },
        "application_status": random.choice(statuses)
    }
    applications.append(application)

# Insert applications into MongoDB
collection.delete_many({})
collection.insert_many(applications)

print(f"Generated and inserted {len(applications)} applications.")
