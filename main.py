
from fastapi import FastAPI
from app.routes.auth import router as auth_router

# Create FastAPI application
app = FastAPI(
    title="AI Recommendation Platform",
    description="Backend API for an AI-powered recommendation system",
    version="1.0.0"
)
app.include_router(auth_router)
# First API endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AI Recommendation Platform!",
        "status": "Backend is running"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
