---
type: Source File
title: backend/app/models/refresh_token.py
description: This file defines the database model for stored refresh-token hashes and their expiry and revocation state.
resource: backend/app/models/refresh_token.py
tags:
- python
- database-models
role: Database models
language: python
lines: 42
symbols: 1
source_sha256: e7bce425d98cd31b712ed959ca55b84340c3ba89999434cb7cefbc6b316771fa
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This file defines the database model for stored refresh-token hashes and their expiry and revocation state.

# Functions and classes

### `RefreshToken` — class · line 26

```
class RefreshToken(Base)
```

This SQLAlchemy model maps a user's unique refresh-token hash, expiry, optional revocation time, and creation time to the `companyresearch_refresh_tokens` table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `datetime`, `uuid`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
