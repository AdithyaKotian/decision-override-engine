import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Load data created in Stage 4
data = pd.read_csv("data/loan_data.csv")

# Features used by the AI
X = data[["income", "credit_score", "loan_amount", "employment_years"]]

# Target: did the user default or not
y = data["actual_default"]

# Split data into train and test (simulating unseen data)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Train a simple, explainable model
model = LogisticRegression()
model.fit(X_train, y_train)

# AI predictions
confidence = model.predict_proba(X_test)[:, 1]   # probability of default
model_decision = (confidence > 0.5).astype(int)  # 1 = reject, 0 = approve

# Store AI decisions
results = X_test.copy()
results["model_decision"] = model_decision
results["confidence"] = confidence

# Save AI output
results.to_csv("data/model_predictions.csv", index=False)

print("model_predictions.csv created successfully")
