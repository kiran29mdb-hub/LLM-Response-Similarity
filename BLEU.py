
import re
from collections import Counter

# ---------------------------------
# STEP 1: LLM responses
# ---------------------------------

llm1_response = """
Artificial Intelligence helps machines learn from data.
It enables computers to solve complex problems.
"""

llm2_response = """
Artificial Intelligence helps computers learn from data.
It enables machines to solve difficult problems.
"""


# ---------------------------------
# STEP 2: Tokenization
# ---------------------------------

def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


# ---------------------------------
# STEP 3: Generate N-grams
# ---------------------------------

def generate_ngrams(words, n):
    return [
        tuple(words[i:i+n])
        for i in range(len(words) - n + 1)
    ]


# ---------------------------------
# STEP 4: Calculate N-gram overlap
# ---------------------------------

def calculate_overlap(reference, candidate, n):

    reference_ngrams = generate_ngrams(reference, n)
    candidate_ngrams = generate_ngrams(candidate, n)

    reference_counts = Counter(reference_ngrams)
    candidate_counts = Counter(candidate_ngrams)

    # Count matching N-grams, with clipping
    matching = sum(
        min(count, reference_counts[ngram])
        for ngram, count in candidate_counts.items()
    )

    total = len(candidate_ngrams)

    if total == 0:
        return 0, 0, 0

    overlap_percentage = (matching / total) * 100

    return matching, total, overlap_percentage


# ---------------------------------
# STEP 5: Compare both responses
# ---------------------------------

reference_tokens = tokenize(llm1_response)
candidate_tokens = tokenize(llm2_response)

print("LLM RESPONSE OVERLAP COMPARISON")
print("--------------------------------")

for n in range(1, 5):

    matching, total, percentage = calculate_overlap(
        reference_tokens,
        candidate_tokens,
        n
    )

    print(f"\n{n}-gram overlap")

    print("Matching sequences:", matching)
    print("Total candidate sequences:", total)
    print(f"Overlap percentage: {percentage:.2f}%")
