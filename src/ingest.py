

import os
import hashlib

from src.document_processor import DocumentProcessor
from src.text_chunker import TextChunker
from src.embedding import EmbeddingModel
from src.vector_store import VectorStore


class DocumentIngestion:

    def __init__(self):

        self.processor = DocumentProcessor()

        self.chunker = TextChunker(
            chunk_size=500,
            overlap=50
        )

        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

    def process_document(self, file_path, category, original_filename=None):

        document_name = original_filename or os.path.basename(file_path)

        print(f"\nProcessing: {document_name}")

        # 1. Extract and clean text
        text = self.processor.extract_text(file_path)

        if not text.strip():
            print("No text found in document!")

            return {
                "status": "empty",
                "message": "No readable text found in document."
            }

        # 2. Generate document hash
        document_hash = hashlib.sha256(
            text.encode("utf-8")
        ).hexdigest()

        # 3. Check duplicate
        if self.vector_store.document_exists(document_hash):

            print("Duplicate Document Detected!")

            return {
                "status": "duplicate",
                "message": "This document is already stored in the knowledge base."
            }

        # 4. Split text into chunks
        chunks = self.chunker.split_text(text)

        if not chunks:
            return {
                "status": "empty",
                "message": "No valid text chunks generated."
            }

        print("Total Chunks:", len(chunks))

        # 5. Generate embeddings
        embeddings = self.embedding_model.model.encode(chunks)

        # 6. Prepare metadata
        metadatas = [
            {
                "document_name": document_name,
                "category": category,
                "chunk_index": index,
                "document_hash": document_hash
            }
            for index in range(len(chunks))
        ]

        # 7. Prepare IDs
        ids = [
            f"{document_name}_{index}"
            for index in range(len(chunks))
        ]

        # 8. Store in ChromaDB
        self.vector_store.add_documents(
            chunks,
            embeddings,
            metadatas,
            ids
        )

        print("Document Ingested Successfully!")

        return {
            "status": "success",
            "message": "Document ingested successfully."
        }


if __name__ == "__main__":

    print("Document Ingestion Module Ready!")
