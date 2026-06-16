from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db.session import engine, Base
from routes import interactions, chat
import os
import uvicorn

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="HCP Interaction CRM - AI Powered")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(interactions.router)
app.include_router(chat.router)

@app.get("/")
def root():
    return {"message": "HCP CRM AI Backend is running"}

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
