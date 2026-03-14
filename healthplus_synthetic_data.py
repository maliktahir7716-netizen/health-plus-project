import pandas as pd
import random

# Create original dataset

data = {
    "Patient_Name": ["Ali", "Sara", "Ahmed", "Zara", "Usman"],
    "Age": [25, 30, 40, 22, 35],
    "Department": ["Cardiology", "Dermatology", "Orthopedics", "General", "Neurology"],
    "Treatment_Cost": [15000, 8000, 20000, 5000, 18000]
}

original_df = pd.DataFrame(data)

original_df.to_csv("healthplus_original_data.csv", index=False)

print("Original dataset created")

# Generate synthetic data

names = ["Hassan", "Ayesha", "Bilal", "Fatima", "Hamza", "Hira"]
departments = ["Cardiology", "Dermatology", "Orthopedics", "General", "Neurology"]

synthetic_data = []

for i in range(10):

    record = {
        "Patient_Name": random.choice(names),
        "Age": random.randint(20,60),
        "Department": random.choice(departments),
        "Treatment_Cost": random.randint(4000,25000)
    }

    synthetic_data.append(record)

synthetic_df = pd.DataFrame(synthetic_data)

synthetic_df.to_csv("healthplus_synthetic_data.csv", index=False)

print("Synthetic dataset generated")