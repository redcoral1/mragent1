---
type: Source File
title: frontend/src/services/http.js
description: This file provides the shared HTTP client that sends JSON requests to the application API and parses responses and errors.
resource: frontend/src/services/http.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 101
symbols: 5
source_sha256: e2375ca5cd03edbeabc9b26e35687495370858f2c3e96af2c6b500c60865c160
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This file provides the shared HTTP client that sends JSON requests to the application API and parses responses and errors.

# Functions and classes

### `toQuery` — function · line 9

```
function toQuery(params)
```

toQuery(params) serializes nonempty parameter values into a URL query string, repeating keys for array values, and returns an empty string when there are no values.

### `withBase` — function · line 21

```
function withBase(path)
```

withBase(path) adds the `/api` prefix to a relative API path unless it is already prefixed or is an absolute HTTP(S) URL, and returns the resulting path.

### `messageFrom` — function · line 29

```
function messageFrom(data, status)
```

messageFrom(data, status) extracts a readable error message from response data, including field locations in validation errors, and returns a status-based fallback when no detail is available.

### `readBody` — function · line 46

```
async function readBody(response)
```

readBody(response) reads a response body as JSON when possible, returns plain text for non-JSON text, and returns null for empty, 204, or unreadable bodies.

### `request` — function · line 67

```
export async function request(path, options = {})
```

request(path, options) sends a fetch request to the API path with query parameters, headers, and a JSON or FormData body as applicable, then returns parsed response data or throws an Error containing the response status and data.

# Related

- [Architecture overview](/architecture.md)
