<<<<<<< HEAD
# AI Knowledge Base Search System

## 1. Project Overview

The AI Knowledge Base Search System is an AI-powered document search and question-answering application. It allows users to upload documents and retrieve relevant information using natural language questions.

The system combines semantic search, vector embeddings, ChromaDB and Google's Gemini API to retrieve relevant document content and generate context-based answers.

## 2. Project Objectives

- Build an AI-powered knowledge base.
- Upload PDF, DOCX and TXT documents.
- Extract and clean document text.
- Split documents into smaller overlapping chunks.
- Generate vector embeddings.
- Store embeddings and metadata in ChromaDB.
- Perform semantic search using natural language queries.
- Retrieve the Top-5 relevant document chunks.
- Generate context-based answers using Gemini API.
- Display source documents and similarity scores.
- Detect duplicate document uploads.
- Handle questions without relevant knowledge base information.

## 3. Technologies Used

| Technology            | Purpose                    |
| --------------------- | -------------------------- |
| Python                | Main programming language  |
| Sentence Transformers | Generate text embeddings   |
| all-MiniLM-L6-v2      | Embedding model            |
| ChromaDB              | Persistent vector database |
| Streamlit             | Web application interface  |
| Gemini API            | AI answer generation       |
| PyPDF                 | PDF text extraction        |
| python-docx           | DOCX text extraction       |
| Pandas                | Evaluation data processing |
| NumPy                 | Numerical operations       |

## 4. System Architecture

1. User uploads a document.
2. Document Processor extracts and cleans the text.
3. Text Chunker divides the extracted text into smaller chunks.
4. Sentence Transformer converts each chunk into a vector embedding.
5. ChromaDB stores document chunks, embeddings and metadata.
6. User enters a natural language question.
7. Search Engine generates an embedding for the question.
8. ChromaDB retrieves the Top-5 relevant chunks.
9. Search Engine filters results using a similarity threshold.
10. Gemini receives the retrieved context and question.
11. Gemini generates a context-based answer.
12. Streamlit displays the answer, sources and search results.

## 5. Main Features

- PDF, DOCX and TXT document upload.
- Automatic text extraction and cleaning.
- Text chunking with overlap.
- 384-dimensional text embeddings.
- Persistent ChromaDB vector storage.
- Cosine similarity-based semantic search.
- Top-5 relevant search results.
- Similarity threshold filtering.
- Gemini-powered answer generation.
- Source document identification.
- Duplicate document detection using SHA-256 hashing.
- Error handling for Gemini API operations.
- Out-of-scope question handling.
- Streamlit-based interactive interface.

## 6. Dataset

The project contains 109 documents.

Document categories include:

- Python
- Artificial Intelligence and Machine Learning
- NumPy
- Pandas
- Company Policies
- Training Information
- General Knowledge

## 7. Project Structure

```text
Complete AI Embedding Project/
│
├── data/
│   ├── documents/
│   └── chroma_db/
│
├── src/
│   ├── __init__.py
│   ├── embedding.py
│   ├── vector_store.py
│   ├── document_processor.py
│   ├── text_chunker.py
│   ├── ingest.py
│   ├── bulk_ingest.py
│   ├── search_engine.py
│   ├── rag.py
│   └── generate_dataset.py
│
├── evaluation/
│   ├── test_queries.txt
│   ├── top1_results.csv
│   ├── evaluation_summary.csv
│   ├── top5_summary.csv
│   ├── detailed_results.csv
│   ├── final_evaluation_report.csv
│   ├── evaluate.py
│   ├── evaluate_top5.py
│   └── final_report.py
│
├── screenshots/
│
├── main.py
├── test_gemini.py
├── list_models.py
├── README.md
├── .env
├── .gitignore
└── requirements.txt
```

## 8. Installation

### Step 1: Create Virtual Environment

```bash
python -m venv venv
```

### Step 2: Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Never share your actual API key or upload the `.env` file to a public repository.

## 9. Run the Application

Run the following command:

```bash
streamlit run main.py
```

Open the application in your browser:

http://localhost:8501

## 10. Evaluation Methodology

The system was evaluated using 20 predefined test queries covering different knowledge base categories.

The evaluation checks:

