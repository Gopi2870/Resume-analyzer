# System Architecture

## Overview
AI-Based Resume Analyzer is a modular monorepo with:
- **Frontend:** React 19, TypeScript, Vite, Tailwind CSS v4, TanStack Query, React Router.
- **Backend:** Python, FastAPI, Pydantic v2, SQLAlchemy 2.0, Alembic.
- **Database & Cache:** PostgreSQL 16, Redis 7.
- **AI/NLP Pipeline:** Modular text extraction (PyMuPDF, python-docx), spaCy/NLTK NER, Sentence Transformers, TF-IDF & Cosine Similarity.

## Layering
1. `app/api/v1/` — HTTP routes, request/response schemas, dependency injection.
2. `app/services/` — Business logic and orchestration.
3. `app/repositories/` — Data access layer over SQLAlchemy.
4. `app/ai/` — NLP, ATS scoring, job matching, and career assistant modules.
