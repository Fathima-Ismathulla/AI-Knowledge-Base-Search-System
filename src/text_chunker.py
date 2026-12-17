

class TextChunker:

    def __init__(self, chunk_size=500, overlap=50):

        if chunk_size <= 0:
            raise ValueError("Chunk size must be greater than zero")

        if overlap < 0:
            raise ValueError("Overlap cannot be negative")

        if overlap >= chunk_size:
            raise ValueError("Overlap must be smaller than chunk size")

        self.chunk_size = chunk_size
        self.overlap = overlap

    def split_text(self, text):

        if not isinstance(text, str):
            raise TypeError("Input must be a string")

        words = text.split()

        if not words:
            return []

        chunks = []

        start = 0

        while start < len(words):

            end = start + self.chunk_size

            chunk_words = words[start:end]

            chunk = " ".join(chunk_words)

            if chunk:
                chunks.append(chunk)

            start += self.chunk_size - self.overlap

        return chunks


if __name__ == "__main__":

    chunker = TextChunker(
        chunk_size=50,
        overlap=10
    )

    sample_text = """
    Artificial Intelligence is a branch of computer science.
    Machine Learning is a part of Artificial Intelligence.
    Deep Learning uses neural networks to learn complex patterns.
    Natural Language Processing helps computers understand human language.
    """

    chunks = chunker.split_text(sample_text)

    print("Total Chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):

        print(f"\nChunk {index}:")
        print("Word Count:", len(chunk.split()))
        print(chunk)
