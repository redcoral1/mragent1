---
type: Source File
title: backend/app/models/report_run.py
description: Defines the database model for submitted report requests and their research-stage tracking state.
resource: backend/app/models/report_run.py
tags:
- python
- database-models
role: Database models
language: python
lines: 76
symbols: 1
source_sha256: 27759583faef3c63a79b76a525460b2c59a176531922d57e951080fb5bead9dd
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Defines the database model for submitted report requests and their research-stage tracking state.

# Functions and classes

### `ReportRun` — class · line 38

```
class ReportRun(Base)
```

Maps report-run records to the companyresearch_report_runs table, storing the user and company profile IDs, report parameters, status, stages, and timestamps.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `datetime`, `uuid`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
