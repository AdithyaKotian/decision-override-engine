import pandas as pd
import matplotlib.pyplot as plt

# Load final decisions from Stage 6
df = pd.read_csv("data/decisions.csv")

# -------------------------------
# 1. Overall Override Rate
# -------------------------------
override_rate = df["overridden"].mean()
print(f"\nOverall Override Rate: {override_rate:.2f}")

# Plot override frequency
df["overridden"].value_counts().sort_index().plot(kind="bar")
plt.title("AI Override Frequency")
plt.xlabel("Overridden (0 = No, 1 = Yes)")
plt.ylabel("Number of Cases")
plt.tight_layout()
plt.savefig("outputs/override_rate.png")
plt.close()

# -------------------------------
# 2. Confidence vs Override
# -------------------------------
overridden = df[df["overridden"] == 1]
not_overridden = df[df["overridden"] == 0]

plt.scatter(
    not_overridden["confidence"],
    not_overridden["overridden"],
    alpha=0.4,
    label="AI Accepted"
)

plt.scatter(
    overridden["confidence"],
    overridden["overridden"],
    alpha=0.6,
    label="AI Overridden"
)

plt.title("AI Confidence vs Human Override")
plt.xlabel("AI Confidence")
plt.ylabel("Overridden (0 = No, 1 = Yes)")
plt.legend()
plt.tight_layout()
plt.savefig("outputs/confidence_vs_override.png")
plt.close()

# -------------------------------
# 3. Abstention Zone Analysis
# -------------------------------
confidence_bins = pd.cut(
    df["confidence"],
    bins=[0.0, 0.4, 0.6, 0.8, 1.0]
)

abstention_table = df.groupby(confidence_bins)["overridden"].mean()

print("\nOverride rate by confidence range:")
print(abstention_table)

print("\nAnalysis completed successfully")
