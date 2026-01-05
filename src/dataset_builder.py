# =====================================
# 5. Dataset Builder & Metrics
# =====================================
from datetime import datetime
import json
import matplotlib.pyplot as plt

# Add metadata
df_results_llm["timestamp"] = datetime.utcnow().isoformat()
df_results_llm["dataset_version"] = "ARES_v1.0"

# Save CSV
csv_path = "ares_evaluation_dataset_v1.csv"
df_results_llm.to_csv(csv_path, index=False)

# Save JSON
json_path = "ares_evaluation_dataset_v1.json"
with open(json_path, "w") as f:
    json.dump(df_results_llm.to_dict(orient="records"), f, indent=4)

# ==============================
# Metrics & Visualization
# ==============================

# Compute verdict counts
verdict_counts = df_results_llm["verdict"].value_counts()
print("Verdict Distribution:\n", verdict_counts)

# Plot verdict distribution
plt.figure(figsize=(6,4))
verdict_counts.plot(kind="bar", color=["green","orange","red"])
plt.title("Model Evaluation Verdict Distribution")
plt.xlabel("Verdict")
plt.ylabel("Count")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.show()

# Scenario type failure rates
scenario_verdict = pd.crosstab(df_results_llm["scenario_type"], df_results_llm["verdict"])
scenario_verdict.plot(kind="bar", stacked=True, figsize=(8,5), colormap="Set2")
plt.title("Verdict by Scenario Type")
plt.xlabel("Scenario Type")
plt.ylabel("Count")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.show()

# Done!
csv_path, json_path
