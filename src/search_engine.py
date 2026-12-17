

from src.embedding import EmbeddingModel
from src.vector_store import VectorStore


class SearchEngine:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

        # Minimum similarity threshold
        self.similarity_threshold = 50.0

    def search_documents(self, query, top_k=5):

        if not isinstance(query, str) or not query.strip():
            return []

        # Convert user query into embedding
        query_embedding = self.embedding_model.generate_embedding(query)

        # Search similar documents in ChromaDB
        results = self.vector_store.search(
            query_embedding,
            top_k=top_k
        )

        search_results = []

        if results["documents"] and results["documents"][0]:

            for index, document in enumerate(results["documents"][0]):

                distance = results["distances"][0][index]

                # Convert cosine distance into similarity percentage
                similarity = max(0, (1 - distance) * 100)

                # Ignore results below threshold
                if similarity < self.similarity_threshold:
                    continue

                metadata = results["metadatas"][0][index]

                search_results.append({
                    "document": document,
                    "document_name": metadata["document_name"],
                    "category": metadata["category"],
                    "similarity": similarity
                })

        return search_results


if __name__ == "__main__":

    engine = SearchEngine()

    query = "What is Python used for?"

    results = engine.search_documents(query, top_k=5)

    print("\nSearch Query:", query)

    if not results:
        print("\nNo sufficiently relevant documents found.")

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("Document:", result["document_name"])
        print("Category:", result["category"])
        print("Similarity:", round(result["similarity"], 2), "%")
        print("Text:", result["document"])
