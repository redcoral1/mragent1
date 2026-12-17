---
type: Source File
title: backend/app/security.py
description: This module provides FastAPI authentication and authorization dependencies that validate JWTs and look up users in the database.
resource: backend/app/security.py
tags:
- python
- python-module
role: Python module
language: python
lines: 140
symbols: 4
source_sha256: dadec938d68663f53000e10d31fee6f9e28c11e987ec66eb30b84845ac5f5b19
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This module provides FastAPI authentication and authorization dependencies that validate JWTs and look up users in the database.

# Functions and classes

### `decode_access_token` — function · line 38

```
def decode_access_token(token: str) -> dict
```

Takes a JWT string, decodes it using the configured algorithm and JWT secret, and returns its payload dictionary or None if decoding fails.

### `get_current_user` — function · line 49

```
def get_current_user(credentials: HTTPAuthorizationCredentials=Depends(security), db: Session=Depends(get_db)) -> User
```

Takes bearer credentials and a database session through FastAPI dependencies, validates an access token and its user ID, and returns the matching User or raises an HTTP authentication error.

### `require_role` — function · line 104

```
def require_role(required_role: Literal['user', 'admin'])
```

Takes the required user or admin role and returns a FastAPI dependency that accepts the current User, returns that user if their role matches or is admin, and otherwise raises an HTTP 403 error.

### `get_optional_user` — function · line 116

```
def get_optional_user(credentials: Optional[HTTPAuthorizationCredentials]=Depends(HTTPBearer(auto_error=False)), db: Session=Depends(get_db)) -> Optional[User]
```

Takes optional bearer credentials and a database session through FastAPI dependencies, and returns the database User identified by a decodable token's subject or None when credentials or the user identifier are unavailable or invalid.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `logging`, `datetime`, `typing`, `uuid`, `fastapi`, `fastapi.security`, `jose`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
