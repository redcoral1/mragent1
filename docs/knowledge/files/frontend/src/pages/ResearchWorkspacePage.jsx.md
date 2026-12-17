---
type: Source File
title: frontend/src/pages/ResearchWorkspacePage.jsx
description: This page lets users submit company research requests and view their recent report runs.
resource: frontend/src/pages/ResearchWorkspacePage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 59
symbols: 2
source_sha256: 7217839367048287cedd1d0db1d19219b2f619e71bc3e0ea0e202a1c24ff508f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This page lets users submit company research requests and view their recent report runs.

# Functions and classes

### `ResearchWorkspacePage` — React component · line 6

```
export default function ResearchWorkspacePage()
```

ResearchWorkspacePage loads and renders up to 20 reports alongside the research request form, with loading, error, and submission status messages.

### `handleCreate` — function · line 31

```
const handleCreate = async (payload) =>
```

handleCreate(payload) submits a research request through the create-report API, adds the returned report to the list and shows a success message, or displays and rethrows an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/ResearchRequestForm.jsx](/files/frontend/src/components/ResearchRequestForm.jsx.md)
- [frontend/src/components/ReportRunList.jsx](/files/frontend/src/components/ReportRunList.jsx.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
