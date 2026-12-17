

import os

documents = {
    "Python": [
        ("python_variables", "Python Variables", "Variables store data values in Python. Python supports integers, floats, strings, and boolean values. Variables are created when values are assigned using the equals operator."),
        ("python_datatypes", "Python Data Types", "Python has built-in data types including int, float, str, bool, list, tuple, set, and dictionary. Each data type stores and manages information differently."),
        ("python_functions", "Python Functions", "Functions are reusable blocks of Python code. Functions are defined using the def keyword. They can accept parameters and return results."),
        ("python_loops", "Python Loops", "Python supports for loops and while loops. Loops execute a block of code repeatedly. The break and continue statements control loop execution."),
        ("python_conditions", "Python Conditional Statements", "Conditional statements control program flow. Python uses if, elif, and else to execute code based on conditions.")
    ],
    "AI_ML": [
        ("ai_basics", "Artificial Intelligence Basics", "Artificial Intelligence enables machines to perform tasks that normally require human intelligence. AI applications include speech recognition, image processing, and decision making."),
        ("ml_supervised", "Supervised Learning", "Supervised learning trains machine learning models using labeled datasets. Classification and regression are common supervised learning tasks."),
        ("ml_unsupervised", "Unsupervised Learning", "Unsupervised learning discovers hidden patterns in unlabeled datasets. Clustering and dimensionality reduction are common techniques."),
        ("ml_overfitting", "Machine Learning Overfitting", "Overfitting occurs when a machine learning model learns training data too closely and performs poorly on unseen data. Regularization and validation help reduce overfitting."),
        ("ml_evaluation", "Model Evaluation", "Model evaluation measures machine learning performance. Accuracy, precision, recall, F1 score, and confusion matrices are common evaluation methods.")
    ],
    "NumPy": [
        ("numpy_arrays", "NumPy Arrays", "NumPy arrays are multidimensional data structures used for numerical computing. They support efficient mathematical operations."),
        ("numpy_indexing", "NumPy Array Indexing", "NumPy indexing accesses individual elements of arrays. Slicing selects portions of arrays using start, stop, and step values."),
        ("numpy_statistics", "NumPy Statistics", "NumPy provides statistical functions such as mean, median, standard deviation, minimum, and maximum."),
        ("numpy_reshape", "NumPy Reshape", "The NumPy reshape function changes the dimensions of an array without changing its data."),
        ("numpy_math", "NumPy Mathematical Operations", "NumPy supports addition, subtraction, multiplication, division, and other mathematical operations on arrays.")
    ],
    "Pandas": [
        ("pandas_dataframe", "Pandas DataFrame", "A Pandas DataFrame is a two-dimensional data structure with rows and columns. It is widely used for data analysis."),
        ("pandas_series", "Pandas Series", "A Pandas Series is a one-dimensional labeled array capable of storing different data types."),
        ("pandas_csv", "Reading CSV Files", "The pandas read_csv function loads comma-separated values files into a DataFrame."),
        ("pandas_missing", "Handling Missing Values", "Pandas provides isna, dropna, and fillna functions to identify, remove, and replace missing data."),
        ("pandas_groupby", "Pandas GroupBy", "The groupby function splits data into groups and performs calculations such as sum, mean, and count.")
    ],
    "Company_Policies": [
        ("policy_attendance", "Attendance Policy", "Employees should follow assigned working hours and maintain regular attendance. Absences should be communicated to managers."),
        ("policy_security", "Information Security Policy", "Employees must protect confidential company information and must not share sensitive data with unauthorized people."),
        ("policy_passwords", "Password Policy", "Employees should use strong passwords and never share their login credentials with other people."),
        ("policy_conduct", "Professional Conduct", "Employees should communicate respectfully, cooperate with colleagues, and maintain professional behavior."),
        ("policy_safety", "Workplace Safety", "Employees must follow workplace health and safety guidelines and report unsafe conditions.")
    ],
    "Training": [
        ("training_python", "Python Training", "Python training introduces programming fundamentals, variables, data types, functions, loops, and object-oriented programming."),
        ("training_ml", "Machine Learning Training", "Machine learning training introduces supervised learning, unsupervised learning, model training, and model evaluation."),
        ("training_data", "Data Analysis Training", "Data analysis training covers data cleaning, NumPy, Pandas, data visualization, and statistical analysis."),
        ("training_online", "Online Learning", "Online learning allows employees to develop technical skills through courses, tutorials, and practical exercises."),
        ("training_assessment", "Training Assessment", "Training assessment evaluates learning progress through assignments, quizzes, and practical projects.")
    ],
    "General": [
        ("data_science", "Data Science Basics", "Data Science combines statistics, programming, and domain knowledge to extract useful insights from data."),
        ("data_visualization", "Data Visualization", "Data visualization presents information through charts, graphs, and dashboards to make data easier to understand."),
        ("database_basics", "Database Basics", "A database stores and organizes information. SQL is commonly used to create, retrieve, update, and delete database records."),
        ("cloud_computing", "Cloud Computing", "Cloud computing provides computing resources such as storage, servers, and software through the internet.")
    ]
}

base_path = os.path.join("data", "documents")
os.makedirs(base_path, exist_ok=True)

count = 0

for category, topics in documents.items():
    for filename, title, content in topics:
        for version in range(1, 4):
            file_path = os.path.join(
                base_path,
                f"{filename}_{version}.txt"
            )

            with open(file_path, "w", encoding="utf-8") as file:
                file.write(f"{title}\n\n")
                file.write(f"Category: {category}\n\n")
                file.write(content)

            count += 1

print("Dataset generation completed!")
print("Total documents created:", count)
print("Location:", base_path)
