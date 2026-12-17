---
type: Source File
title: backend/app/models/company_profile.py
description: This file defines the SQLAlchemy model for company details submitted by a user for research.
resource: backend/app/models/company_profile.py
tags:
- python
- database-models
role: Database models
language: python
lines: 44
symbols: 1
source_sha256: 09df8581cad747312814f33034ba11afa82d513a12ec3c9bea722310d04bc18e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This file defines the SQLAlchemy model for company details submitted by a user for research.

# Functions and classes

### `CompanyProfile` — class · line 26

```
class CompanyProfile(Base)
```

This SQLAlchemy model maps a user's company name, optional ticker, country, website, and sector, plus its owner and creation time, to the `companyresearch_company_profiles` table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `datetime`, `uuid`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
