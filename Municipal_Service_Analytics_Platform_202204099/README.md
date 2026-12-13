# Municipal Service Analytics & API Integration Platform

**Prepared by:** Talal Mohammed Al-Shammari  
**University ID:** 202204099  
**Host Organization:** Hail Region Municipality – Digital Transformation Agency  
**Academic Program:** B.Sc. in Software Engineering – University of Hail  

## Overview
Internal full-stack web platform engineered to aggregate operational municipal service logs, monitor request processing latency, detect departmental SLA bottlenecks, and expose real-time KPI dashboards for supervisors.

## Architecture & Tech Stack
- **Backend:** Python 3.11, FastAPI, SQLAlchemy (Async), Pydantic
- **Database:** PostgreSQL 16 (Composite B-Tree Indexes & Audit Views)
- **Security:** Stateless JWT Bearer Authentication & Role-Based Access Control (RBAC)
- **Frontend:** React.js, Axios, Recharts
- **Testing & Deployment:** Pytest, HTTPX AsyncClient, Docker & Docker Compose

## Quick Start (Docker Compose)
1. Copy `.env.example` to `.env` and configure secrets:
   ```bash
   cp .env.example .env
   ```
2. Launch all services:
   ```bash
   docker compose up -d --build
   ```
3. Access endpoints:
   - **Dashboard UI:** `http://localhost:3000`
   - **FastAPI Swagger Docs:** `http://localhost:8000/docs`
