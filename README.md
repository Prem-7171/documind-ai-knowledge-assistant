# DocuMind AI Knowledge Assistant

DocuMind is an AI-powered knowledge assistant that allows users to chat with their documents using Retrieval-Augmented Generation (RAG).

## Features

- Upload PDF documents
- AI-powered document search
- Semantic search using embeddings
- LLM-powered answers
- Support for OpenAI and local LLMs

## How It Works

DocuMind uses a Retrieval-Augmented Generation (RAG) approach to answer questions based on uploaded documents.

```text
Document
   ↓
Text Processing
   ↓
Embeddings
   ↓
FAISS Vector Store
   ↓
Semantic Retrieval
   ↓
Relevant Context
   ↓
LLM
   ↓
Generated Answer
```

## Tech Stack

- **Python**
- **LangChain**
- **FAISS**
- **OpenAI / Local LLM**
- **Streamlit**

## Project Structure

```text
documind-ai-knowledge-assistant/
│
├── data/
├── app.py
├── pdf_loader.py
├── text_chunker.py
├── vector_store.py
├── retriever.py
├── rag_pipeline.py
├── streamlit.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd documind-ai-knowledge-assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
streamlit run streamlit.py
```

## Example Use Case

1. Upload a PDF document.
2. Ask a question related to the document.
3. DocuMind performs semantic document search.
4. Relevant information is retrieved and provided to the LLM.
5. The LLM generates an answer based on the retrieved context.

## Future Improvements

- Improve retrieval accuracy
- Add support for multiple document formats
- Add conversation history
- Add source citations to generated answers
- Deploy the application for public access

## Author

**Prem Palkar**

AI & ML | Generative AI | Python | FastAPI

GitHub: [Prem-7171](https://github.com/Prem-7171)
```
