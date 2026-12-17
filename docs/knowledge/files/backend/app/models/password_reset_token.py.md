---
type: Source File
title: backend/app/models/password_reset_token.py
description: This file defines the database model for hashed, expiring, single-use password-reset tokens.
resource: backend/app/models/password_reset_token.py
tags:
- python
- database-models
role: Database models
language: python
lines: 42
symbols: 1
source_sha256: f3bd50e98e29b616fe7321cbe125c0ca5c1752e1930063520773ec372de99790
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This file defines the database model for hashed, expiring, single-use password-reset tokens.

# Functions and classes

### `PasswordResetToken` — class · line 26

```
class PasswordResetToken(Base)
```

This SQLAlchemy model maps a user's unique token hash, expiry, optional use time, and creation time to the `companyresearch_password_reset_tokens` table.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `datetime`, `uuid`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
