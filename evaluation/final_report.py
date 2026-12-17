

import pandas as pd
from pathlib import Path

# Load fresh Top-5 evaluation results
results_file = Path("evaluation/top5_summary.csv")

if not results_file.exists():
    raise FileNotFoundError("top5_summary.csv not found. Run evaluate_top5.py first.")

df = pd.read_csv(results_file)

print("\n========== FINAL EVALUATION REPORT ==========")
print(df.to_string(index=False))

# Save report
report_file = Path("evaluation/final_evaluation_report.csv")
df.to_csv(report_file, index=False)

print("\nFinal evaluation report saved successfully!")
print("Location: evaluation/final_evaluation_report.csv")
