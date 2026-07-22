import os
import io
import json
import logging
from typing import List, Optional
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pypdf import PdfReader
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("cv_analyzer")

load_dotenv()

app = FastAPI(
    title="AI PDF/CV Analyzer & Candidate Matcher API",
    description="REST API to parse and match candidate CVs against job requirements using LLMs.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CandidateAnalysis(BaseModel):
    candidate_name: str = Field(description="Full name of the candidate extracted from the CV. If not found, use 'Unknown'.")
    match_score: int = Field(description="Match score between 0 and 100 representing how well the candidate fits the job requirements based on experience, skills, and qualifications.")
    summary: str = Field(description="A concise 2-sentence summary of the candidate's evaluation, explaining why they got the score and noting key strengths/weaknesses.")
    missing_skills: List[str] = Field(description="List of key technologies, skills, or requirements mentioned in the job description that are missing or weak in the CV.")
    status: str = Field(description="Recommended candidate status: 'ONAYLANDI' if match_score >= 70, 'BEKLEMEDE' if match_score is between 40 and 69, and 'REDDEDİLDİ' if match_score < 40.")

def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    try:
        reader = PdfReader(io.BytesIO(pdf_bytes))
        text = ""
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        text = "\n".join([line.strip() for line in text.split("\n") if line.strip()])
        return text
    except Exception as e:
        logger.error(f"Error parsing PDF: {str(e)}")
        raise HTTPException(status_code=400, detail=f"Failed to parse PDF file: {str(e)}")

def analyze_with_openai(cv_text: str, requirements: str, api_key: str) -> CandidateAnalysis:
    try:
        import openai
        if not hasattr(openai, "OpenAI"):
            raise ImportError("Outdated version")
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        
        prompt = f"""
You are an expert HR recruitment specialist. Analyze the following candidate's CV text and evaluate how well they match the job requirements.

Job Requirements:
\"\"\"{requirements}\"\"\"

Candidate CV Text:
\"\"\"{cv_text}\"\"\"
"""
        
        logger.info("Calling OpenAI API (gpt-4o-mini)...")
        response = client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a professional HR parser. Analyze CVs against job requirements and return structured analysis."},
                {"role": "user", "content": prompt}
            ],
            response_format=CandidateAnalysis,
            temperature=0.1
        )
        return response.choices[0].message.parsed
    except ImportError:
        logger.error("OpenAI SDK version is outdated.")
        raise HTTPException(status_code=500, detail="OpenAI kütüphanesi güncel değil. Lütfen 'pip install --upgrade openai' komutunu çalıştırın.")
    except Exception as e:
        logger.error(f"OpenAI API call failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"OpenAI API error: {str(e)}")

def analyze_with_gemini(cv_text: str, requirements: str, api_key: str) -> CandidateAnalysis:
    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = f"""
You are an expert HR recruitment specialist. Analyze the following candidate's CV text and evaluate how well they match the job requirements.
You MUST output your analysis in JSON format conforming exactly to the required schema.

Job Requirements:
{requirements}

Candidate CV Text:
{cv_text}
"""
        
        logger.info("Calling Gemini API (gemini-1.5-flash)...")
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
                response_schema=CandidateAnalysis,
                temperature=0.1
            )
        )
        
        data = json.loads(response.text)
        return CandidateAnalysis(**data)
    except Exception as e:
        logger.error(f"Gemini API call failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Gemini API error: {str(e)}")

