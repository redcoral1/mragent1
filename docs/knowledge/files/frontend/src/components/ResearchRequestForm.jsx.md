---
type: Source File
title: frontend/src/components/ResearchRequestForm.jsx
description: Renders a form for submitting a company research request with report scope and type.
resource: frontend/src/components/ResearchRequestForm.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 118
symbols: 3
source_sha256: befa2bdf2cb8c551a40d0809202d4cbc5618e31e85c34a7938a1e1b882a1da75
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Renders a form for submitting a company research request with report scope and type.

# Functions and classes

### `ResearchRequestForm` — React component · line 16

```
export default function ResearchRequestForm({ onSubmit, submitting })
```

ResearchRequestForm({ onSubmit, submitting }) renders controlled fields for company details, reporting scope, focus areas, and report type, and displays validation feedback while managing form state.

### `handleChange` — function · line 20

```
const handleChange = (e) =>
```

handleChange(e) updates the form field named by the event target, using its checked value for checkboxes and its value otherwise, and clears any current validation error.

### `handleSubmit` — function · line 29

```
const handleSubmit = async (e) =>
```

handleSubmit(e) prevents the browser's default submission, validates the company name, report type, website URL, and focus-area count, sends a normalized request payload to onSubmit, and resets the form after that promise resolves.

# Dependencies

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
