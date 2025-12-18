import numpy as np
import pandas as pd

# For reproducibility
np.random.seed(42)

# Number of loan applicants
n = 1000

# Create fake but realistic loan applicant data
data = pd.DataFrame({
    "income": np.random.randint(20000, 150000, n),          # yearly income
    "credit_score": np.random.randint(300, 850, n),         # credit score
    "loan_amount": np.random.randint(5000, 50000, n),       # loan requested
    "employment_years": np.random.randint(0, 20, n)         # job stability
})

# Create a hidden risk logic (this simulates real-world risk)
risk = (
    (data["credit_score"] < 600).astype(int) +
    (data["loan_amount"] > data["income"] * 0.6).astype(int)
)

# Final outcome: did the person actually default?
data["actual_default"] = (risk >= 1).astype(int)

# Save to CSV
data.to_csv("data/loan_data.csv", index=False)

print("loan_data.csv created successfully")
