from fastapi import FastAPI
from .database.database import create_db_and_tables
from .api import auth, tasks
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create the FastAPI app
app = FastAPI(title="Todo API", version="1.0.0")

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Include API routes
app.include_router(auth.router, prefix="/api", tags=["auth"])
app.include_router(tasks.router, prefix="/api", tags=["tasks"])

@app.get("/health")
def health_check():
    return {"status": "ok"}

# For development, we'll run with uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)