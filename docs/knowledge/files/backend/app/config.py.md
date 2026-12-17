---
type: Source File
title: backend/app/config.py
description: This module defines application settings loaded from environment variables and creates the shared settings instance.
resource: backend/app/config.py
tags:
- python
- configuration
role: Configuration
language: python
lines: 41
symbols: 1
source_sha256: e8faeb7210a5bd76cbfc0c847ed0f8133e9834c7fb5a031bf2946fb9b640a300
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This module defines application settings loaded from environment variables and creates the shared settings instance.

# Functions and classes

### `Settings` — class · line 6

```
class Settings(BaseSettings)
```

Defines the application's typed configuration fields and defaults for runtime, authentication, password resets, CORS, and refresh-token cookies, loading overrides from the environment and .env file.

# Dependencies

Libraries: `typing`, `pydantic_settings`, `pydantic`

# Related

- [Architecture overview](/architecture.md)
