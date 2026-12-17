---
type: Source File
title: backend/app/models/user.py
description: Defines the database model for user accounts, password hashes, and authorization roles.
resource: backend/app/models/user.py
tags:
- python
- database-models
role: Database models
language: python
lines: 44
symbols: 1
source_sha256: 1c8e7e548936744826233708eb6382c8476bfff904fe52989a2e31346053179d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Defines the database model for user accounts, password hashes, and authorization roles.

# Functions and classes

### `User` — class · line 26

```
class User(Base)
```

Maps user accounts to the companyresearch_users table, storing each account's email, password hash, role, and timestamps.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `datetime`, `uuid`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`

# Related

- [Architecture overview](/architecture.md)
