---
type: Source File
title: backend/app/database.py
description: Configures the SQLAlchemy base, database engine and sessions, and database initialization for the application.
resource: backend/app/database.py
tags:
- python
- database-connection
role: Database connection
language: python
lines: 141
symbols: 9
source_sha256: f2838641eaef8d1bec6f0c559bb85d0b7b04955275c68a5dd048a3b424c80b3a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-17T12:37:46Z'
status: stable
---

# Purpose

Configures the SQLAlchemy base, database engine and sessions, and database initialization for the application.

# Functions and classes

### `_agentic_coerce_fk_ids` — function · line 39

```
def _agentic_coerce_fk_ids(session, _flush_context, _instances)
```

Before a session flush, checks new and changed ORM objects and replaces non-scalar foreign-key values with their related object's ID when available.

### `GUID` — class · line 69

```
class GUID(TypeDecorator)
```

Defines a SQLAlchemy type that stores UUID values as PostgreSQL UUIDs or as 36-character strings on other dialects.

#### `GUID.load_dialect_impl` — method · line 74

```
def load_dialect_impl(self, dialect)
```

Takes a SQLAlchemy dialect and returns its PostgreSQL UUID type for PostgreSQL or a 36-character string type otherwise.

### `_get_database_url_for_engine` — function · line 81

```
def _get_database_url_for_engine() -> str
```

Gets the database URL from the secrets manager and returns it, raising a RuntimeError if it is not configured.

### `_ensure_engine` — function · line 94

```
def _ensure_engine()
```

Lazily creates the database engine and session factory, then returns both.

### `get_engine` — function · line 110

```
def get_engine()
```

Returns the lazily initialized SQLAlchemy database engine.

### `get_session_local` — function · line 116

```
def get_session_local()
```

Returns the lazily initialized SQLAlchemy session factory.

### `get_db` — function · line 127

```
def get_db() -> Generator[Session, None, None]
```

Creates and yields a database session for a request, then closes it when the dependency finishes.

### `init_db` — function · line 137

```
def init_db()
```

Creates all tables registered in Base metadata on the configured database engine.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `logging`, `typing`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`, `sqlalchemy.types`

# Related

- [Architecture overview](/architecture.md)
