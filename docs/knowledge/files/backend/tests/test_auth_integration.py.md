---
type: Source File
title: backend/tests/test_auth_integration.py
description: This module tests authentication integration behavior, including refresh-token storage, protected-route authorization, password handling, token expiry, and report ownership.
resource: backend/tests/test_auth_integration.py
tags:
- python
- tests
role: Tests
language: python
lines: 346
symbols: 19
source_sha256: 71b5874d755b19c9af042054f4e08e316a86e81b4ac19ea07933ad2f812cf523
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This module tests authentication integration behavior, including refresh-token storage, protected-route authorization, password handling, token expiry, and report ownership.

# Functions and classes

### `client` — function · line 39

```
def client()
```

This module-scoped fixture initializes the database and yields a FastAPI test client for making requests to the application.

### `db_session` — function · line 47

```
def db_session()
```

This fixture yields a SQLAlchemy session from the application database and closes it after the test.

### `TestRefreshTokenRotation` — class · line 57

```
class TestRefreshTokenRotation
```

This test class checks that refresh tokens are stored securely and associated with login sessions.

#### `TestRefreshTokenRotation.test_refresh_token_stored_as_hash` — method · line 60

```
def test_refresh_token_stored_as_hash(self, client, db_session)
```

This test signs up and logs in a user, then checks that the user's database refresh-token records contain 64-character hexadecimal hashes and expiry values.

#### `TestRefreshTokenRotation.test_refresh_token_not_plaintext` — method · line 91

```
def test_refresh_token_not_plaintext(self, client, db_session)
```

This test signs up and logs in a user, then checks that the raw refresh-token cookie is not stored directly and that its hash matches a database record.

### `TestAuthorization` — class · line 119

```
class TestAuthorization
```

This test class checks authorization responses for the protected `/api/reports` endpoint.

#### `TestAuthorization.test_protected_route_no_token` — method · line 122

```
def test_protected_route_no_token(self, client)
```

This test posts a report request to `/api/reports` without an authorization token and asserts a 401 response.

#### `TestAuthorization.test_protected_route_invalid_token` — method · line 133

```
def test_protected_route_invalid_token(self, client)
```

This test posts a report request to `/api/reports` with an invalid bearer token and asserts a 401 response.

#### `TestAuthorization.test_protected_route_valid_token` — method · line 145

```
def test_protected_route_valid_token(self, client)
```

This test signs up and logs in a user, then posts a report request to `/api/reports` with the returned access token and asserts a 201 response.

#### `TestAuthorization.test_protected_route_malformed_auth_header` — method · line 166

```
def test_protected_route_malformed_auth_header(self, client)
```

This test sends a malformed authorization header to a protected route and checks that the request is not authorized.

### `TestPasswordSecurity` — class · line 179

```
class TestPasswordSecurity
```

This test class checks that passwords are not exposed in API responses and are hashed in storage.

#### `TestPasswordSecurity.test_password_never_returned_in_response` — method · line 182

```
def test_password_never_returned_in_response(self, client)
```

This test exercises authentication responses and asserts that they do not include a user's password.

#### `TestPasswordSecurity.test_password_stored_as_bcrypt_hash` — method · line 208

```
def test_password_stored_as_bcrypt_hash(self, client, db_session)
```

This test creates a user and checks that the database stores the password as a bcrypt hash rather than plaintext.

### `TestTokenExpiry` — class · line 223

```
class TestTokenExpiry
```

This test class checks expiry information for access and refresh tokens.

#### `TestTokenExpiry.test_access_token_has_expiry` — method · line 226

```
def test_access_token_has_expiry(self, client)
```

This test creates an access token and checks that it contains an expiry time.

#### `TestTokenExpiry.test_refresh_token_has_expiry` — method · line 243

```
def test_refresh_token_has_expiry(self, client, db_session)
```

This test creates a refresh token and checks that it has an expiry time.

### `TestUserIsolation` — class · line 263

```
class TestUserIsolation
```

This test class checks that report access is restricted to the authenticated user.

#### `TestUserIsolation.test_user_cannot_access_other_users_reports` — method · line 266

```
def test_user_cannot_access_other_users_reports(self, client)
```

This test attempts to access another user's report and checks that the request is denied.

#### `TestUserIsolation.test_user_can_only_list_own_reports` — method · line 297

```
def test_user_can_only_list_own_reports(self, client)
```

This test lists reports as a user and checks that the results contain only that user's reports.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/refresh_token.py](/files/backend/app/models/refresh_token.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)
- [backend/app/config.py](/files/backend/app/config.py.md)

Libraries: `hashlib`, `datetime`, `uuid`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
