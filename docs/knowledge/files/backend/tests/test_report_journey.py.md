---
type: Source File
title: backend/tests/test_report_journey.py
description: This module tests end-to-end user journeys for signing up, creating reports, listing and retrieving them, and enforcing user isolation and pagination.
resource: backend/tests/test_report_journey.py
tags:
- python
- tests
role: Tests
language: python
lines: 291
symbols: 8
source_sha256: 9f924b337f08e6da9f7c35896b53ad903e920976ce06b6986ebdfb38db543240
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This module tests end-to-end user journeys for signing up, creating reports, listing and retrieving them, and enforcing user isolation and pagination.

# Functions and classes

### `client` — function · line 9

```
def client()
```

This module-scoped fixture initializes the database and yields a FastAPI test client for making requests to the application.

### `TestReportJourney` — class · line 16

```
class TestReportJourney
```

This test class groups end-to-end tests for the report request journey.

#### `TestReportJourney.test_full_journey_signup_to_report` — method · line 19

```
def test_full_journey_signup_to_report(self, client)
```

This test signs up and logs in a user, creates and retrieves a report through `/api/reports`, checks the returned report data, and logs out.

#### `TestReportJourney.test_multiple_reports_for_user` — method · line 88

```
def test_multiple_reports_for_user(self, client)
```

This test signs up and logs in a user, creates three reports, and checks that all three appear in that user's report listing.

#### `TestReportJourney.test_report_with_all_optional_fields` — method · line 123

```
def test_report_with_all_optional_fields(self, client)
```

This test creates a report with the optional company and report fields populated and checks the returned report data.

#### `TestReportJourney.test_report_stages_initialized_correctly` — method · line 161

```
def test_report_stages_initialized_correctly(self, client)
```

This test creates a report and checks that its returned stages are initialized as expected.

#### `TestReportJourney.test_cross_user_isolation_journey` — method · line 197

```
def test_cross_user_isolation_journey(self, client)
```

This test uses separate users in a report journey and checks that one user cannot access another user's reports.

#### `TestReportJourney.test_pagination_journey` — method · line 251

```
def test_pagination_journey(self, client)
```

This test creates and lists reports using pagination parameters and checks the paginated response.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/main.py](/files/backend/app/main.py.md)

Libraries: `pytest`, `fastapi.testclient`

# Related

- [Architecture overview](/architecture.md)