- Whether the expected document appears as the first result.
- Whether the expected document appears within the Top-5 results.
- Similarity scores of retrieved results.
- Overall Top-1 and Top-5 retrieval accuracy.

### Final Evaluation Results

| Evaluation Metric            | Result |
| ---------------------------- | -----: |
| Total Test Queries           |     20 |
| Top-1 Passed                 |     20 |
| Top-5 Passed                 |     20 |
| Top-1 Accuracy               |   100% |
| Top-5 Accuracy               |   100% |
| Average Top-1 Similarity     | 72.57% |
| Average Retrieved Similarity | 67.61% |

### Evaluation Files

The evaluation outputs are saved in the `evaluation/` folder:

- `top5_summary.csv` – Overall evaluation metrics.
- `detailed_results.csv` – Individual query results, retrieved documents, similarity scores and pass/fail status.
- `final_evaluation_report.csv` – Detailed final evaluation report.

**Note:** The reported accuracy is based on the prepared 20-query test dataset. Similarity scores are calculated from cosine distance and are not calibrated probabilities. These results do not guarantee the same accuracy for every possible user query.

## 11. Similarity Threshold and Out-of-Scope Testing

The search engine uses a configurable similarity threshold of 50% to filter retrieved results.

An unrelated question was tested:

**Question:**

What is quantum teleportation in space?

**Observed Result:**

"I could not find relevant information in the knowledge base."

**Source Documents:**

No source documents found.

This demonstrates that the system can reject queries when no retrieved document meets the configured similarity threshold.

The threshold is an experimental setting and may require further tuning with a larger and more diverse test dataset.

## 12. Data Processing and Reliability Improvements

The project includes additional improvements:

- Text cleaning to normalize extracted document content.
- Input validation in the text chunking module.
- Chunk overlap to preserve context between adjacent text sections.
- SHA-256-based duplicate document detection.
- ChromaDB persistent storage.
- Gemini API initialization and error handling.
- Temporary uploaded-file cleanup in the Streamlit application.

## 13. Screenshots

The `screenshots/` folder contains application screenshots demonstrating:

- Home page.
- Document upload.
- Semantic search results.
- Gemini-generated answers.

## 14. Future Enhancements

- Add more document formats.
- Implement user authentication and access control.
- Improve chunking and retrieval strategies.
- Add advanced metadata filtering.
- Expand the evaluation dataset.
- Introduce automated testing for API failures and edge cases.
- Improve answer quality and retrieval accuracy.
- Add support for local language queries.

## 15. Conclusion

The AI Knowledge Base Search System combines semantic search, vector databases and generative AI to provide a document-based question-answering solution.

It allows users to upload documents, search information using natural language and receive AI-generated answers based on retrieved document content.

The system also provides source references, similarity scores, duplicate document detection and out-of-scope query handling.

The evaluation results demonstrate successful Top-1 and Top-5 retrieval for all 20 prepared test queries.
=======
# AI-Knowledge-Base-Search-System
AI-powered knowledge base that allows users to search company/educational documents using semantic meaning rather than exact keywords.
 
Dataset

Create at least 100 documents covering:
Python,
AI/ML,
NumPy,
Pandas,
Company policies,
Training information.

Required Features:

1. Document Upload

Allow users to add documents.

2. Text Processing

Clean and split documents into meaningful chunks.

3. Embedding Generation

Convert every chunk into an embedding.

4. Vector Storage

Store:
Chunk,
Embedding,
Category,
Document Name.

5. Semantic Search

User enters a natural-language question.

6. Similarity Ranking

Return the Top 5 most relevant chunks.

7. Result Display

Show:

Query
↓
Top Result,
Similarity Score,
Source Document,
Relevant Text.

8. AI Answer ⭐

Use the retrieved information to generate an answer.

Example

User:
"What happens if I miss my training session?"

System:

Relevant Document:
Training Attendance Policy

Similarity:
0.89

Answer:
[Generated from the retrieved document]

Final Deliverables:

Python source code

Embedding generation module

Vector search module

Dataset

Search interface

Screenshots

README explaining the architecture

At least 20 test queries

Evaluation of Top-1 and Top-5 retrieval quality
>>>>>>> d74a4849eb906406e300797aa1c7e803d995a2ce
