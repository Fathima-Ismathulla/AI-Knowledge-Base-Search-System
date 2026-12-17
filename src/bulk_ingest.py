
import os

from src.ingest import DocumentIngestion

documents_folder = os.path.join("data", "documents")

ingestion = DocumentIngestion()

processed = 0
failed = 0

def get_category(filename):

    name = filename.lower()

    if name.startswith("python_") or name == "python_basics.txt":
        return "Python"

    elif name.startswith(("ai_", "ml_")) or name == "machine_learning.txt":
        return "AI/ML"

    elif name.startswith("numpy_"):
        return "NumPy"

    elif name.startswith("pandas_"):
        return "Pandas"

    elif name.startswith("policy_") or name == "company_policies.txt":
        return "Company Policies"

    elif name.startswith("training_") or name == "training_information.txt":
        return "Training Information"

    else:
        return "General"


for filename in os.listdir(documents_folder):

    if filename.lower().endswith((".txt", ".pdf", ".docx")):

        file_path = os.path.join(documents_folder, filename)
        category = get_category(filename)

        try:
            print("\nProcessing:", filename)
            print("Category:", category)

            ingestion.process_document(
                file_path,
                category,
                filename
            )

            processed += 1

        except Exception as error:
            print("Failed:", filename)
            print("Error:", error)
            failed += 1

print("\n========== BULK UPLOAD SUMMARY ==========")
print("Successfully processed:", processed)
print("Failed:", failed)
print("Total files:", processed + failed)
