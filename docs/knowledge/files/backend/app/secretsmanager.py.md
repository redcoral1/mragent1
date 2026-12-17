---
type: Source File
title: backend/app/secretsmanager.py
description: This module retrieves application secrets from AWS Secrets Manager with environment-variable fallback and provides helpers for database, AWS region, and Bedrock model configuration.
resource: backend/app/secretsmanager.py
tags:
- python
- python-module
role: Python module
language: python
lines: 100
symbols: 5
source_sha256: ee07dfd45c2533d26e58d2c5b82aae89e050146dd0378188ae8aec2f87fb08cb
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This module retrieves application secrets from AWS Secrets Manager with environment-variable fallback and provides helpers for database, AWS region, and Bedrock model configuration.

# Functions and classes

### `_sanitize_db_url` — function · line 8

```
def _sanitize_db_url(url: str) -> str
```

This helper takes a database URL and percent-encodes an unencoded password containing special characters for supported PostgreSQL, Postgres, or MySQL URL schemes.

### `get_secret` — function · line 21

```
def get_secret(key: str=None, default: str=None)
```

This function takes an optional secret key and default, fetches the `app_secrets` secret from AWS Secrets Manager, merges environment variables as fallback values, and returns either the requested value or the secrets dictionary.

### `get_bedrock_model_id` — function · line 75

```
def get_bedrock_model_id() -> str
```

This function takes no arguments and returns the `BEDROCK_MODEL_ID` secret or the default model ID `zai.glm-5`.

### `get_aws_region` — function · line 79

```
def get_aws_region() -> str
```

This function takes no arguments and returns the `AWS_REGION` secret or the default region `ap-south-1`.

### `get_database_url` — function · line 83

```
def get_database_url() -> str
```

This function takes no arguments and builds a PostgreSQL URL from the `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, and `DB_PASSWORD` secrets, falling back to `DATABASE_URL` when those components are unavailable.

# Dependencies

Libraries: `os`, `json`, `logging`, `urllib.parse`

# Related

- [Architecture overview](/architecture.md)
