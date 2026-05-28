from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load embedding model

embedding_model = HuggingFaceEmbeddings(
model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load vector database

db = Chroma(
persist_directory="db",
embedding_function=embedding_model
)

# Get all stored data

data = db.get()

print("Stored Chunks:\n")

# Print all chunks

for i, doc in enumerate(data['documents']):

```
print(f"\nChunk {i+1}:")
print(doc)
print("-" * 50)
```

# Print total embeddings

print("\nEmbeddings Available:")
print(len(data['ids']))
