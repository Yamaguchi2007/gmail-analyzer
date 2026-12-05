
from fastapi import FastAPI

app = FastAPI(
    title="Email Analyzer API",
    description="A centralized multi-provider email management system.",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Email Analyzer API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
