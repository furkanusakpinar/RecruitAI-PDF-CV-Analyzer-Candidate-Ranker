<div align="center">

# RecruitAI

**An AI-powered PDF CV analyzer and candidate ranking platform for modern HR teams.**

<br />

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://react.dev/)
[![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vitejs.dev/)

<br />

RecruitAI is a modern, AI-powered recruitment platform that automates the CV screening process. Companies upload job requirements and candidate PDF CVs — the system instantly analyzes, scores, and ranks every candidate using LLMs (OpenAI / Gemini), eliminating the need to manually read hundreds of resumes.

---

## ✨ Core Features

**AI-Powered CV Analysis:** Each PDF CV is parsed and evaluated against job requirements using OpenAI GPT-4o or Google Gemini with strict structured JSON output.

**Automatic Candidate Ranking:** Candidates are scored from 0–100 and sorted by match score in real-time.

**Multi-Provider LLM Support:** Seamlessly switches between OpenAI and Gemini based on configured API keys. Falls back to a smart keyword-based mock matcher if no API key is set.

**13 Job Templates:** Ready-made job description templates covering Python Dev, React Dev, DevOps, Data Scientist, Mobile Dev, Full Stack, UI/UX, QA, PM, Business Analyst, Cybersecurity, and HR roles.

**Bulk PDF Upload:** Drag-and-drop or file-picker upload supporting multiple CVs at once.

**Turkish Localization:** All evaluation outputs (status labels, summaries) are in Turkish — `ONAYLANDI`, `BEKLEMEDE`, `REDDEDİLDİ`.

**Secure by Default:** API keys are stored in `.env` and never committed to version control.

---

## 🛠️ Technology Stack

**Frontend:** React, Vite, Vanilla CSS (Dark Mode, Glassmorphism)

**Backend:** Python, FastAPI, Uvicorn

**AI / LLM:** OpenAI GPT-4o-mini (Structured Output), Google Gemini 1.5 Flash

**PDF Parsing:** pypdf

**Others:** python-dotenv, pydantic, python-multipart

---

## 🚀 Getting Started

Follow these steps to run the project in your local environment:

<div align="left">

```bash
# Clone the repository
git clone https://github.com/furkanusakpinar/RecruitAI-PDF-CV-Analyzer-Candidate-Ranker.git

# Navigate to project folder
cd RecruitAI-PDF-CV-Analyzer-Candidate-Ranker
```

### Backend Setup

```bash
# Go to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt

# Create your environment file
copy .env.example .env
# Then open .env and add your API key:
# OPENAI_API_KEY=sk-...
# or
# GEMINI_API_KEY=...

# Start the backend server
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

### Frontend Setup

```bash
# Go to frontend directory (from project root)
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The app will be available at **http://localhost:5173**  
The API will be available at **http://127.0.0.1:8000**

</div>

---

## ⚙️ Environment Variables

Create a `.env` file inside the `backend/` directory. A `.env.example` template is provided.

```env
# Use one of the following:
OPENAI_API_KEY=sk-your-openai-key-here
GEMINI_API_KEY=your-gemini-key-here
```

> If no API key is configured, the system automatically runs in **Mock Matcher** mode using keyword-based heuristic scoring.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/analyze` | Analyze a candidate CV PDF against job requirements |
| `GET` | `/api/health` | Health check — shows which LLM provider is active |

### POST `/api/analyze` — Request (multipart/form-data)

| Field | Type | Description |
|-------|------|-------------|
| `requirements` | `string` | Job description / requirements text |
| `file` | `PDF file` | Candidate CV as a PDF file |

### Response (JSON)

```json
{
  "candidate_name": "Ahmet Yılmaz",
  "match_score": 85,
  "summary": "Aday, Python ve FastAPI konularında güçlü bir geçmişe sahip...",
  "missing_skills": ["Kubernetes", "Terraform"],
  "status": "ONAYLANDI"
}
```

---

## 📁 Project Structure

```
RecruitAI-PDF-CV-Analyzer-Candidate-Ranker/
├── backend/
│   ├── main.py                 # FastAPI application & endpoints
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example            # Environment variable template
│   ├── .gitignore
│   ├── create_test_pdfs.py     # Script to generate sample CV PDFs
│   └── test_all_templates.py   # Automated template verification tests
├── frontend/
│   ├── src/
│   │   ├── App.jsx             # Main React application
│   │   └── index.css           # Global styles (dark theme)
│   ├── index.html
│   └── package.json
├── .gitignore
└── README.md
```

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

</div>
