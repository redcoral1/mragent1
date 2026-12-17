---
type: Architecture
title: MRAgent1 architecture
description: Stack, components, API, data model, screens and file map of MRAgent1.
tags:
- architecture
- overview
stack:
- FastAPI
- SQLAlchemy
- Pydantic
- pandas
- React
- Vite
- axios
- React Router
- Recharts
- Docker
- PostgreSQL
files_documented: 54
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-17T12:37:47Z'
status: stable
---

# Overview

MRAgent1 has 54 documented source files built with FastAPI, SQLAlchemy, Pydantic, pandas, React, Vite, axios, React Router, Recharts, Docker, PostgreSQL.

Start here, then open a file's doc for every function in it. Each doc links back to its source path; read the source only when the doc is not enough.

# Components

| Part | Files | Entry points |
|------|-------|--------------|
| `(repository root)` | 1 | - |
| `backend` | 28 | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| `frontend` | 25 | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md), [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) |

# API endpoints

| Method | Path | File |
|--------|------|------|
| GET | `/` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| POST | `/api/auth/login` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/logout` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/confirm` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/request` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/refresh` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/signup` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| GET | `/api/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/api/reports` | [`backend/app/api/reports.py`](/files/backend/app/api/reports.py.md) |
| POST | `/api/reports` | [`backend/app/api/reports.py`](/files/backend/app/api/reports.py.md) |
| GET | `/api/reports/{report_run_id}` | [`backend/app/api/reports.py`](/files/backend/app/api/reports.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/{full_path:path}` | [`backend/app/main.py`](/files/backend/app/main.py.md) |

# Data model

| Table | Model | Columns | File |
|-------|-------|---------|------|
| `companyresearch_company_profiles` | `CompanyProfile` | id, user_id, company_name, ticker, country, website, sector, created_at | [`backend/app/models/company_profile.py`](/files/backend/app/models/company_profile.py.md) |
| `companyresearch_password_reset_tokens` | `PasswordResetToken` | id, user_id, token_hash, expires_at, used_at, created_at | [`backend/app/models/password_reset_token.py`](/files/backend/app/models/password_reset_token.py.md) |
| `companyresearch_refresh_tokens` | `RefreshToken` | id, user_id, token_hash, expires_at, revoked_at, created_at | [`backend/app/models/refresh_token.py`](/files/backend/app/models/refresh_token.py.md) |
| `companyresearch_report_runs` | `ReportRun` | id, user_id, company_profile_id, report_type, reporting_period, as_of_date, time_horizon, focus_areas, status, stages, created_at, updated_at | [`backend/app/models/report_run.py`](/files/backend/app/models/report_run.py.md) |
| `companyresearch_users` | `User` | id, email, password_hash, role, created_at, updated_at | [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) |

# Screens

| URL | Component | File |
|-----|-----------|------|
| `/login` | `LoginPage` | [`frontend/src/pages/LoginPage.jsx`](/files/frontend/src/pages/LoginPage.jsx.md) |
| `/signup` | `SignupPage` | [`frontend/src/pages/SignupPage.jsx`](/files/frontend/src/pages/SignupPage.jsx.md) |
| `/password-reset` | `PasswordResetPage` | [`frontend/src/pages/PasswordResetPage.jsx`](/files/frontend/src/pages/PasswordResetPage.jsx.md) |
| `/` | `ProtectedRoute` | [`frontend/src/components/ProtectedRoute.jsx`](/files/frontend/src/components/ProtectedRoute.jsx.md) |
| `*` | `Navigate` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |

# File map

Every documented file, grouped by folder: path, role and a short description.

## Repository root

| File | Role | Description |
|------|------|-------------|
| [`Dockerfile`](/files/Dockerfile.md) | Container build | Builds the container image from node:20-slim, python:3.11-slim; starts with ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]. |

## `backend/`

| File | Role | Description |
|------|------|-------------|
| [`backend/requirements.txt`](/files/backend/requirements.txt.md) | Python dependencies | Python packages: fastapi, uvicorn, pydantic, pydantic-settings, sqlalchemy, alembic, psycopg2-binary, python-multipart, python-dotenv, httpx, boto3, passlib,… |
| [`backend/secretsmanager.py`](/files/backend/secretsmanager.py.md) | Python module | This module loads application secrets from AWS Secrets Manager with environment-variable fallbacks and provides database and AWS configuration values. |

