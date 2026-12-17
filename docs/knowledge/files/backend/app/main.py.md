---
type: Source File
title: backend/app/main.py
description: This file configures the FastAPI application, initializes its database schema, and serves health checks and the frontend application.
resource: backend/app/main.py
tags:
- python
- application-entry-point
role: Application entry point
language: python
lines: 969
symbols: 35
source_sha256: 6e36b1b7fb9095def051e8ef2919183393c48a252b1b7fbc7de99b99e8038554
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

This file configures the FastAPI application, initializes its database schema, and serves health checks and the frontend application.

# Functions and classes

### `_agentic_unify_metadata` — function · line 35

```
def _agentic_unify_metadata()
```

This function scans loaded `app` modules and copies tables from their SQLAlchemy metadata into `Base.metadata`.

### `_agentic_type_family` — function · line 62

```
def _agentic_type_family(_type)
```

This function takes a SQLAlchemy column type and returns a normalized family name such as `uuid`, `integer`, or `text`.

### `_agentic_key_type_mismatches` — function · line 77

```
def _agentic_key_type_mismatches(_tables)
```

This function takes SQLAlchemy tables and returns descriptions of foreign-key columns whose types differ from their referenced columns.

### `_agentic_drop_drifted_tables` — function · line 93

```
def _agentic_drop_drifted_tables(_log, _tables)
```

This function takes a logger and SQLAlchemy tables, and in a PostgreSQL QA run drops existing tables whose primary-key or foreign-key types differ from the model.

### `_agentic_create_each` — function · line 128

```
def _agentic_create_each(_log, _tables)
```

This function takes a logger and tables, attempts to create them together, and falls back to creating them individually while logging failures.

### `_agentic_create_tables_safely` — function · line 162

```
def _agentic_create_tables_safely()
```

This function safely prepares and creates the application's SQLAlchemy tables, handling metadata and table-creation errors without aborting startup.

### `_ensure_additive_schema_updates` — function · line 207

```
def _ensure_additive_schema_updates()
```

This function ensures additive database schema updates are applied without allowing update failures to crash application startup.

### `_agentic_additive_schema_updates_unsafe` — function · line 217

```
def _agentic_additive_schema_updates_unsafe()
```

This function applies additive schema changes to the database and may raise errors if an update fails.

### `lifespan` — function · line 264

```
async def lifespan(app: FastAPI)
```

This FastAPI lifespan handler performs application startup and shutdown tasks, including database initialization and schema setup.

### `generic_exception_handler` — function · line 300

```
async def generic_exception_handler(request: Request, exc: Exception)
```

This exception handler takes a request and an uncaught exception and returns a generic JSON error response.

### `health_check` — API endpoint · line 311

```
def health_check()
```

This route returns the application's basic health-check response.

### `api_health_check` — API endpoint · line 323

```
def api_health_check()
```

This route returns the health-check response for the API.

### `_agentic_health` — API endpoint · line 329

```
async def _agentic_health()
```

This function returns the health status data used by the application's health routes.

### `_spa_media_type` — function · line 358

```
def _spa_media_type(path)
```

This function takes a static-file path and returns the media type used to serve it.

### `_spa_file_response` — function · line 362

```
def _spa_file_response(path)
```

This function takes a static-file path and returns a response for that file.

### `_spa_find_static_dir` — function · line 367

```
def _spa_find_static_dir() -> _SpaPath
```

This function locates the frontend static directory and returns its path when available.

### `_agentic_spa_root` — API endpoint · line 389

```
async def _agentic_spa_root()
```

This route serves the frontend application's root page when its static files are available.

### `_agentic_spa_fallback` — API endpoint · line 397

```
async def _agentic_spa_fallback(full_path: str)
```

This route serves the frontend application for paths not matched by API routes.

### `_agentic_bootstrap_tables` — function · line 432

```
def _agentic_bootstrap_tables() -> None
```

This function initializes the application's database tables using the safe table-creation helpers.

### `_agentic_fill_label` — function · line 497

```
def _agentic_fill_label(_text)
```

This function takes a column name and returns a human-readable label for database bootstrap data.

### `_agentic_fill_entity` — function · line 501

```
def _agentic_fill_entity(_table_name)
```

This function takes table or column information and returns the associated entity description used to construct bootstrap values.

### `_agentic_fill_hint` — function · line 513

```
def _agentic_fill_hint(_table_name, _column_name)
```

This function takes column information and returns a hint used to choose a bootstrap value.

### `_agentic_fill_check_sql` — function · line 524

```
def _agentic_fill_check_sql(_table, _column)
```

This function takes column and constraint information and returns SQL-related check information for generating valid bootstrap values.

### `_agentic_fill_check_values` — function · line 541

```
def _agentic_fill_check_values(_table, _column)
```

This function takes check-constraint information and returns the allowed values applicable to a column.

### `_agentic_fill_check_bounds` — function · line 555

```
def _agentic_fill_check_bounds(_table, _column)
```

This function takes check-constraint information and returns applicable numeric bounds for a column.

### `_agentic_fill_number` — function · line 580

```
def _agentic_fill_number(_type, _name, _index, _hint)
```

This function takes column and constraint details and returns a numeric bootstrap value that meets the available constraints.

### `_agentic_fill_text` — function · line 606

```
def _agentic_fill_text(_table, _column, _index, _hint)
```

This function takes column and constraint details and returns a text bootstrap value for that column.

### `_agentic_fill_value` — function · line 652

```
def _agentic_fill_value(_table, _column, _index, _lookup)
```

This function takes table and column information and returns a candidate bootstrap value for the column.

### `_agentic_fill_auto_pk` — function · line 726

```
def _agentic_fill_auto_pk(_table)
```

This function takes table and column information and identifies or produces a value for an automatically generated primary key.

### `_agentic_fill_rejected_columns` — function · line 735

```
def _agentic_fill_rejected_columns(_table, _message)
```

This function takes insert failure information and returns the columns rejected while trying to populate a table.

### `_agentic_fill_next_id` — function · line 755

```
def _agentic_fill_next_id(_column)
```

This function takes table and column information and returns the next identifier value for a bootstrap insert.

### `_agentic_fill_vary` — function · line 762

```
def _agentic_fill_vary(_table, _column, _value, _index, _attempt, _lookup)
```

This function takes a candidate value and varies it to produce another bootstrap value.

### `_agentic_fill_repair` — function · line 793

```
def _agentic_fill_repair(_table, _auto, _row, _index, _attempt, _exc, _lookup)
```

This function takes a table row and insert-error details and adjusts the row for another bootstrap attempt.

### `_agentic_fill_insert` — function · line 820

```
def _agentic_fill_insert(_table, _auto, _rows, _lookup)
```

This function takes a table and candidate row values and attempts to insert the row into the database.

### `_agentic_fill_empty_tables` — function · line 848

```
def _agentic_fill_empty_tables()
```

This function finds empty database tables and attempts to populate them with valid bootstrap rows.

# Dependencies

Project files this file uses:

- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)
- [backend/app/api/reports.py](/files/backend/app/api/reports.py.md)
- [backend/app/config.py](/files/backend/app/config.py.md)
- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `logging`, `contextlib`, `fastapi`, `fastapi.middleware.cors`, `fastapi.responses`, `mimetypes`, `pathlib`

# Related

- [Architecture overview](/architecture.md)
