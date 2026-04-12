import os
import fitz  # PyMuPDF
import faiss
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

VECTOR_STORE_PATH = "faiss_index.index"
DOC_CHUNKS_PATH = "faiss_chunks.txt"

def get_openai_client():
    return OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chunk_text(text, chunk_size=1000, overlap=150):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += (chunk_size - overlap)
    return chunks

def process_and_index_document(file_paths):
    client = get_openai_client()
    text = ""
    for path in file_paths:
        with fitz.open(path) as doc:
            for page in doc:
                text += page.get_text() + "\n"
            
    chunks = chunk_text(text)
    
    # Get embeddings natively
    response = client.embeddings.create(input=chunks, model="text-embedding-3-small")
    embeddings = np.array([data.embedding for data in response.data], dtype=np.float32)
    
    #FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    
    faiss.write_index(index, VECTOR_STORE_PATH)
    with open(DOC_CHUNKS_PATH, "w", encoding="utf-8") as f:
        for chunk in chunks:
            # We use a custom delimiter to reconstruct chunks
            f.write(chunk.replace("\n", " ") + "\n[[SPLIT]]\n")

def ask_question(query):
    if not os.path.exists(VECTOR_STORE_PATH):
        return "I haven't learned anything yet. Please upload a PDF first."
        
    client = get_openai_client()
    
    index = faiss.read_index(VECTOR_STORE_PATH)
    with open(DOC_CHUNKS_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    chunks = content.split("\n[[SPLIT]]\n")[:-1]
    
    response = client.embeddings.create(input=[query], model="text-embedding-3-small")
    q_embed = np.array([response.data[0].embedding], dtype=np.float32)
    
    # Search top 4 chunks
    D, I = index.search(q_embed, 4)
    retrieved = "\n\n".join([chunks[i] for i in I[0] if i < len(chunks)])
    
    sys_prompt = f"You are a helpful AI study assistant. Answer the user's question purely based on the following context:\n\n{retrieved}\n\nIf the answer is not in the context, say so."
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "system", "content": sys_prompt}, {"role": "user", "content": query}]
    )
    
    return completion.choices[0].message.content