## `backend/app/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/__init__.py`](/files/backend/app/__init__.py.md) | Python module | Package init. |
| [`backend/app/config.py`](/files/backend/app/config.py.md) | Configuration | This module defines application settings loaded from environment variables and creates the shared settings instance. |
| [`backend/app/database.py`](/files/backend/app/database.py.md) | Database connection | Configures the SQLAlchemy base, database engine and sessions, and database initialization for the application. |
| [`backend/app/main.py`](/files/backend/app/main.py.md) | Application entry point | This file configures the FastAPI application, initializes its database schema, and serves health checks and the frontend application. |
| [`backend/app/secretsmanager.py`](/files/backend/app/secretsmanager.py.md) | Python module | This module retrieves application secrets from AWS Secrets Manager with environment-variable fallback and provides helpers for database, AWS region, and… |
| [`backend/app/security.py`](/files/backend/app/security.py.md) | Python module | This module provides FastAPI authentication and authorization dependencies that validate JWTs and look up users in the database. |

## `backend/app/api/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/api/__init__.py`](/files/backend/app/api/__init__.py.md) | Python module | Package init. |
| [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) | API routes | This file defines authentication routes and helpers for account creation, login, token management, logout, and password resets. |
| [`backend/app/api/reports.py`](/files/backend/app/api/reports.py.md) | API routes | This file defines authenticated API routes for submitting and retrieving users' company research requests. |

## `backend/app/models/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/models/__init__.py`](/files/backend/app/models/__init__.py.md) | Database models | Marks the models directory as a Python package. |
| [`backend/app/models/company_profile.py`](/files/backend/app/models/company_profile.py.md) | Database models | This file defines the SQLAlchemy model for company details submitted by a user for research. |
| [`backend/app/models/password_reset_token.py`](/files/backend/app/models/password_reset_token.py.md) | Database models | This file defines the database model for hashed, expiring, single-use password-reset tokens. |
| [`backend/app/models/refresh_token.py`](/files/backend/app/models/refresh_token.py.md) | Database models | This file defines the database model for stored refresh-token hashes and their expiry and revocation state. |
| [`backend/app/models/report_run.py`](/files/backend/app/models/report_run.py.md) | Database models | Defines the database model for submitted report requests and their research-stage tracking state. |
| [`backend/app/models/user.py`](/files/backend/app/models/user.py.md) | Database models | Defines the database model for user accounts, password hashes, and authorization roles. |

## `backend/app/schemas/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/schemas/__init__.py`](/files/backend/app/schemas/__init__.py.md) | Request/response schemas | Marks the backend schemas directory as a Python package. |
| [`backend/app/schemas/auth.py`](/files/backend/app/schemas/auth.py.md) | Request/response schemas | Defines request and response models for signup, login, access tokens, and password-reset operations. |
| [`backend/app/schemas/report.py`](/files/backend/app/schemas/report.py.md) | Request/response schemas | Defines request and response models for company profiles and research report creation and listing. |

## `backend/tests/`

| File | Role | Description |
|------|------|-------------|
| [`backend/tests/__init__.py`](/files/backend/tests/__init__.py.md) | Tests | Package init. |
| [`backend/tests/conftest.py`](/files/backend/tests/conftest.py.md) | Tests | This module configures backend pytest startup, database isolation and restoration, timeout hooks, and shared application and database fixtures. |
| [`backend/tests/test_auth.py`](/files/backend/tests/test_auth.py.md) | Tests | Tests authentication helpers and API behavior for password and token handling, signup, login, and logout. |
| [`backend/tests/test_auth_integration.py`](/files/backend/tests/test_auth_integration.py.md) | Tests | This module tests authentication integration behavior, including refresh-token storage, protected-route authorization, password handling, token expiry, and… |
| [`backend/tests/test_password_reset.py`](/files/backend/tests/test_password_reset.py.md) | Tests | This module tests password-reset request and confirmation endpoints, including token storage, expiry, reuse prevention, and related security behavior. |
| [`backend/tests/test_report_journey.py`](/files/backend/tests/test_report_journey.py.md) | Tests | This module tests end-to-end user journeys for signing up, creating reports, listing and retrieving them, and enforcing user isolation and pagination. |
| [`backend/tests/test_reports.py`](/files/backend/tests/test_reports.py.md) | Tests | Tests report-request creation, listing, retrieval, authorization, filtering, pagination, and response fields through the reports API. |
| [`backend/tests/test_zz_api_smoke.py`](/files/backend/tests/test_zz_api_smoke.py.md) | Tests | This module smoke-tests that the application imports and that parameter-free API GET routes respond without server errors while external network access is… |

