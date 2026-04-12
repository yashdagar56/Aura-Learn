# Aura Learn - Interactive Study Engine

Aura Learn is a streamlined, high-performance web application that allows students to upload PDF notes and instantly interact with them using a context-aware AI tutor.

## Features
- **Neural Ingestion**: Fast extraction and vectorization of PDF documents.
- **RAG Pipeline**: Vectorizes notes using OpenAI embeddings and stores them using an in-memory FAISS database for lightning-fast knowledge retrieval.
- **Interactive UI**: A responsive, premium-grade frontend animated with native HTML5 Canvas.

## Tech Stack
- **Frontend**: HTML5, Vanilla CSS3, Vanilla Javascript
- **Backend**: Python FastAPI
- **Knowledge Processing**: PyMuPDF (fitz)
- **Intelligence**: OpenAI (gpt-3.5-turbo & text-embedding-3-small)
- **Vector Store**: FAISS (faiss-cpu)

## Installation & Running Locally

1. **Clone the repository**
2. **Install requirements:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Set up Environment Variables:**
   Create a `.env` file in the root directory and add your OpenAI API key:
   ```env
   OPENAI_API_KEY=sk-your-key-here
   ```
4. **Start the Engine:**
   Run the backend server using Uvicorn:
   ```bash
   uvicorn backend.main:app --host 127.0.0.1 --port 3501
   ```
5. Open your browser and navigate to `http://127.0.0.1:3501` to start studying!
