---
type: Source File
title: backend/tests/test_password_reset.py
description: This module tests password-reset request and confirmation endpoints, including token storage, expiry, reuse prevention, and related security behavior.
resource: backend/tests/test_password_reset.py
tags:
- python
- tests
role: Tests
language: python
lines: 467
symbols: 21
source_sha256: ccaa5b503bc139c4b1ee4ac063583e04c34633b66298e9a765e9cfe3e4df529a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This module tests password-reset request and confirmation endpoints, including token storage, expiry, reuse prevention, and related security behavior.

# Functions and classes

### `client` — function · line 32

```
def client()
```

This module-scoped fixture initializes the database and yields a FastAPI test client for making requests to the application.

### `db_session` — function · line 40

```
def db_session()
```

This fixture yields a SQLAlchemy session from the application database and closes it after the test.

### `TestPasswordResetRequest` — class · line 50

```
class TestPasswordResetRequest
```

This test class checks the password-reset request endpoint at `/api/auth/password-reset/request`.

#### `TestPasswordResetRequest.test_reset_request_existing_email` — method · line 53

```
def test_reset_request_existing_email(self, client)
```

This test submits an existing user's email to the reset-request endpoint and asserts a successful generic response with a message and delivery note.

#### `TestPasswordResetRequest.test_reset_request_nonexistent_email` — method · line 72

```
def test_reset_request_nonexistent_email(self, client)
```

This test submits an email with no registered user to the reset-request endpoint and asserts a successful generic response with a message and delivery note.

#### `TestPasswordResetRequest.test_reset_request_same_response_for_both` — method · line 85

```
def test_reset_request_same_response_for_both(self, client)
```

This test submits both a registered and an unregistered email to the reset-request endpoint and asserts that their response messages and delivery notes match.

#### `TestPasswordResetRequest.test_reset_request_invalid_email` — method · line 114

```
def test_reset_request_invalid_email(self, client)
```

This test submits a malformed email to the reset-request endpoint and asserts that the response status is 422.

#### `TestPasswordResetRequest.test_reset_request_creates_token_for_existing_user` — method · line 122

```
def test_reset_request_creates_token_for_existing_user(self, client, db_session)
```

This test requests a reset for a registered user and queries the database to assert that an unused SHA-256-length token hash with an expiry exists.

#### `TestPasswordResetRequest.test_reset_request_invalidates_previous_tokens` — method · line 143

```
def test_reset_request_invalidates_previous_tokens(self, client, db_session)
```

This test makes successive reset requests for a registered user and checks that the earlier unused reset token is invalidated.

### `TestPasswordResetConfirm` — class · line 172

```
class TestPasswordResetConfirm
```

This test class checks password-reset confirmation behavior and reset-token security.

#### `TestPasswordResetConfirm.test_reset_confirm_valid_token` — method · line 175

```
def test_reset_confirm_valid_token(self, client, db_session)
```

This test confirms a reset using a valid token and asserts that the password-reset request succeeds.

#### `TestPasswordResetConfirm.test_reset_confirm_invalid_token` — method · line 214

```
def test_reset_confirm_invalid_token(self, client)
```

This test submits an invalid reset token to the confirmation endpoint and asserts that it is rejected.

#### `TestPasswordResetConfirm.test_reset_confirm_expired_token` — method · line 226

```
def test_reset_confirm_expired_token(self, client, db_session)
```

This test submits an expired reset token to the confirmation endpoint and asserts that it is rejected.

#### `TestPasswordResetConfirm.test_reset_confirm_already_used_token` — method · line 254

```
def test_reset_confirm_already_used_token(self, client, db_session)
```

This test submits a reset token that has already been used and asserts that it is rejected.

#### `TestPasswordResetConfirm.test_reset_confirm_marks_token_used` — method · line 282

```
def test_reset_confirm_marks_token_used(self, client, db_session)
```

This test confirms a reset with a valid token and checks that the corresponding token is marked used in the database.

#### `TestPasswordResetConfirm.test_reset_confirm_revokes_refresh_tokens` — method · line 315

```
def test_reset_confirm_revokes_refresh_tokens(self, client, db_session)
```

This test confirms a password reset and checks that the user's refresh tokens are revoked.

#### `TestPasswordResetConfirm.test_reset_confirm_password_too_short` — method · line 358

```
def test_reset_confirm_password_too_short(self, client, db_session)
```

This test submits a new password that is too short to the confirmation endpoint and asserts that the request is rejected.

#### `TestPasswordResetConfirm.test_reset_confirm_token_stored_as_hash` — method · line 384

```
def test_reset_confirm_token_stored_as_hash(self, client, db_session)
```

This test checks the database representation of a reset token and asserts that the raw token is stored as a hash.

### `TestPasswordResetSecurity` — class · line 406

```
class TestPasswordResetSecurity
```

This test class checks single-use behavior and logging safety for password-reset tokens.

#### `TestPasswordResetSecurity.test_reset_token_is_single_use` — method · line 409

```
def test_reset_token_is_single_use(self, client, db_session)
```

This test attempts to confirm a password reset more than once with the same token and checks that the token cannot be reused.

#### `TestPasswordResetSecurity.test_reset_token_not_logged` — method · line 443

```
def test_reset_token_not_logged(self, client, db_session, caplog)
```

This test requests a password reset and checks that the reset token is not written to the captured logs.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/password_reset_token.py](/files/backend/app/models/password_reset_token.py.md)
- [backend/app/models/refresh_token.py](/files/backend/app/models/refresh_token.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)

Libraries: `datetime`, `pytest`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
