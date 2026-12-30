
def split_into_chunks(text, chunk_size=50, overlap=10):
    """
    Split text into chunks with overlapping words.

    chunk_size: Maximum words in each chunk.
    overlap: Number of words repeated between chunks.
    """

    words = text.split()

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size - 1")

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = words[start:end]

        chunks.append(" ".join(chunk))

        # Move forward while keeping overlapping words
        start += chunk_size - overlap

    return chunks


# Sample text
text = """
Artificial Intelligence is transforming industries.
It is widely used in healthcare, education, and finance.
Machine learning is a subset of artificial intelligence.
It enables computers to learn from data.
Deep learning uses neural networks to solve complex problems.
Natural language processing helps computers understand human language.
"""

# Generate chunks
chunks = split_into_chunks(
    text,
    chunk_size=20,
    overlap=4
)

# Display chunks
for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk)
