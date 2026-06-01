# 📄 AI Resume Screening System

**Production-grade AI-powered Resume Screening, Candidate Ranking, and ATS Scoring Platform**

🚧 **Status:** In Active Development (MVP → Production-Ready System)

---

## 📌 Overview

The **AI Resume Screening System** is a full-stack machine learning platform designed to automate and enhance the recruitment process by intelligently analyzing resumes, extracting skills, matching candidates with job descriptions, and ranking applicants based on relevance.

### 🎯 Problem It Solves

Modern recruiters face:

* Hundreds to thousands of resumes per job posting
* Manual screening is slow and inconsistent
* Keyword-based ATS systems are inaccurate
* High-quality candidates are often missed

### 💡 Solution

This system uses **NLP + Semantic Search + Machine Learning ranking models** to:

* Understand resumes beyond keywords
* Match candidates with job descriptions semantically
* Rank applicants by relevance score
* Generate structured candidate insights for recruiters

### 👥 Target Users

* Recruiters
* HR Teams
* Hiring Managers
* Staffing Agencies

### 💼 Business Value

* Reduces screening time by **80–90%**
* Improves hiring accuracy
* Standardizes candidate evaluation
* Scales hiring pipelines efficiently

---

## 🚀 Features

### 🔹 Core Features

* Resume parsing (PDF / DOCX)
* Structured candidate profile extraction
* Skill extraction engine (NLP-based)
* Job description parsing
* Semantic resume-to-job matching
* ATS scoring engine
* Candidate ranking system
* AI-generated candidate summaries

### 🔹 Advanced Features

* Vector-based similarity search (embeddings)
* Skill gap analysis
* Explainable match scoring
* Recruiter dashboard (analytics + filtering)
* REST API for integration
* Dockerized deployment

### 🔹 Planned Features

* LLM-based interview question generation
* Resume improvement suggestions
* Candidate comparison engine
* Multi-job bulk screening
* Real-time hiring analytics dashboard

---

## 🖥️ Demo

> 🚧 Coming Soon

* 🌐 Live App: `TBD`
* 📡 API Docs: `/docs` (FastAPI Swagger UI)
* 🎥 Demo Video: `TBD`

---

## 🏗️ Architecture

### High-Level System Design

The system follows a **modular ML + Backend architecture**:

```text
[Frontend (Next.js)]
        ↓
[FastAPI Backend]
        ↓
┌──────────────────────────────┐
│ Resume Processing Pipeline    │
│ - Parsing (PDF/DOCX)         │
│ - Skill Extraction           │
│ - Embedding Generation       │
└──────────────────────────────┘
        ↓
┌──────────────────────────────┐
│ ML Matching Engine           │
│ - Semantic Search (Embeddings)│
│ - Ranking Model              │
│ - ATS Scoring               │
└──────────────────────────────┘
        ↓
[PostgreSQL + Vector Store]
        ↓
[Recruiter Dashboard]
```

---

### Data Flow

1. User uploads resume
2. Resume is parsed into structured data
3. Skills & entities extracted using NLP pipeline
4. Embeddings generated for resume & job description
5. Semantic similarity computed
6. Ranking engine scores candidates
7. Results returned to recruiter dashboard

---

## 🧠 Technology Stack

### Backend

* FastAPI
* Python 3.12+
* SQLAlchemy
* Pydantic v2
* PostgreSQL
* Alembic

### Machine Learning

* Sentence Transformers
* Scikit-learn
* NumPy
* Pandas
* FAISS (vector similarity search)

### Frontend

* Next.js
* TypeScript
* TailwindCSS
* React Query
* Zod

### Infrastructure

* Docker
* Docker Compose
* GitHub Actions (CI/CD)
* AWS (planned deployment)

---

## 📁 Project Structure

