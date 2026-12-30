
import re
from rouge_score import rouge_scorer

# --------------------------------
# Two LLM responses
# --------------------------------

llm1_response = """
Artificial Intelligence helps machine learn from data.
"""

llm2_response = """
Artificial Intelligence helps computer learn from data.
"""


# --------------------------------
# Tokenization
# --------------------------------

def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


print("LLM 1 Tokens:", tokenize(llm1_response))
print("LLM 2 Tokens:", tokenize(llm2_response))


# --------------------------------
# ROUGE Calculation
# --------------------------------

scorer = rouge_scorer.RougeScorer(
    ["rouge1", "rouge2", "rougeL"],
    use_stemmer=False
)

# LLM1 is the reference
# LLM2 is the candidate

results = scorer.score(
    llm1_response,
    llm2_response
)


# --------------------------------
# Display Results
# --------------------------------

for metric, scores in results.items():

    print("\n----------------------------")
    print(metric.upper())
    print("----------------------------")

    print("Precision:", round(scores.precision, 4))
    print("Recall:", round(scores.recall, 4))
    print("F1 Score:", round(scores.fmeasure, 4))
