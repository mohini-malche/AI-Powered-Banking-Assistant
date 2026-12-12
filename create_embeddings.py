from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb

# Read PDF
reader = PdfReader("knowledge_base/neft_faq.pdf")

text = ""

for page in reader.pages:
    page_text = page.extract_text()
    if page_text:
        text += page_text

# Create chunks
chunk_size = 500

chunks = [
    text[i:i + chunk_size]
    for i in range(0, len(text), chunk_size)
]

print("Total Chunks:", len(chunks))

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# ChromaDB
client = chromadb.PersistentClient(path="./banking_db")

collection = client.get_or_create_collection(
    name="neft_documents"
)

# Store chunks
for i, chunk in enumerate(chunks):
    embedding = model.encode(chunk).tolist()

    collection.add(
        ids=[str(i)],
        embeddings=[embedding],
        documents=[chunk]
    )

print("Embeddings stored successfully!")