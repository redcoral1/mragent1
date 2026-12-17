---
type: Source File
title: frontend/src/context/AuthContext.jsx
description: Provides authentication session state and sign-in, sign-out, and session-management operations to the React application.
resource: frontend/src/context/AuthContext.jsx
tags:
- javascript
- state-management
role: State management
language: javascript
lines: 75
symbols: 3
source_sha256: 537e0f4ed172d79fd823d5c8ada892ebb1b72738e7f8b7cba75b393035879583
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Provides authentication session state and sign-in, sign-out, and session-management operations to the React application.

# Functions and classes

### `AuthProvider` — React component · line 6

```
export function AuthProvider({ children })
```

AuthProvider({ children }) provides access-token, user, readiness, sign-in, sign-out, and session-management values, and initializes the session through the API refresh operation.

### `handleExpired` — function · line 25

```
const handleExpired = () =>
```

handleExpired clears the local authentication session when the `mragent1:auth-expired` window event fires.

### `useAuth` — React hook · line 70

```
export function useAuth()
```

useAuth() returns the nearest AuthContext value or throws an error when called outside AuthProvider.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
