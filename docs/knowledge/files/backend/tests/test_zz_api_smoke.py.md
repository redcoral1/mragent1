---
type: Source File
title: backend/tests/test_zz_api_smoke.py
description: This module smoke-tests that the application imports and that parameter-free API GET routes respond without server errors while external network access is blocked.
resource: backend/tests/test_zz_api_smoke.py
tags:
- python
- tests
role: Tests
language: python
lines: 111
symbols: 8
source_sha256: de1ab3010480ae5ea87be0d5dc4a12f60431dee1bf992e4ba1ac5a308d353cfe
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This module smoke-tests that the application imports and that parameter-free API GET routes respond without server errors while external network access is blocked.

# Functions and classes

### `_app` — function · line 22

```
def _app()
```

This helper takes no arguments and returns the application imported from `app.main`.

### `_routes` — function · line 26

```
def _routes()
```

This helper takes no arguments and returns sorted `/api` GET paths that do not contain path parameters.

### `_environment_limit` — function · line 45

```
def _environment_limit(error)
```

This helper takes an exception and returns a skip explanation when its cause indicates a blocked external service or SQLite-incompatible SQL, or an empty string otherwise.

### `_offline_connect` — function · line 58

```
def _offline_connect(real)
```

This helper takes the real socket connection function and returns a replacement that permits Unix sockets but blocks other socket connections.

### `_blocked_lookup` — function · line 66

```
def _blocked_lookup(*_args, **_kwargs)
```

This replacement for address lookup takes arbitrary arguments and raises an `OSError` indicating that network access is disabled.

### `smoke_client` — function · line 71

```
def smoke_client()
```

This module-scoped fixture yields a `TestClient` for the app while blocking external network connections, and skips when the configured database is not SQLite.

### `test_the_app_imports` — function · line 90

```
def test_the_app_imports()
```

This test calls `_app` and fails if the application cannot be imported.

### `test_get_route_answers_without_a_server_error` — function · line 95

```
def test_get_route_answers_without_a_server_error(smoke_client, path)
```

This parametrized test sends a GET request to each discovered API path and asserts that its response status is below 500, skipping routes identified as requiring external services or PostgreSQL-only SQL.

# Dependencies

Libraries: `importlib`, `socket`, `pytest`

# Related

- [Architecture overview](/architecture.md)
