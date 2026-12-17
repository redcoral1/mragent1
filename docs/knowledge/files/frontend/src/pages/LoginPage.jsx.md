---
type: Source File
title: frontend/src/pages/LoginPage.jsx
description: This page provides the sign-in screen and redirects authenticated users or successful sign-ins to the appropriate workspace location.
resource: frontend/src/pages/LoginPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 103
symbols: 3
source_sha256: 269332f2e868f7d5c929722c71e545b59683a48c05d5a494da6bfdd3508f941d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This page provides the sign-in screen and redirects authenticated users or successful sign-ins to the appropriate workspace location.

# Functions and classes

### `LoginPage` — React component · line 5

```
export default function LoginPage()
```

LoginPage renders the email-and-password sign-in form, redirects users with an access token to `/`, and otherwise provides links to password reset and account creation.

### `handleChange` — function · line 13

```
const handleChange = (e) =>
```

handleChange(event) updates the matching email or password form field from the input event, using the checked value for checkboxes and the value for other inputs.

### `handleSubmit` — function · line 21

```
const handleSubmit = async (e) =>
```

handleSubmit(event) validates the email and password, calls the authentication context's sign-in function, navigates to the saved destination or `/` on success, and displays an error on failure.

# Dependencies

Project files this file uses:

- [frontend/src/context/AuthContext.jsx](/files/frontend/src/context/AuthContext.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