```text
ai-resume-screening/

├── backend/              # FastAPI backend service
│   ├── src/
│   │   ├── api/          # API routes
│   │   ├── core/         # Config, logging, security
│   │   ├── services/     # Business logic
│   │   ├── repositories/ # DB access layer
│   │   ├── models/       # DB models
│   │   ├── schemas/      # Pydantic schemas
│   │   └── database/     # DB setup
│
├── ml/                   # ML & NLP pipelines
│   ├── parsing/
│   ├── extraction/
│   ├── embeddings/
│   ├── ranking/
│   ├── evaluation/
│   └── pipelines/
│
├── frontend/             # Next.js frontend dashboard
│   ├── src/
│   ├── components/
│   ├── features/
│   └── lib/
│
├── deployment/           # Infra & DevOps
│   ├── docker/
│   ├── github-actions/
│   ├── terraform/
│
├── docs/                 # Architecture & documentation
│   ├── architecture/
│   ├── adr/
│   ├── api/
│   └── runbooks/
│
├── scripts/              # Automation scripts
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Getting Started

### Prerequisites

* Python 3.12+
* Node.js 18+
* Docker & Docker Compose
* PostgreSQL

---

## 📦 Installation

```bash
git clone https://github.com/your-org/ai-resume-screening.git
cd ai-resume-screening
```

---

## 🔐 Environment Setup

Create `.env` file:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/resume_db
SECRET_KEY=your_secret_key
ENV=development
```

---

## 🐘 Database Setup

```bash
cd backend
alembic upgrade head
```

---

## ▶️ Run Locally

### Backend

```bash
cd backend
uvicorn src.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

## 🐳 Run with Docker

```bash
docker-compose up --build
```

---

## 📡 API Documentation

Once backend is running:

```
http://localhost:8000/docs
```

### Example Endpoints

#### Upload Resume

```http
POST /api/v1/resumes/upload
```

**Response:**

```json
{
  "resume_id": "123",
  "status": "processed"
}
```

---

#### Rank Candidates

```http
POST /api/v1/rank
```

**Request:**

```json
{
  "job_id": "456"
}
```

---

## 🤖 Machine Learning Pipeline

### 1. Data Ingestion

* Resume upload (PDF/DOCX)
* Job description input

### 2. Processing

* Text extraction
* Cleaning & normalization

### 3. Feature Engineering

* Skill extraction (NLP)
* Entity recognition
* Embeddings generation

### 4. Model Layer

* Sentence Transformers
* Similarity scoring
* Ranking algorithm

### 5. Inference

* Real-time matching
* ATS scoring
* Candidate ranking

---

## 🗄️ Database Schema

### Tables

* users
* resumes
* candidates
* jobs
* skills
* embeddings

### Design Decisions

* Normalized schema for flexibility
* JSON fields for structured NLP outputs
* Indexing for fast search queries

---

## 🧪 Testing

### Backend Tests

```bash
pytest backend/tests
```

### Coverage Target

```
≥ 80%
```

### Test Types

* Unit tests
* Integration tests
* API tests

---

## 🚀 Deployment

### Docker

```bash
docker-compose -f docker-compose.yml up
```

### CI/CD

* GitHub Actions pipeline
* Automated testing
* Docker build validation

### Cloud (AWS Ready)

* EC2 / ECS deployment
* RDS PostgreSQL
* S3 for file storage

---

## 📈 Performance Considerations

* Embedding caching for speed
* Batch processing for resumes
* Async API handling (FastAPI)
* Indexing for PostgreSQL queries
* FAISS for similarity search

---

## 🔐 Security

* JWT authentication
* Input validation (Pydantic)
* File upload restrictions
* Environment-based secrets
* Rate limiting (planned)

---

## 🗺️ Roadmap

### Phase 1 (MVP)

* Resume parsing
* Skill extraction
* Basic ranking
* ATS scoring

### Phase 2

* LLM-based summaries
* Dashboard improvements
* Skill gap analysis

### Phase 3

* Multi-tenant system
* SaaS deployment
* Enterprise integrations

---

## 🤝 Contributing

We welcome contributions!

### Workflow

1. Fork repository
2. Create feature branch
3. Commit changes
4. Open PR

### Branch Strategy

* `main` → production
* `dev` → development
* `feature/*` → new features

---

## 📜 License

MIT License

---

## 👤 Author

Built by **Fuad Hossain**

AI Resume Screening System — designed as a production-grade ML engineering portfolio project.

---

## 🙏 Acknowledgements

* HuggingFace Sentence Transformers
* FastAPI
* Scikit-learn
* PostgreSQL
* Open-source ML community

---