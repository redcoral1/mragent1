---
type: Source File
title: frontend/src/components/ReportRunList.jsx
description: Renders the user's research requests with loading, error, empty, and populated list states.
resource: frontend/src/components/ReportRunList.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 54
symbols: 3
source_sha256: 3f8a0f71415f82262370d9dc1867801312fd1076cca0589b559a8b26795bda2c
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Renders the user's research requests with loading, error, empty, and populated list states.

# Functions and classes

### `humanize` — function · line 12

```
function humanize(value)
```

humanize(value) converts a value to a string, substitutes `unknown` for a falsy value, and replaces underscores with spaces.

### `formatDate` — function · line 16

```
function formatDate(value)
```

formatDate(value) returns an em dash for a missing or invalid date, or formats a valid date using the medium date style.

### `ReportRunList` — React component · line 22

```
export default function ReportRunList({ items, loading, error, onRetry })
```

ReportRunList({ items, loading, error, onRetry }) renders the request list, including company and report details, formatted submission dates, and stage statuses, or the applicable loading, error, or empty state.

# Dependencies

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
