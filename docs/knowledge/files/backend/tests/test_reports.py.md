---
type: Source File
title: backend/tests/test_reports.py
description: Tests report-request creation, listing, retrieval, authorization, filtering, pagination, and response fields through the reports API.
resource: backend/tests/test_reports.py
tags:
- python
- tests
role: Tests
language: python
lines: 515
symbols: 29
source_sha256: d2090b00961e16c777e4065f482db08aea33e703782e1d815d16f727cf5875df
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Tests report-request creation, listing, retrieval, authorization, filtering, pagination, and response fields through the reports API.

# Functions and classes

### `client` — function · line 33

```
def client()
```

client() initializes the database and yields a FastAPI TestClient for the test module.

### `db_session` — function · line 41

```
def db_session()
```

db_session() yields a SQLAlchemy session from the application's database dependency and closes it after the test.

### `TestCreateReport` — class · line 51

```
class TestCreateReport
```

TestCreateReport groups tests for creating report requests through `/api/reports`.

#### `TestCreateReport.test_create_report_minimal` — method · line 54

```
def test_create_report_minimal(self, client)
```

test_create_report_minimal() tests creating an authenticated full-report request using only a company name and report type.

#### `TestCreateReport.test_create_report_executive_brief` — method · line 75

```
def test_create_report_executive_brief(self, client)
```

test_create_report_executive_brief() tests creating an authenticated request with the `executive_brief` report type.

#### `TestCreateReport.test_create_report_with_optional_fields` — method · line 93

```
def test_create_report_with_optional_fields(self, client)
```

test_create_report_with_optional_fields() tests creating an authenticated report request with optional company details, reporting scope, and focus areas.

#### `TestCreateReport.test_create_report_invalid_type` — method · line 128

```
def test_create_report_invalid_type(self, client)
```

test_create_report_invalid_type() tests that a request with an unsupported report type is rejected with HTTP 422.

#### `TestCreateReport.test_create_report_missing_company_name` — method · line 144

```
def test_create_report_missing_company_name(self, client)
```

test_create_report_missing_company_name() tests that a request without a company name is rejected with HTTP 422.

#### `TestCreateReport.test_create_report_empty_company_name` — method · line 160

```
def test_create_report_empty_company_name(self, client)
```

test_create_report_empty_company_name() tests report creation with an empty company name.

#### `TestCreateReport.test_create_report_unauthorized` — method · line 176

```
def test_create_report_unauthorized(self, client)
```

test_create_report_unauthorized() tests report creation without an authenticated user.

#### `TestCreateReport.test_create_report_focus_areas_max_items` — method · line 184

```
def test_create_report_focus_areas_max_items(self, client)
```

test_create_report_focus_areas_max_items() tests report creation with the maximum supported number of focus areas.

#### `TestCreateReport.test_create_report_too_many_focus_areas` — method · line 207

```
def test_create_report_too_many_focus_areas(self, client)
```

test_create_report_too_many_focus_areas() tests report creation with more than the supported number of focus areas.

### `TestListReports` — class · line 229

```
class TestListReports
```

TestListReports groups tests for listing report requests through the reports API.

#### `TestListReports.test_list_reports_empty` — method · line 232

```
def test_list_reports_empty(self, client)
```

test_list_reports_empty() tests listing report requests when the authenticated user has none.

#### `TestListReports.test_list_reports_with_data` — method · line 249

```
def test_list_reports_with_data(self, client)
```

test_list_reports_with_data() tests listing report requests when the authenticated user has report data.

#### `TestListReports.test_list_reports_pagination` — method · line 272

```
def test_list_reports_pagination(self, client)
```

test_list_reports_pagination() tests paginating the authenticated user's report list.

#### `TestListReports.test_list_reports_status_filter` — method · line 304

```
def test_list_reports_status_filter(self, client)
```

test_list_reports_status_filter() tests filtering the authenticated user's report list by status.

#### `TestListReports.test_list_reports_invalid_status` — method · line 327

```
def test_list_reports_invalid_status(self, client)
```

test_list_reports_invalid_status() tests listing reports with an unsupported status filter.

#### `TestListReports.test_list_reports_unauthorized` — method · line 339

```
def test_list_reports_unauthorized(self, client)
```

test_list_reports_unauthorized() tests listing reports without an authenticated user.

### `TestGetReport` — class · line 345

```
class TestGetReport
```

TestGetReport groups tests for retrieving an individual report request.

#### `TestGetReport.test_get_report_success` — method · line 348

```
def test_get_report_success(self, client)
```

test_get_report_success() tests retrieving an existing report request by its ID.

#### `TestGetReport.test_get_report_not_found` — method · line 372

```
def test_get_report_not_found(self, client)
```

test_get_report_not_found() tests retrieving a report ID that does not exist.

#### `TestGetReport.test_get_report_invalid_id` — method · line 385

```
def test_get_report_invalid_id(self, client)
```

test_get_report_invalid_id() tests retrieving a report with a malformed ID.

#### `TestGetReport.test_get_report_unauthorized` — method · line 397

```
def test_get_report_unauthorized(self, client)
```

test_get_report_unauthorized() tests retrieving a report without an authenticated user.

#### `TestGetReport.test_get_report_cross_user` — method · line 403

```
def test_get_report_cross_user(self, client)
```

test_get_report_cross_user() tests that a user cannot retrieve another user's report request.

### `TestReportResponseSchema` — class · line 431

```
class TestReportResponseSchema
```

TestReportResponseSchema groups tests for fields and defaults in report response data.

#### `TestReportResponseSchema.test_response_has_required_fields` — method · line 434

```
def test_response_has_required_fields(self, client)
```

test_response_has_required_fields() tests that a report response includes its required fields.

#### `TestReportResponseSchema.test_response_nullable_fields` — method · line 472

```
def test_response_nullable_fields(self, client)
```

test_response_nullable_fields() tests the handling of nullable fields in a report response.

#### `TestReportResponseSchema.test_response_focus_areas_default_empty` — method · line 498

```
def test_response_focus_areas_default_empty(self, client)
```

test_response_focus_areas_default_empty() tests that a report response defaults focus areas to an empty list.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/company_profile.py](/files/backend/app/models/company_profile.py.md)
- [backend/app/models/report_run.py](/files/backend/app/models/report_run.py.md)
- [backend/app/models/user.py](/files/backend/app/models/user.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)

Libraries: `pytest`, `datetime`, `uuid`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
