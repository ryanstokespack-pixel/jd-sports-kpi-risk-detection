import pandas as pd
import numpy as np

df = pd.read_csv("kpi_data.csv")

kpi_cols = ["void_rate", "return_rate", "basket_size", "gvoc", "mpos_util", "attachment_rate"]

for col in kpi_cols:
    mean = df[col].mean()
    std = df[col].std()
    df[f"{col}_z"] = (df[col] - mean) / std

df["risk_score"] = (
    df["void_rate_z"] * 0.28 +
    df["return_rate_z"] * 0.22 +
    (-df["basket_size_z"]) * 0.18 +
    (-df["gvoc_z"]) * 0.14 +
    (-df["mpos_util_z"]) * 0.11 +
    (-df["attachment_rate_z"]) * 0.07
)

threshold = df["risk_score"].mean() + 0.6 * df["risk_score"].std()
df["flagged"] = (df["risk_score"] > threshold).astype(int)

true_positives  = ((df["flagged"] == 1) & (df["is_anomaly"] == 1)).sum()
false_positives = ((df["flagged"] == 1) & (df["is_anomaly"] == 0)).sum()
false_negatives = ((df["flagged"] == 0) & (df["is_anomaly"] == 1)).sum()
true_negatives  = ((df["flagged"] == 0) & (df["is_anomaly"] == 0)).sum()

precision = true_positives / (true_positives + false_positives)
recall    = true_positives / (true_positives + false_negatives)
f1        = 2 * (precision * recall) / (precision + recall)

print(f"Flagged periods:  {df['flagged'].sum()}")
print(f"True anomalies:   {df['is_anomaly'].sum()}")
print(f"True positives:   {true_positives}")
print(f"False positives:  {false_positives}")
print(f"False negatives:  {false_negatives}")
print(f"Precision:        {precision:.2%}")
print(f"Recall:           {recall:.2%}")
print(f"F1 Score:         {f1:.2f}")

df.to_csv("kpi_scored.csv", index=False)
print("\nScored dataset saved to kpi_scored.csv")