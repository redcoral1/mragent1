# backend/app/

* [api/](/files/backend/app/api/index.md) - 3 file(s)
* [models/](/files/backend/app/models/index.md) - 6 file(s)
* [schemas/](/files/backend/app/schemas/index.md) - 3 file(s)
* [__init__.py](/files/backend/app/__init__.py.md) - Package init.
* [config.py](/files/backend/app/config.py.md) - This module defines application settings loaded from environment variables and creates the shared settings instance.
* [database.py](/files/backend/app/database.py.md) - Configures the SQLAlchemy base, database engine and sessions, and database initialization for the application.
* [main.py](/files/backend/app/main.py.md) - This file configures the FastAPI application, initializes its database schema, and serves health checks and the frontend application.
* [secretsmanager.py](/files/backend/app/secretsmanager.py.md) - This module retrieves application secrets from AWS Secrets Manager with environment-variable fallback and provides helpers for database, AWS region, and…
* [security.py](/files/backend/app/security.py.md) - This module provides FastAPI authentication and authorization dependencies that validate JWTs and look up users in the database.
