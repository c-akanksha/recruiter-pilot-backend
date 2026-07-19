from fastapi import FastAPI

app = FastAPI(
    title="RecruitPilot API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "RecruitPilot API is running 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }