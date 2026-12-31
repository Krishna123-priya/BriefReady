
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.schemas import AnalysisRequest
from backend.app.analysis.pipeline import analyze_request

app = FastAPI(
    title="BriefReady API",
    description="Requirement analysis and project brief generation platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "https://brief-ready-81osk57s7-krishna-0565.vercel.app",
    "https://brief-ready-phi-nine.vercel.app",
    "https://brief-ready-o3gr2deio-krishna-0565.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to BriefReady API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/analyze")
def analyze_project(request: AnalysisRequest):
    result = analyze_request(request.request_text)
    return result
