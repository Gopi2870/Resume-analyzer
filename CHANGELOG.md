# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Phase 1 Foundation (PRs #1–#10):
  - Monorepo architecture, `.env.example`, `CONTRIBUTING.md`, `PROJECT_PROGRESS.md`, GitHub templates.
  - FastAPI backend initialization with Pydantic settings, `/api/v1/health`, and pytest.
  - React 19 + TypeScript + Vite + Tailwind CSS v4 frontend with Vitest.
  - SQLAlchemy database engine, session dependency, and Alembic configuration.
  - Docker Compose (PostgreSQL 16, Redis 7, Backend, Frontend) and multi-stage Dockerfiles.
  - GitHub Actions CI workflows for backend and frontend.
  - Structured logging and `SecurityHeadersMiddleware`.
  - Reusable UI primitives (`Button`, `Card`, `Badge`, `Skeleton`, `ErrorBoundary`).
  - Architecture and local setup documentation.
  - Phase 1 verification script (`scripts/verify_phase1.ps1`).
