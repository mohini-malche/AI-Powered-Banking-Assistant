from sentence_transformers import SentenceTransformer
import chromadb

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect DB
client = chromadb.PersistentClient(path="./banking_db")

collection = client.get_collection("neft_documents")

# User Question
question = input("Ask a question: ")# Create embedding for question
query_embedding = model.encode(question).tolist()

# Search similar chunks
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

print("QUESTION:")
print(question)

print("\nTOP MATCHES:\n")

for docs in results["documents"]:
    for doc in docs:
        print(doc[:500])
        print("\n" + "="*50 + "\n")