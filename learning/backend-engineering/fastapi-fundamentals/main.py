from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Tengai"}

@app.get("/health")
def home():
    {
        "status": "healthy",
        "service": "Tengai API"
    }
    
