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
