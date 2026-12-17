---
type: Source File
title: backend/tests/test_auth.py
description: Tests authentication helpers and API behavior for password and token handling, signup, login, and logout.
resource: backend/tests/test_auth.py
tags:
- python
- tests
role: Tests
language: python
lines: 342
symbols: 31
source_sha256: d9a082111167086b236ef74b24f74ba67b9391cce46959374c79cc1b163ceadd
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Tests authentication helpers and API behavior for password and token handling, signup, login, and logout.

# Functions and classes

### `client` — function · line 40

```
def client()
```

client() initializes the database and yields a FastAPI TestClient for the test module.

### `db_session` — function · line 48

```
def db_session()
```

db_session() yields a SQLAlchemy session from the application's database dependency and closes it after the test.

### `TestPasswordHashing` — class · line 58

```
class TestPasswordHashing
```

TestPasswordHashing groups tests for password hashing and password verification helpers.

#### `TestPasswordHashing.test_password_hash_is_bcrypt` — method · line 61

```
def test_password_hash_is_bcrypt(self)
```

test_password_hash_is_bcrypt() checks that get_password_hash returns a 60-character bcrypt hash beginning with `$2b$`.

#### `TestPasswordHashing.test_password_hash_is_not_plaintext` — method · line 68

```
def test_password_hash_is_not_plaintext(self)
```

test_password_hash_is_not_plaintext() checks that get_password_hash does not return or include the original password.

#### `TestPasswordHashing.test_verify_password_correct` — method · line 75

```
def test_verify_password_correct(self)
```

test_verify_password_correct() checks that verify_password accepts the password used to create a hash.

#### `TestPasswordHashing.test_verify_password_incorrect` — method · line 81

```
def test_verify_password_incorrect(self)
```

test_verify_password_incorrect() checks that verify_password rejects a password that differs from the one used to create a hash.

#### `TestPasswordHashing.test_different_passwords_different_hashes` — method · line 87

```
def test_different_passwords_different_hashes(self)
```

test_different_passwords_different_hashes() checks that hashing the same password twice produces distinct hashes and that both verify against it.

### `TestTokenHashing` — class · line 97

```
class TestTokenHashing
```

TestTokenHashing groups tests for the hash_token helper.

#### `TestTokenHashing.test_hash_token_is_sha256` — method · line 100

```
def test_hash_token_is_sha256(self)
```

test_hash_token_is_sha256() checks that hash_token returns a 64-character lowercase hexadecimal digest.

#### `TestTokenHashing.test_hash_token_is_consistent` — method · line 107

```
def test_hash_token_is_consistent(self)
```

test_hash_token_is_consistent() checks that hashing the same token twice returns the same value.

#### `TestTokenHashing.test_hash_token_is_not_reversible` — method · line 114

```
def test_hash_token_is_not_reversible(self)
```

test_hash_token_is_not_reversible() checks that the token's plaintext is absent from its hash.

#### `TestTokenHashing.test_different_tokens_different_hashes` — method · line 120

```
def test_different_tokens_different_hashes(self)
```

test_different_tokens_different_hashes() checks that two different token inputs produce different hashes.

### `TestAccessTokenCreation` — class · line 129

```
class TestAccessTokenCreation
```

TestAccessTokenCreation groups tests for creating JWT access tokens.

#### `TestAccessTokenCreation.test_create_access_token_contains_user_id` — method · line 132

```
def test_create_access_token_contains_user_id(self)
```

test_create_access_token_contains_user_id() calls create_access_token with a UUID user ID and user role and checks that it returns a nonempty string.

#### `TestAccessTokenCreation.test_create_access_token_contains_role` — method · line 144

```
def test_create_access_token_contains_role(self)
```

test_create_access_token_contains_role() calls create_access_token with an admin role and checks that the result has the three-part structure of a JWT.

### `TestRefreshTokenCreation` — class · line 157

```
class TestRefreshTokenCreation
```

TestRefreshTokenCreation groups tests for generating refresh tokens.

#### `TestRefreshTokenCreation.test_create_refresh_token_is_secure_random` — method · line 160

```
def test_create_refresh_token_is_secure_random(self)
```

test_create_refresh_token_is_secure_random() checks that two create_refresh_token calls return different tokens of at least 32 characters.

#### `TestRefreshTokenCreation.test_create_refresh_token_urlsafe` — method · line 167

```
def test_create_refresh_token_urlsafe(self)
```

test_create_refresh_token_urlsafe() checks that create_refresh_token returns only letters, digits, hyphens, and underscores.

### `TestSignup` — class · line 176

```
class TestSignup
```

TestSignup groups tests for the `/api/auth/signup` endpoint.

#### `TestSignup.test_signup_success` — method · line 179

```
def test_signup_success(self, client)
```

test_signup_success() tests successful signup through the authentication API.

#### `TestSignup.test_signup_duplicate_email` — method · line 198

```
def test_signup_duplicate_email(self, client)
```

test_signup_duplicate_email() tests signup with an email address that is already registered.

#### `TestSignup.test_signup_password_too_short` — method · line 219

```
def test_signup_password_too_short(self, client)
```

test_signup_password_too_short() tests signup with a password that is too short.

#### `TestSignup.test_signup_invalid_email` — method · line 230

```
def test_signup_invalid_email(self, client)
```

test_signup_invalid_email() tests signup with an invalid email address.

### `TestLogin` — class · line 242

```
class TestLogin
```

TestLogin groups tests for the `/api/auth/login` endpoint.

#### `TestLogin.test_login_success` — method · line 245

```
def test_login_success(self, client)
```

test_login_success() tests successful login with valid user credentials.

#### `TestLogin.test_login_wrong_password` — method · line 278

```
def test_login_wrong_password(self, client)
```

test_login_wrong_password() tests login with a registered email and incorrect password.

#### `TestLogin.test_login_nonexistent_user` — method · line 303

```
def test_login_nonexistent_user(self, client)
```

test_login_nonexistent_user() tests login with an email address that has no registered user.

#### `TestLogin.test_login_sets_httponly_cookie` — method · line 314

```
def test_login_sets_httponly_cookie(self, client)
```

test_login_sets_httponly_cookie() tests that a successful login sets an HTTP-only cookie.

### `TestLogout` — class · line 335

```
class TestLogout
```

TestLogout groups tests for the `/api/auth/logout` endpoint.

#### `TestLogout.test_logout_clears_cookie` — method · line 338

```
def test_logout_clears_cookie(self, client)
```

test_logout_clears_cookie() tests that logout clears the authentication cookie.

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
