---
type: Source File
title: backend/secretsmanager.py
description: This module loads application secrets from AWS Secrets Manager with environment-variable fallbacks and provides database and AWS configuration values.
resource: backend/secretsmanager.py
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

This module loads application secrets from AWS Secrets Manager with environment-variable fallbacks and provides database and AWS configuration values.

# Functions and classes

### `_sanitize_db_url` — function · line 8

```
def _sanitize_db_url(url: str) -> str
```

Takes a database URL string and percent-encodes an unencoded password when a supported URL contains multiple @ characters, returning the adjusted or original URL.

### `get_secret` — function · line 21

```
def get_secret(key: str=None, default: str=None)
```

Takes an optional secret key and default, loads the app secret from AWS Secrets Manager with environment variables as fallback, and returns the requested value or the full secrets dictionary, sanitizing database URLs.

### `get_bedrock_model_id` — function · line 75

```
def get_bedrock_model_id() -> str
```

Takes no arguments and returns the BEDROCK_MODEL_ID secret, defaulting to zai.glm-5.

### `get_aws_region` — function · line 79

```
def get_aws_region() -> str
```

Takes no arguments and returns the AWS_REGION secret, defaulting to ap-south-1.

### `get_database_url` — function · line 83

```
def get_database_url() -> str
```

Takes no arguments and builds a PostgreSQL URL from DB_HOST, DB_PORT, DB_NAME, DB_USER, and DB_PASSWORD when available, otherwise returning the sanitized DATABASE_URL secret or an empty string.

# Dependencies

Libraries: `os`, `json`, `logging`, `urllib.parse`

# Related

- [Architecture overview](/architecture.md)
