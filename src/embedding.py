
from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(self):
        print("Loading AI Embedding Model...")

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        print("Embedding Model Loaded Successfully!")

    def generate_embedding(self, text):
        embedding = self.model.encode(text)
        return embedding


if __name__ == "__main__":

    model = EmbeddingModel()

    sample_text = "Artificial Intelligence is changing the world."

    vector = model.generate_embedding(sample_text)

    print("\nOriginal Text:")
    print(sample_text)

    print("\nEmbedding Vector:")
    print(vector)

    print("\nVector Dimensions:")
    print(len(vector))