def analyze_mock(cv_text: str, requirements: str) -> CandidateAnalysis:
    logger.warning("No API keys found. Running mock keyword matcher.")
    
    lines = [line.strip() for line in cv_text.split("\n") if len(line.strip()) > 3]
    candidate_name = "Unknown Candidate"
    if lines:
        first_line = lines[0]
        if len(first_line) < 30 and any(c.isupper() for c in first_line):
            candidate_name = first_line

    requirements_lower = requirements.lower()
    cv_lower = cv_text.lower()
    
    tech_keywords = [
        "python", "javascript", "typescript", "react", "vue", "angular", "node", "express",
        "fastapi", "django", "flask", "docker", "kubernetes", "aws", "gcp", "azure",
        "sql", "postgresql", "mysql", "mongodb", "redis", "html", "css", "git", "ci/cd",
        "devops", "java", "spring", "go", "golang", "c++", "rust", "english", "turkish"
    ]
    
    req_skills = [skill for skill in tech_keywords if skill in requirements_lower]
    found_skills = [skill for skill in req_skills if skill in cv_lower]
    missing_skills = [skill for skill in req_skills if skill not in cv_lower]
    
    missing_skills_capitalized = [skill.upper() if skill in ["git", "aws", "gcp", "sql", "css", "html"] else skill.capitalize() for skill in missing_skills]
    
    if not req_skills:
        req_skills = ["python", "fastapi", "docker"]
        found_skills = [skill for skill in req_skills if skill in cv_lower]
        missing_skills_capitalized = [skill.capitalize() for skill in req_skills if skill not in cv_lower]

    if req_skills:
        score = int((len(found_skills) / len(req_skills)) * 100)
    else:
        score = 65
        
    score = max(10, min(95, score))
    
    skills_found_str = ", ".join([s.capitalize() for s in found_skills]) if found_skills else "basic skills"
    if score >= 70:
        status = "ONAYLANDI"
        summary = f"Aday, {skills_found_str} ile güçlü bir eşleşme gösteriyor. Adayın geçmişi iş ilanında belirtilen temel teknik parametreleri karşılıyor."
    elif score >= 40:
        status = "BEKLEMEDE"
        summary = f"Aday, {skills_found_str} konusunda deneyime sahip ancak {', '.join(missing_skills_capitalized[:2]) or 'belirli araçlar'} gibi bazı temel gereksinimleri karşılamıyor."
    else:
        status = "REDDEDİLDİ"
        summary = f"Adayın uyumu düşük. {', '.join(missing_skills_capitalized[:3])} gibi temel gereksinimler CV'de belirtilmemiş veya eksik."
        
    return CandidateAnalysis(
        candidate_name=candidate_name,
        match_score=score,
        summary=summary + " (Note: This is simulated analysis because no LLM API keys are configured.)",
        missing_skills=missing_skills_capitalized,
        status=status
    )

@app.post("/api/analyze", response_model=CandidateAnalysis)
async def analyze_cv(
    requirements: str = Form(..., description="Job requirements / description"),
    file: UploadFile = File(..., description="Candidate CV PDF file")
):
    logger.info(f"Received CV analysis request. Filename: {file.filename}, Requirements length: {len(requirements)}")
    
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")
        
    cv_text = extract_text_from_pdf(contents)
    
    if not cv_text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from the PDF. The PDF may be scanned or empty.")
    
    openai_key = os.getenv("OPENAI_API_KEY")
    gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    
    if openai_key and openai_key.strip():
        logger.info("Using OpenAI Provider")
        return analyze_with_openai(cv_text, requirements, openai_key.strip())
    elif gemini_key and gemini_key.strip():
        logger.info("Using Gemini Provider")
        return analyze_with_gemini(cv_text, requirements, gemini_key.strip())
    else:
        logger.warning("No API keys found. Falling back to local heuristic/mock matcher.")
        return analyze_mock(cv_text, requirements)

@app.get("/api/health")
def health_check():
    openai_key = os.getenv("OPENAI_API_KEY")
    gemini_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    
    provider = "none"
    if openai_key and openai_key.strip():
        provider = "openai"
    elif gemini_key and gemini_key.strip():
        provider = "gemini"
        
    return {
        "status": "healthy",
        "llm_provider_configured": provider,
        "note": "If provider is 'none', API works in Mock Matcher fallback mode."
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "127.0.0.1")
    uvicorn.run("main:app", host=host, port=port, reload=True)
