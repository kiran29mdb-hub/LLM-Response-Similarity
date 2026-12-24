
import torch
from transformers import AutoTokenizer, AutoModel
from sklearn.metrics.pairwise import cosine_similarity

# STEP 1: Load BERT model
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
model = AutoModel.from_pretrained("bert-base-uncased")

# STEP 2: Define two LLM responses
text1 = "FastAPI is a Python framework used to build APIs."
text2 = "FastAPI is a modern framework used for creating APIs."

# STEP 3: Define generate_embeddings function
def generate_embeddings(text):

    inputs = tokenizer(text, return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs)

    embeddings = outputs.last_hidden_state[0]

    # Remove special tokens
    embeddings = embeddings[1:-1]

    return embeddings.numpy()


# STEP 4: Your original code starts here
response1 = generate_embeddings(text1)
response2 = generate_embeddings(text2)

matrix = cosine_similarity(response1, response2)

print("Matrix shape:", matrix.shape)

# Find maximum in every row
P = matrix.max(axis=1).mean()

# Find maximum in every column
R = matrix.max(axis=0).mean()

# Calculate final score
final_score = (P + R) / 2

print("P:", P)
print("R:", R)
print("Final similarity:", final_score)
