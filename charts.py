import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns

df = pd.read_csv("kpi_scored.csv")
df["week"] = pd.to_datetime(df["week"])

# --- CHART 1: Risk Score Over Time (all stores) ---
fig, ax = plt.subplots(figsize=(14, 5))
for store in df["store"].unique():
    store_df = df[df["store"] == store]
    ax.plot(store_df["week"], store_df["risk_score"], alpha=0.3, linewidth=0.8, color="steelblue")
ax.axhline(df["risk_score"].mean() + 0.6 * df["risk_score"].std(), color="red", linestyle="--", linewidth=1.5, label="Risk Threshold")
ax.set_title("Composite Risk Score Over Time — All Stores", fontsize=14, fontweight="bold")
ax.set_xlabel("Week")
ax.set_ylabel("Risk Score")
ax.legend()
plt.tight_layout()
plt.savefig("chart1_risk_over_time.png", dpi=150)
plt.close()
print("Chart 1 saved")

# --- CHART 2: Flagged vs Normal periods by store ---
store_summary = df.groupby("store").agg(
    total=("flagged", "count"),
    flagged=("flagged", "sum")
).reset_index()
store_summary["normal"] = store_summary["total"] - store_summary["flagged"]

fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(store_summary["store"], store_summary["normal"], label="Normal", color="steelblue")
ax.bar(store_summary["store"], store_summary["flagged"], bottom=store_summary["normal"], label="Flagged", color="crimson")
ax.set_title("Flagged vs Normal Weeks by Store", fontsize=14, fontweight="bold")
ax.set_xlabel("Store")
ax.set_ylabel("Number of Weeks")
ax.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("chart2_flags_by_store.png", dpi=150)
plt.close()
print("Chart 2 saved")

# --- CHART 3: KPI heatmap — average z-scores for flagged periods ---
flagged_df = df[df["flagged"] == 1]
z_cols = ["void_rate_z", "return_rate_z", "basket_size_z", "gvoc_z", "mpos_util_z", "attachment_rate_z"]
z_means = flagged_df[z_cols].mean().to_frame(name="Avg Z-Score (Flagged Periods)")
z_means.index = ["Void Rate", "Return Rate", "Basket Size", "GVOC", "MPOS Util", "Attachment Rate"]

fig, ax = plt.subplots(figsize=(8, 5))
sns.heatmap(z_means, annot=True, fmt=".2f", cmap="RdYlGn_r", center=0, ax=ax, linewidths=0.5)
ax.set_title("KPI Deviation in Flagged Periods\n(Z-Score vs Store Average)", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("chart3_kpi_heatmap.png", dpi=150)
plt.close()
print("Chart 3 saved")

# --- CHART 4: Precision / Recall summary bar ---
metrics = {"Precision": 0.6582, "Recall": 1.0, "F1 Score": 0.79}
fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar(metrics.keys(), metrics.values(), color=["steelblue", "seagreen", "darkorange"])
ax.set_ylim(0, 1.15)
ax.set_title("Model Performance Metrics", fontsize=13, fontweight="bold")
ax.set_ylabel("Score")
for bar, val in zip(bars, metrics.values()):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02, f"{val:.0%}", ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig("chart4_model_metrics.png", dpi=150)
plt.close()
print("Chart 4 saved")

print("\nAll charts saved to your project folder.")