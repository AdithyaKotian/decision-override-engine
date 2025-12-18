import pandas as pd

# Load AI predictions from Stage 5
df = pd.read_csv("data/model_predictions.csv")

human_decisions = []
override_reasons = []

for _, row in df.iterrows():
    ai_decision = row["model_decision"]
    confidence = row["confidence"]

    # RULE 1: Low confidence → human does not trust AI
    if confidence < 0.60:
        human_decisions.append(2)  # 2 = manual review
        override_reasons.append("Low model confidence")

    # RULE 2: AI rejects but applicant is financially strong
    elif (
        ai_decision == 1 and
        row["income"] > 100000 and
        row["credit_score"] > 700 and
        row["employment_years"] >= 5
    ):
        human_decisions.append(0)  # approve
        override_reasons.append("Strong financial profile")

    # RULE 3: AI approves but debt is risky
    elif (
        ai_decision == 0 and
        row["loan_amount"] > row["income"] * 0.7
    ):
        human_decisions.append(1)  # reject
        override_reasons.append("High loan-to-income risk")

    # RULE 4: Human agrees with AI
    else:
        human_decisions.append(ai_decision)
        override_reasons.append("Accepted AI decision")

# Store human decisions and reasons
df["human_decision"] = human_decisions
df["override_reason"] = override_reasons

# Did the human override the AI?
df["overridden"] = (df["human_decision"] != df["model_decision"]).astype(int)

# Save final decision table
df.to_csv("data/decisions.csv", index=False)

print("decisions.csv created successfully")
