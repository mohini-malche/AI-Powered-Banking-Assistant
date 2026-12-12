# AI-Powered Banking Assistant

An AI-powered Banking Assistant built using Retrieval-Augmented Generation (RAG) architecture. The application enables users to ask banking-related questions based on RBI documents and receive context-aware responses through a Streamlit-based chat interface.

## Features

- Banking document question answering
- Retrieval-Augmented Generation (RAG)
- ChromaDB vector database integration
- Semantic search using Sentence Transformers
- Phi3 integration through Ollama
- Streamlit web interface
- ChatGPT-style conversational UI
- Chat history management
- Clear chat functionality

## Technology Stack

- Python
- Streamlit
- ChromaDB
- Sentence Transformers
- Ollama
- Phi3
- PyPDF
- Retrieval-Augmented Generation (RAG)

## Project Architecture

RBI PDF Documents
⬇️
Document Chunking
⬇️
Embedding Generation
⬇️
ChromaDB Vector Storage
⬇️
Semantic Search
⬇️
Phi3 Large Language Model
⬇️
Banking Assistant Response

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

text
http://localhost:8501


## Sample Output

The repository includes a sample output file:

- Testcases.xlsx

## Future Enhancements

- Voice-enabled banking assistant
- Multi-language support
- Secure user authentication

## License

This project is licensed under the MIT License.
