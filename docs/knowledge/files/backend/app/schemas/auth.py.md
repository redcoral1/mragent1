---
type: Source File
title: backend/app/schemas/auth.py
description: Defines request and response models for signup, login, access tokens, and password-reset operations.
resource: backend/app/schemas/auth.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 150
symbols: 15
source_sha256: 1eb916bdbc7b04085806bba065c12043ccf0fe67af4f35e059b5705b4de6740e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Defines request and response models for signup, login, access tokens, and password-reset operations.

# Functions and classes

### `_agentic_lenient_value` — function · line 13

```
def _agentic_lenient_value(cls, name, value)
```

Converts a database value to a compatible form for the named model field when possible, returning the original value if no conversion applies or conversion fails.

### `SignupRequest` — class · line 60

```
class SignupRequest(BaseModel)
```

Validates a signup request containing an email address and a password of 12–128 characters.

### `LoginRequest` — class · line 67

```
class LoginRequest(BaseModel)
```

Validates a login request containing an email address and a password of 1–128 characters.

### `UserResponse` — class · line 74

```
class UserResponse(BaseModel)
```

Validates and represents a user's optional ID, email, role, and creation timestamp in responses.

#### `UserResponse._agentic_lenient` — method · line 85

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named UserResponse field before validation and returns the normalized or original value.

### `LoginResponse` — class · line 89

```
class LoginResponse(BaseModel)
```

Validates and represents a login response with an optional access token, bearer token type, expiry, and user.

#### `LoginResponse._agentic_lenient` — method · line 99

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named LoginResponse field before validation and returns the normalized or original value.

### `AccessTokenResponse` — class · line 103

```
class AccessTokenResponse(BaseModel)
```

Validates and represents a token-refresh response with an optional access token, bearer token type, and expiry.

#### `AccessTokenResponse._agentic_lenient` — method · line 112

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named AccessTokenResponse field before validation and returns the normalized or original value.

### `PasswordResetRequest` — class · line 116

```
class PasswordResetRequest(BaseModel)
```

Validates a password-reset request containing an email address.

### `PasswordResetRequestResponse` — class · line 122

```
class PasswordResetRequestResponse(BaseModel)
```

Validates and represents the optional message and delivery note returned for a password-reset request.

#### `PasswordResetRequestResponse._agentic_lenient` — method · line 130

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named PasswordResetRequestResponse field before validation and returns the normalized or original value.

### `PasswordResetConfirmRequest` — class · line 134

```
class PasswordResetConfirmRequest(BaseModel)
```

Validates a password-reset confirmation containing a 32–512-character token and a new password of 12–128 characters.

### `MessageResponse` — class · line 141

```
class MessageResponse(BaseModel)
```

Validates and represents a response with an optional message.

#### `MessageResponse._agentic_lenient` — method · line 148

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named MessageResponse field before validation and returns the normalized or original value.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
