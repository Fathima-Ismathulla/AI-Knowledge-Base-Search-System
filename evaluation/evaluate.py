

import pandas as pd

# Load evaluation results
df = pd.read_csv("evaluation/top1_results.csv")

# Calculate evaluation metrics
total_tests = len(df)
passed = (df["Status"] == "PASS").sum()
failed = (df["Status"] == "FAIL").sum()

accuracy = (passed / total_tests) * 100
average_similarity = df["Similarity"].mean()

# Display results
print("\n========== AI KNOWLEDGE BASE EVALUATION ==========")

print("Total Test Cases:", total_tests)
print("Passed:", passed)
print("Failed:", failed)

print("Top-1 Accuracy:", round(accuracy, 2), "%")
print("Average Similarity:", round(average_similarity, 2), "%")

print("\n========== EVALUATION COMPLETED ==========")

# Save summary
summary = pd.DataFrame({
    "Metric": [
        "Total Test Cases",
        "Passed",
        "Failed",
        "Top-1 Accuracy",
        "Average Similarity"
    ],
    "Value": [
        total_tests,
        passed,
        failed,
        round(accuracy, 2),
        round(average_similarity, 2)
    ]
})

summary.to_csv(
    "evaluation/evaluation_summary.csv",
    index=False
)

print("\nEvaluation summary saved successfully!")
