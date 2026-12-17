---
type: Source File
title: backend/app/api/auth.py
description: This file defines authentication routes and helpers for account creation, login, token management, logout, and password resets.
resource: backend/app/api/auth.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 384
symbols: 13
source_sha256: 8f8ef2c86e9543f34cfab43029085b89121190fcbb6013f7cfc03d41313849c8
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This file defines authentication routes and helpers for account creation, login, token management, logout, and password resets.

# Functions and classes

### `hash_token` — function · line 55

```
def hash_token(token: str) -> str
```

This function takes a token string and returns its SHA-256 hexadecimal digest for storage or comparison.

### `verify_password` — function · line 60

```
def verify_password(plain_password: str, hashed_password: str) -> bool
```

This function takes a plain password and its stored hash and returns whether they match.

### `get_password_hash` — function · line 65

```
def get_password_hash(password: str) -> str
```

This function takes a plain password and returns its bcrypt hash.

### `create_access_token` — function · line 70

```
def create_access_token(user_id: UUID, role: str, expires_delta: timedelta) -> str
```

This function takes a user UUID, role, and expiration duration and returns a signed JWT access token.

### `create_refresh_token` — function · line 85

```
def create_refresh_token() -> str
```

This function takes no arguments and returns a cryptographically random refresh-token string.

### `set_refresh_token_cookie` — function · line 90

```
def set_refresh_token_cookie(response: Response, token: str, max_age: int) -> None
```

This function takes a response, refresh-token string, and max age and sets the configured HTTP-only refresh-token cookie.

### `clear_refresh_token_cookie` — function · line 103

```
def clear_refresh_token_cookie(response: Response) -> None
```

This function takes a response and expires the configured refresh-token cookie.

### `signup` — API endpoint · line 117

```
def signup(request: SignupRequest, db: Session=Depends(get_db)) -> User
```

This route takes a signup request and database session, creates a user with a hashed password, and returns the new user or an email-conflict error.

### `login` — API endpoint · line 141

```
def login(request: LoginRequest, response: Response, db: Session=Depends(get_db)) -> dict
```

This route takes login credentials, a response, and database session, verifies the user, stores a hashed refresh token, sets its cookie, and returns login tokens and user data.

### `refresh_token` — API endpoint · line 194

```
def refresh_token(request: Request, response: Response, db: Session=Depends(get_db)) -> dict
```

This route takes the refresh-token cookie and database session, validates the stored token, and returns a renewed access token or an authentication error.

### `logout` — API endpoint · line 282

```
def logout(response: Response) -> None
```

This route takes the refresh-token cookie and database session, revokes the matching stored token, clears the cookie, and returns a message response.

### `request_password_reset` — API endpoint · line 289

```
def request_password_reset(request: PasswordResetRequest, db: Session=Depends(get_db)) -> dict
```

This route takes a password-reset request and database session, processes the account's reset request, and returns the password-reset request response.

### `confirm_password_reset` — API endpoint · line 330

```
def confirm_password_reset(request: PasswordResetConfirmRequest, db: Session=Depends(get_db)) -> dict
```

This route takes a password-reset confirmation and database session, validates and consumes the reset token, updates the password, and returns a message response.

# Dependencies

Project files this file uses:

- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/password_reset_token.py](/files/backend/app/models/password_reset_token.py.md)
- [backend/app/models/refresh_token.py](/files/backend/app/models/refresh_token.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/schemas/auth.py](/files/backend/app/schemas/auth.py.md)
- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `hashlib`, `logging`, `secrets`, `datetime`, `typing`, `uuid`, `fastapi`, `jose`, `passlib.context`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
