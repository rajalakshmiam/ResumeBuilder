from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .nlp import analyze_resume_vs_jd

app = FastAPI(title="Resume Builder API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    resume_text: str
    jd_text: str

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/analyze")
async def analyze(payload: AnalyzeRequest):
    return analyze_resume_vs_jd(payload.resume_text, payload.jd_text)

@app.post("/analyze-upload")
async def analyze_upload(resume: UploadFile = File(None), jd: UploadFile = File(None)):
    resume_text = (await resume.read()).decode("utf-8", errors="ignore") if resume else ""
    jd_text = (await jd.read()).decode("utf-8", errors="ignore") if jd else ""
    return analyze_resume_vs_jd(resume_text, jd_text)
