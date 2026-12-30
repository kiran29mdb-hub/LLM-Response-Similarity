
import math

# STEP 1: Define two LLM responses

reference = """
Artificial Intelligence helps machines learn from data
and solve complex problems.
"""

candidate = """
Artificial Intelligence helps machines learn.
"""


# STEP 2: Calculate word counts

reference_length = len(reference.split())
candidate_length = len(candidate.split())


# STEP 3: Get Euler's number

e = math.e


# STEP 4: Calculate Brevity Penalty

if candidate_length == 0:
    bp = 0.0

elif candidate_length > reference_length:
    bp = 1.0

else:
    exponent = 1 - (reference_length / candidate_length)

    bp = math.exp(exponent)


# STEP 5: Calculate penalty reduction

penalty_reduction = (1 - bp) * 100


# STEP 6: Display results

print("BLEU BREVITY PENALTY CALCULATION")
print("--------------------------------")

print("Euler's number (e):", e)

print("Reference length:", reference_length)
print("Candidate length:", candidate_length)

if candidate_length > 0 and candidate_length <= reference_length:
    print("Exponent:", round(exponent, 4))

print("Brevity Penalty:", round(bp, 4))

print("Penalty Reduction:", round(penalty_reduction, 2), "%")
