from langchain_community.embeddings import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
model_name="sentence-transformers/all-MiniLM-L6-v2"
)

text = "Students must maintain 75% attendance."

embedding = embedding_model.embed_query(text)

print("Embedding Length:")
print(len(embedding))

print("\nFirst 20 Values:")
print(embedding[:20])
