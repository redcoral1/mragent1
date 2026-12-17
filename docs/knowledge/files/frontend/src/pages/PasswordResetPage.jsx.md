---
type: Source File
title: frontend/src/pages/PasswordResetPage.jsx
description: This page lets users request password-reset instructions by email or set a new password using a reset token.
resource: frontend/src/pages/PasswordResetPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 98
symbols: 4
source_sha256: 4eb1bbe53eb0f7a2def4462600abe347797f167e85c32fb7aadef0cef3d201fb
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This page lets users request password-reset instructions by email or set a new password using a reset token.

# Functions and classes

### `PasswordResetPage` — React component · line 5

```
export default function PasswordResetPage()
```

PasswordResetPage renders email reset-request and token-based password-confirmation forms, their status and error messages, and a link to sign in.

### `handleChange` — function · line 12

```
const handleChange = (e) =>
```

handleChange(event) updates the matching form field from the input event, using the checked value for checkboxes and the value for other inputs.

### `handleRequest` — function · line 20

```
const handleRequest = async (e) =>
```

handleRequest(event) validates the email, calls the password-reset request API with the trimmed email, and displays the result or an error.

### `handleConfirm` — function · line 39

```
const handleConfirm = async (e) =>
```

handleConfirm(event) validates the reset token and new password, calls the password-reset confirmation API, and displays the result or an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
