---
type: Source File
title: frontend/src/services/api.js
description: Provides frontend functions for authentication, password resets, and report API requests, including access-token handling.
resource: frontend/src/services/api.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 112
symbols: 14
source_sha256: ab84f7d39d812862849f0d35a364cb1f4d3e13c14abd0b1767503871db3114b1
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Provides frontend functions for authentication, password resets, and report API requests, including access-token handling.

# Functions and classes

### `setAccessToken` — function · line 3

```
export function setAccessToken(token)
```

Takes an access token and stores it in module state, or clears the stored token when given a falsy value.

### `getAccessToken` — function · line 7

```
export function getAccessToken()
```

Returns the access token currently stored in module state.

### `announceAuthExpired` — function · line 11

```
function announceAuthExpired()
```

Dispatches the mragent1:auth-expired browser event when a window is available.

### `parseResponse` — function · line 17

```
async function parseResponse(response)
```

Takes a fetch response and returns its JSON body when available, or null for a 204 response, non-JSON content, or JSON parsing failure.

### `send` — function · line 28

```
async function send(path, options = {}, retryAfterRefresh = true)
```

Sends a request to the /api-prefixed path with credentials and configured headers, optionally refreshes and retries a protected request after a 401, and returns parsed data or throws an error.

### `signup` — function · line 71

```
export async function signup(payload)
```

Takes a signup payload and POSTs it as JSON to /auth/signup.

### `login` — function · line 75

```
export async function login(payload)
```

Takes a login payload and POSTs it as JSON to /auth/login.

### `refreshSession` — function · line 79

```
export async function refreshSession()
```

POSTs to /auth/refresh without retrying and returns the parsed response.

### `logout` — function · line 83

```
export async function logout()
```

POSTs to /auth/logout without retrying and clears the stored access token whether the request succeeds or fails.

### `requestPasswordReset` — function · line 91

```
export async function requestPasswordReset(payload)
```

Takes a password-reset request payload and POSTs it as JSON to /auth/password-reset/request.

### `confirmPasswordReset` — function · line 95

```
export async function confirmPasswordReset(payload)
```

Takes a password-reset confirmation payload and POSTs it as JSON to /auth/password-reset/confirm.

### `createReport` — function · line 99

```
export async function createReport(payload)
```

Takes a report payload and sends an authenticated JSON POST to /reports.

### `listReports` — function · line 103

```
export async function listReports({ page = 1, page_size = 20, status } = {})
```

Takes optional page, page_size, and status filters and returns the response from an authenticated GET to /reports with those query parameters.

### `getReport` — function · line 109

```
export async function getReport(reportRunId)
```

Takes a report-run ID and returns the response from an authenticated GET to /reports/{reportRunId}.

# Related

- [Architecture overview](/architecture.md)
