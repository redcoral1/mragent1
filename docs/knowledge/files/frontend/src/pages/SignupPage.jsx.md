---
type: Source File
title: frontend/src/pages/SignupPage.jsx
description: This page lets a visitor create an account with an email address and password.
resource: frontend/src/pages/SignupPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 72
symbols: 3
source_sha256: a277c1a58f4e38fa4e76540c98c3340b1f19eaecf92277a1a1d976ab9896be8c
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This page lets a visitor create an account with an email address and password.

# Functions and classes

### `SignupPage` — React component · line 5

```
export default function SignupPage()
```

SignupPage renders the account-creation form with validation feedback and navigates to `/login` after a successful signup.

### `handleChange` — function · line 12

```
const handleChange = (e) =>
```

handleChange(event) updates the matching signup form field from the input event, using the checked value for checkboxes and the value for other inputs.

### `handleSubmit` — function · line 20

```
const handleSubmit = async (e) =>
```

handleSubmit(event) validates the email, password length, and password confirmation, calls the signup API with the email and password, and displays an error or success message.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