## `frontend/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/index.html`](/files/frontend/index.html.md) | HTML page | HTML page titled "MRAgent1". |
| [`frontend/package.json`](/files/frontend/package.json.md) | Node package manifest | Package `mragent1-frontend` v1.0.0; dependencies: axios, react, react-dom, react-router-dom, recharts; scripts: dev, build, test |
| [`frontend/vite.config.js`](/files/frontend/vite.config.js.md) | Build/tool configuration | Build/tool configuration (vite.config.js). |

## `frontend/scripts/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/scripts/agentic-syntax-check.cjs`](/files/frontend/scripts/agentic-syntax-check.cjs.md) | Script | Script (agentic-syntax-check.cjs). |

## `frontend/src/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) | App shell and routing | Renders the application header and navigation and routes users to authentication or the protected research workspace screens. |
| [`frontend/src/App.smoke.test.jsx`](/files/frontend/src/App.smoke.test.jsx.md) | Tests | Render smoke test (generated by the pipeline — deterministic). |
| [`frontend/src/App.test.jsx`](/files/frontend/src/App.test.jsx.md) | Tests | Tests (App.test.jsx). |
| [`frontend/src/agentic-base.css`](/files/frontend/src/agentic-base.css.md) | Stylesheet | Styles. |
| [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) | Frontend entry point | Frontend entry point (main.jsx). |

## `frontend/src/components/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/components/ProtectedRoute.jsx`](/files/frontend/src/components/ProtectedRoute.jsx.md) | UI component | Restricts access to a route based on session readiness, authentication, and optionally the user's role. |
| [`frontend/src/components/ReportRunList.jsx`](/files/frontend/src/components/ReportRunList.jsx.md) | UI component | Renders the user's research requests with loading, error, empty, and populated list states. |
| [`frontend/src/components/ResearchRequestForm.jsx`](/files/frontend/src/components/ResearchRequestForm.jsx.md) | UI component | Renders a form for submitting a company research request with report scope and type. |

## `frontend/src/context/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/context/AuthContext.jsx`](/files/frontend/src/context/AuthContext.jsx.md) | State management | Provides authentication session state and sign-in, sign-out, and session-management operations to the React application. |

## `frontend/src/pages/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/pages/LoginPage.jsx`](/files/frontend/src/pages/LoginPage.jsx.md) | Page (screen) | This page provides the sign-in screen and redirects authenticated users or successful sign-ins to the appropriate workspace location. |
| [`frontend/src/pages/LoginPage.syntax.repair.test.jsx`](/files/frontend/src/pages/LoginPage.syntax.repair.test.jsx.md) | Page (screen) | This regression test checks that the sign-in page renders its heading and labeled email and password controls. |
| [`frontend/src/pages/LoginPage.test.jsx`](/files/frontend/src/pages/LoginPage.test.jsx.md) | Page (screen) | Tests that the sign-in screen requires an email and password before sending a login request. |
| [`frontend/src/pages/PasswordResetPage.jsx`](/files/frontend/src/pages/PasswordResetPage.jsx.md) | Page (screen) | This page lets users request password-reset instructions by email or set a new password using a reset token. |
| [`frontend/src/pages/PasswordResetPage.test.jsx`](/files/frontend/src/pages/PasswordResetPage.test.jsx.md) | Page (screen) | Tests that the password-reset screen displays the API's delivery note after a reset request. |
| [`frontend/src/pages/ResearchWorkspacePage.jsx`](/files/frontend/src/pages/ResearchWorkspacePage.jsx.md) | Page (screen) | This page lets users submit company research requests and view their recent report runs. |
| [`frontend/src/pages/ResearchWorkspacePage.test.jsx`](/files/frontend/src/pages/ResearchWorkspacePage.test.jsx.md) | Page (screen) | Tests that the research workspace loads report requests, validates new requests, and supports retrying a failed list request. |
| [`frontend/src/pages/SignupPage.jsx`](/files/frontend/src/pages/SignupPage.jsx.md) | Page (screen) | This page lets a visitor create an account with an email address and password. |

## `frontend/src/services/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/services/api.js`](/files/frontend/src/services/api.js.md) | API client | Provides frontend functions for authentication, password resets, and report API requests, including access-token handling. |
| [`frontend/src/services/http.js`](/files/frontend/src/services/http.js.md) | API client | This file provides the shared HTTP client that sends JSON requests to the application API and parses responses and errors. |

## `frontend/src/styles/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/styles/app.css`](/files/frontend/src/styles/app.css.md) | Stylesheet | Styles for .app-shell, .app-header, .brand, .brand-mark, .top-nav, .nav-link, .nav-button, .nav-user. |

## `frontend/src/test/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/test/setup.js`](/files/frontend/src/test/setup.js.md) | Script | This script configures shared Vitest and jsdom test behavior, including default fetch responses and browser API shims. |
