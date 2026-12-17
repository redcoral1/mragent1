---
type: Source File
title: backend/app/api/reports.py
description: This file defines authenticated API routes for submitting and retrieving users' company research requests.
resource: backend/app/api/reports.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 183
symbols: 4
source_sha256: 287a715fa73cf01fcaf02c13b95a4ce7f20c0f05ebb10f4d526f09a88b235116
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This file defines authenticated API routes for submitting and retrieving users' company research requests.

# Functions and classes

### `create_report` — API endpoint · line 45

```
def create_report(request: CreateReportRequest, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> dict
```

This route takes a report request and authenticated user, stores a company profile and submitted report run, and returns the report response.

### `list_reports` — API endpoint · line 86

```
def list_reports(page: int=Query(1, ge=1), page_size: int=Query(20, ge=1, le=100), status_filter: Optional[Literal['submitted', 'in_progress', 'completed', 'failed']]=Query(None, alias='status'), db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> dict
```

This route takes pagination and an optional status filter, and returns the authenticated user's report runs with their company profiles.

### `get_report` — API endpoint · line 124

```
def get_report(report_run_id: UUID, db: Session=Depends(get_db), current_user: User=Depends(get_current_user)) -> dict
```

This route takes a report-run UUID and authenticated user, and returns the matching owned report or a not-found error.

### `_build_report_run_response` — function · line 154

```
def _build_report_run_response(run: ReportRun, company: CompanyProfile) -> dict
```

This function takes a report run and company profile and returns a response dictionary with parsed stages and focus areas.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/company_profile.py](/files/backend/app/models/company_profile.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/schemas/report.py](/files/backend/app/schemas/report.py.md)
- [backend/app/security.py](/files/backend/app/security.py.md)

Libraries: `logging`, `datetime`, `typing`, `uuid`, `fastapi`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
