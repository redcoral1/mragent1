---
type: Source File
title: backend/tests/conftest.py
description: This module configures backend pytest startup, database isolation and restoration, timeout hooks, and shared application and database fixtures.
resource: backend/tests/conftest.py
tags:
- python
- tests
role: Tests
language: python
lines: 277
symbols: 17
source_sha256: 0d44e3761e4159d499eb73b139b480e87d380c5c11d71acc817378076d496790
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This module configures backend pytest startup, database isolation and restoration, timeout hooks, and shared application and database fixtures.

# Functions and classes

### `_require_app` — function · line 63

```
def _require_app()
```

This helper takes no arguments and returns the imported FastAPI application or raises an error containing the import failure.

### `_postgres_length_checks` — function · line 69

```
def _postgres_length_checks()
```

This helper takes no arguments and adds named length check constraints to string columns so SQLite tests can catch values PostgreSQL would reject.

### `_fresh_tables` — function · line 91

```
def _fresh_tables()
```

This helper takes no arguments and recreates metadata tables on the configured SQLite engine, while leaving non-SQLite databases unchanged.

### `_TestTimeout` — class · line 117

```
class _TestTimeout(Exception)
```

This exception type represents a test setup, call, or teardown phase that exceeded the configured timeout.

### `_time_limited` — function · line 121

```
def _time_limited(phase)
```

This factory takes a pytest phase name and returns a hook wrapper that raises `_TestTimeout` if that phase exceeds the configured limit.

### `_sqlite_file` — function · line 162

```
def _sqlite_file()
```

This helper takes no arguments and returns the configured file-backed SQLite database path, or `None` when the engine is not using a resettable SQLite file.

### `_copy_sqlite` — function · line 172

```
def _copy_sqlite(source, target)
```

This helper copies a SQLite database file between the paths supplied to it for test-state preservation or restoration.

### `_agentic_startup_state` — function · line 187

```
def _agentic_startup_state(tmp_path_factory)
```

This fixture preserves the application's startup database state and restores it around tests so test-written data does not persist.

### `_agentic_fresh_tables` — function · line 222

```
def _agentic_fresh_tables()
```

This fixture prepares fresh SQLite tables for tests using the configured application database.

### `_client` — function · line 233

```
def _client()
```

This fixture constructs a FastAPI `TestClient` for the application and yields it for API requests.

### `client` — function · line 241

```
def client()
```

This fixture provides the shared test client for tests that request the `client` fixture.

### `test_client` — function · line 246

```
def test_client()
```

This fixture provides the shared test client under the `test_client` fixture name.

### `_session` — function · line 250

```
def _session()
```

This helper creates a SQLAlchemy session from the application's configured session factory.

### `db` — function · line 261

```
def db()
```

This fixture yields a SQLAlchemy database session for tests that request `db`.

### `db_session` — function · line 266

```
def db_session()
```

This fixture yields a SQLAlchemy database session for tests that request `db_session`.

### `session` — function · line 271

```
def session()
```

This fixture yields a SQLAlchemy database session for tests that request `session`.

### `override_get_db` — function · line 275

```
def override_get_db()
```

This fixture temporarily overrides the FastAPI `get_db` dependency for tests and restores the dependency override afterward.

# Dependencies

Libraries: `importlib`, `os`, `signal`, `sys`, `threading`, `pathlib`, `pytest`

# Related

- [Architecture overview](/architecture.md)
