

import pandas as pd
from pathlib import Path

from src.search_engine import SearchEngine


# Load test queries
df = pd.read_csv("evaluation/top1_results.csv")

engine = SearchEngine()

total_tests = len(df)
top1_pass = 0
top5_pass = 0

detailed_results = []
all_similarity_scores = []
top1_similarity_scores = []

print("\n========== TOP-5 EVALUATION ==========")

for index, row in df.iterrows():

    query = row["Query"]
    expected = row["Expected_Document"]

    results = engine.search_documents(query, top_k=5)

    retrieved_documents = [
        result["document_name"] for result in results
    ]

    similarity_scores = [
        round(result["similarity"], 2) for result in results
    ]

    top1_status = (
        len(retrieved_documents) > 0
        and retrieved_documents[0] == expected
    )

    top5_status = expected in retrieved_documents

    if top1_status:
        top1_pass += 1

    if top5_status:
        top5_pass += 1

    if results:
        top1_similarity = round(results[0]["similarity"], 2)
        top1_similarity_scores.append(top1_similarity)
    else:
        top1_similarity = None

    all_similarity_scores.extend(similarity_scores)

    print(f"\nTest {index + 1}: {query}")
    print("Expected:", expected)
    print("Retrieved Top 5:", retrieved_documents)
    print("Similarity Scores:", similarity_scores)
    print("Top-1:", "PASS" if top1_status else "FAIL")
    print("Top-5:", "PASS" if top5_status else "FAIL")

    detailed_results.append({
        "Test_No": index + 1,
        "Query": query,
        "Expected_Document": expected,
        "Retrieved_Top5": " | ".join(retrieved_documents),
        "Similarity_Scores": " | ".join(
            str(score) for score in similarity_scores
        ),
        "Top1_Similarity": top1_similarity,
        "Top1_Status": "PASS" if top1_status else "FAIL",
        "Top5_Status": "PASS" if top5_status else "FAIL"
    })


# Calculate evaluation metrics
top1_accuracy = (top1_pass / total_tests * 100) if total_tests else 0
top5_accuracy = (top5_pass / total_tests * 100) if total_tests else 0

average_top1_similarity = (
    sum(top1_similarity_scores) / len(top1_similarity_scores)
    if top1_similarity_scores else 0
)

average_retrieved_similarity = (
    sum(all_similarity_scores) / len(all_similarity_scores)
    if all_similarity_scores else 0
)


# Print final results
print("\n========== FINAL RESULTS ==========")
print("Total Tests:", total_tests)
print("Top-1 Passed:", top1_pass)
print("Top-5 Passed:", top5_pass)
print("Top-1 Accuracy:", round(top1_accuracy, 2), "%")
print("Top-5 Accuracy:", round(top5_accuracy, 2), "%")
print("Average Top-1 Similarity:",
      round(average_top1_similarity, 2), "%")
print("Average Retrieved Similarity:",
      round(average_retrieved_similarity, 2), "%")


# Save detailed query results
details_df = pd.DataFrame(detailed_results)

details_df.to_csv(
    "evaluation/detailed_results.csv",
    index=False
)

# Save evaluation summary
summary = pd.DataFrame({
    "Metric": [
        "Total Tests",
        "Top-1 Passed",
        "Top-5 Passed",
        "Top-1 Accuracy",
        "Top-5 Accuracy",
        "Average Top-1 Similarity",
        "Average Retrieved Similarity"
    ],
    "Value": [
        total_tests,
        top1_pass,
        top5_pass,
        round(top1_accuracy, 2),
        round(top5_accuracy, 2),
        round(average_top1_similarity, 2),
        round(average_retrieved_similarity, 2)
    ]
})

summary.to_csv(
    "evaluation/top5_summary.csv",
    index=False
)

# Save detailed results as the final evaluation report
details_df.to_csv(
    "evaluation/final_evaluation_report.csv",
    index=False
)

print("\nEvaluation files saved successfully!")
print("1. evaluation/top5_summary.csv")
print("2. evaluation/detailed_results.csv")
print("3. evaluation/final_evaluation_report.csv")
