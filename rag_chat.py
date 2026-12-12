from sentence_transformers import SentenceTransformer
import chromadb
from ollama import chat

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect ChromaDB
client = chromadb.PersistentClient(path="./banking_db")

collection = client.get_collection("neft_documents")

# Store conversation history
chat_history = []

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    # Create query embedding
    query_embedding = model.encode(question).tolist()

    # Search top chunks
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    # Combine retrieved chunks
    context = "\n".join(results["documents"][0])

    # Previous conversation
    history = "\n".join(chat_history)

    prompt = f"""
You are a Banking AI Assistant.

Previous Conversation:
{history}

Context:
{context}

Question:
{question}

Answer clearly and briefly using the context.
"""

    # Send to Phi3
    response = chat(
        model="phi3:mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response["message"]["content"]

    print("\nBot:")
    print(answer)

    # Save memory
    chat_history.append(f"User: {question}")
    chat_history.append(f"Bot: {answer}")