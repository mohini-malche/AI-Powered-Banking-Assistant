import streamlit as st
from sentence_transformers import SentenceTransformer
import chromadb
from ollama import chat


# Load model only once
@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


model = load_model()

# Connect ChromaDB
@st.cache_resource
def load_collection():
    client = chromadb.PersistentClient(path="./banking_db")
    return client.get_collection("neft_documents")

collection = load_collection()


# Page Title
st.title("🏦 Banking AI Assistant")

with st.sidebar:


    st.header("🏦 Banking Assistant")

    st.write("RAG Powered Banking Chatbot")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.write("Technologies Used:")
    st.write("✅ Streamlit")
    st.write("✅ ChromaDB")
    st.write("✅ Phi3")
    st.write("✅ RAG")

# Store Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Previous Messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat Input
question = st.chat_input("Ask your banking question")

if question:

    # Show User Message
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    # Create Embedding
    query_embedding = model.encode(question).tolist()

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    # Get Context
    context = "\n".join(results["documents"][0])

    # Prompt
    prompt = f"""
You are a Banking AI Assistant.

If the user says hello, hi, thanks or good morning,
reply normally.

For banking questions, answer using the context below.

Context:
{context}

Question:
{question}

Answer clearly and briefly.
"""

    # Call Phi3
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

    # Show Assistant Response
    with st.chat_message("assistant"):
        st.write(answer)

    # Save Assistant Response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )