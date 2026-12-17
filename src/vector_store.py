

import chromadb


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="data/chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="knowledge_base_v4",
            metadata={"hnsw:space": "cosine"}
        )

        print("ChromaDB Connected Successfully!")

    def document_exists(self, document_hash):

        results = self.collection.get(
            where={"document_hash": document_hash},
            limit=1
        )

        return len(results["ids"]) > 0

    def add_documents(self, documents, embeddings, metadatas, ids):

        self.collection.upsert(
            documents=documents,
            embeddings=embeddings.tolist(),
            metadatas=metadatas,
            ids=ids
        )

        print("Documents Added Successfully!")

    def search(self, query_embedding, top_k=5):

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k
        )

        return results


if __name__ == "__main__":

    store = VectorStore()

    print("Vector Database Ready!")
    print("Duplicate Detection: Enabled")
