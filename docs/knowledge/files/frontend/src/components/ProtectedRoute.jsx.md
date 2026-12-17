---
type: Source File
title: frontend/src/components/ProtectedRoute.jsx
description: Restricts access to a route based on session readiness, authentication, and optionally the user's role.
resource: frontend/src/components/ProtectedRoute.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 20
symbols: 1
source_sha256: d690b32a34d72a57b96463f79a22cd23cd8140de2b63ed23ff1d62d8d844a557
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Restricts access to a route based on session readiness, authentication, and optionally the user's role.

# Functions and classes

### `ProtectedRoute` — React component · line 5

```
export default function ProtectedRoute({ children, allowedRoles })
```

ProtectedRoute({ children, allowedRoles }) renders a session-check message while authentication initializes, redirects unauthenticated users to `/login` with the current pathname in route state, shows an access-denied screen for disallowed roles, or renders children.

# Dependencies

Project files this file uses:

- [frontend/src/context/AuthContext.jsx](/files/frontend/src/context/AuthContext.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
