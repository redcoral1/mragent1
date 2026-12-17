---
type: Source File
title: frontend/src/App.jsx
description: Renders the application header and navigation and routes users to authentication or the protected research workspace screens.
resource: frontend/src/App.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 93
symbols: 3
source_sha256: c740b96f21eb17e21f141e6d8e31f21fcf7ab380303cf01033eca1639b7cb066
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Renders the application header and navigation and routes users to authentication or the protected research workspace screens.

- Screens (routes): `/login`, `/signup`, `/password-reset`, `/`, `*`

# Functions and classes

### `AppShell` — React component · line 10

```
function AppShell({ children })
```

Renders the MRAgent1 header, authentication-aware navigation, and supplied page content.

### `handleLogout` — function · line 14

```
const handleLogout = async () =>
```

Signs the current user out and navigates to the login screen with history replacement.

### `App` — React component · line 73

```
export default function App()
```

Renders the app shell with routes for login, signup, password reset, the protected research workspace, and a fallback redirect to the workspace.

# Dependencies

Project files this file uses:

- [frontend/src/context/AuthContext.jsx](/files/frontend/src/context/AuthContext.jsx.md)
- [frontend/src/components/ProtectedRoute.jsx](/files/frontend/src/components/ProtectedRoute.jsx.md)
- [frontend/src/pages/LoginPage.jsx](/files/frontend/src/pages/LoginPage.jsx.md)
- [frontend/src/pages/SignupPage.jsx](/files/frontend/src/pages/SignupPage.jsx.md)
- [frontend/src/pages/PasswordResetPage.jsx](/files/frontend/src/pages/PasswordResetPage.jsx.md)
- [frontend/src/pages/ResearchWorkspacePage.jsx](/files/frontend/src/pages/ResearchWorkspacePage.jsx.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
