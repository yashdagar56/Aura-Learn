# Aura Learn - Interactive Study Engine

Aura Learn is a modern, high-performance web application designed to help students learn faster. Upload your PDF notes and interact instantly with a context-aware AI tutor.

**[🚀 Try the Live UI Demo Here!](https://yashdagar56.github.io/Aura-Learn/)**

*(Note: The live demo showcases the frontend UI. For full AI and PDF ingestion capabilities, please run the project locally.)*

---

## 🌟 Key Features

- **Instant PDF Ingestion**: Fast extraction and vectorization of your study materials.
- **AI-Powered Chat**: Ask questions and get answers directly based on your uploaded documents.
- **RAG Pipeline**: Utilizes OpenAI embeddings and a fast, in-memory FAISS database for accurate knowledge retrieval.
- **Interactive UI**: A responsive, clean, and premium user interface with a dark/light mode toggle.

## 🛠️ Tech Stack

- **Frontend**: HTML5, CSS3, Vanilla JavaScript, Canvas Animations
- **Backend**: Python, FastAPI
- **Knowledge Processing**: PyMuPDF (`fitz`)
- **Intelligence**: OpenAI (`gpt-3.5-turbo` & `text-embedding-3-small`)
- **Vector Database**: FAISS (`faiss-cpu`)

---

## 🚀 Running Locally

To experience the full functionality of Aura Learn, follow these steps to run the backend engine on your machine.

### 1. Clone the repository
```bash
git clone https://github.com/yashdagar56/Aura-Learn.git
cd Aura-Learn
```

### 2. Install Dependencies
Ensure you have Python installed, then run:
```bash
pip install -r requirements.txt
```

### 3. Set up Environment Variables
Create a `.env` file in the root directory and add your OpenAI API key:
```env
OPENAI_API_KEY=sk-your-key-here
```

### 4. Start the Engine
Run the backend server using Uvicorn:
```bash
uvicorn backend.main:app --host 127.0.0.1 --port 3501
```

### 5. Start Studying
Open your browser and navigate to `http://127.0.0.1:3501` to use the application!
