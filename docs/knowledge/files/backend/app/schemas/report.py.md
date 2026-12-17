---
type: Source File
title: backend/app/schemas/report.py
description: Defines request and response models for company profiles and research report creation and listing.
resource: backend/app/schemas/report.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 137
symbols: 10
source_sha256: 01c3918aa3888dd704827484386fdba4dcc0a2a4065fdc38acd564e7733641b2
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Defines request and response models for company profiles and research report creation and listing.

# Functions and classes

### `_agentic_lenient_value` — function · line 13

```
def _agentic_lenient_value(cls, name, value)
```

Converts a database value to a compatible form for the named model field when possible, returning the original value if no conversion applies or conversion fails.

### `CompanyProfileResponse` — class · line 60

```
class CompanyProfileResponse(BaseModel)
```

Validates and represents a company's optional ID, name, ticker, country, website, and sector in responses.

#### `CompanyProfileResponse._agentic_lenient` — method · line 73

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named CompanyProfileResponse field before validation and returns the normalized or original value.

### `ReportStage` — class · line 77

```
class ReportStage(BaseModel)
```

Validates and represents a research stage name and its status.

#### `ReportStage._agentic_lenient` — method · line 85

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named ReportStage field before validation and returns the normalized or original value.

### `CreateReportRequest` — class · line 89

```
class CreateReportRequest(BaseModel)
```

Validates report-creation input, including a required company name and report type plus optional company details, reporting dates, time horizon, and focus areas.

### `ReportRunResponse` — class · line 104

```
class ReportRunResponse(BaseModel)
```

Validates and represents a report run with its company, report settings, focus areas, status, stages, and timestamps.

#### `ReportRunResponse._agentic_lenient` — method · line 121

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named ReportRunResponse field before validation and returns the normalized or original value.

### `ReportRunListResponse` — class · line 125

```
class ReportRunListResponse(BaseModel)
```

Validates and represents a paginated collection of report runs with optional items, total count, page, and page size.

#### `ReportRunListResponse._agentic_lenient` — method · line 135

```
def _agentic_lenient(cls, value, info)
```

Normalizes a value for the named ReportRunListResponse field before validation and returns the normalized or original value.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`, `uuid`

# Related

- [Architecture overview](/architecture.md)
