from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from embedding import get_embedding_model
from vector_store import load_vector_store
from search import get_llm, ask_gymbot

# 1. Initialize the FastAPI app
app = FastAPI(title="Code Nexus GymBot API")

# 2. Allow our future React frontend to talk to this backend without security blocks (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables to keep our AI models loaded in memory
embedding_model = None
vector_store = None
llm = None

# 3. This runs exactly ONCE when you start the server
@app.on_event("startup")
async def startup_event():
    global embedding_model, vector_store, llm
    print("Booting up Code Nexus GymBot API...")
    
    # Load the models into memory
    embedding_model = get_embedding_model()
    # Note: Because main.py is in the backend folder, the path is just "vector_store"
    vector_store = load_vector_store(embedding_model, load_path="../vector_store") 
    llm = get_llm()
    print("All AI systems go!")

# 4. Define what the frontend will send us (a question string)
class ChatRequest(BaseModel):
    question: str

# 5. Create the endpoint the frontend will hit
@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    if not vector_store or not llm:
        raise HTTPException(status_code=500, detail="AI models are not loaded.")
        
    try:
        # Pass the question to the search script you just perfected!
        answer = ask_gymbot(request.question, vector_store, llm)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# A simple check to see if the server is alive
@app.get("/")
def health_check():
    return {"status": "Code Nexus GymBot is online and ready!"}