---
type: Source File
title: frontend/src/test/setup.js
description: This script configures shared Vitest and jsdom test behavior, including default fetch responses and browser API shims.
resource: frontend/src/test/setup.js
tags:
- javascript
- script
role: Script
language: javascript
lines: 94
symbols: 1
source_sha256: bd330ba45ca8c49abc78839fd52e1b6c9255e9f4b34e1ec33c4568c8da77a897
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This script configures shared Vitest and jsdom test behavior, including default fetch responses and browser API shims.

# Functions and classes

### `jsonResponse` — function · line 11

```
function jsonResponse(body, status = 200)
```

Takes a response body and optional HTTP status, and returns a resolved Promise containing a fetch-like JSON response object.

# Dependencies

Libraries: `@testing-library/jest-dom`, `@testing-library/react`, `vitest`

# Related

- [Architecture overview](/architecture.md)
