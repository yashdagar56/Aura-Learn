import os
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv

# Load ENV before our custom engine imports
load_dotenv()

from backend.rag_engine import process_and_index_document, ask_question

app = FastAPI(title="Aura Learn API")

# Setup relative paths
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
os.makedirs(FRONTEND_DIR, exist_ok=True)

class ChatRequest(BaseModel):
    query: str

@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    temp_path = os.path.join(BASE_DIR, f"temp_{file.filename}")
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        process_and_index_document([temp_path])
    except Exception as e:
        try:
            if os.path.exists(temp_path):
                os.remove(temp_path)
        except:
            pass
        raise HTTPException(status_code=500, detail=f"Failed to process document: {str(e)}")
        
    try:
        if os.path.exists(temp_path):
            os.remove(temp_path)
    except:
        pass
    return {"message": f"Successfully indexed {file.filename}. You can now start chatting!"}

@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        answer = ask_question(request.query)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Mount frontend
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
