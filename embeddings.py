from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

embedding = model.encode("Artificial")

print(embedding)
print("Dimensions:", len(embedding))