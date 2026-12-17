import logging
from typing import Generator, Optional

# AGENTIC_SDLC_WIN_PATH: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy import create_engine, Column, String, DateTime, Boolean, text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, JSONB
from sqlalchemy.orm import Session, declarative_base, sessionmaker
from sqlalchemy.types import TypeDecorator

from backend.secretsmanager import get_database_url

logger = logging.getLogger(__name__)

Base = declarative_base()



# AGENTIC_SDLC_FK_IDS: coerce ORM instances assigned to scalar foreign-key columns.
from sqlalchemy import event as _agentic_event, inspect as _agentic_sa_inspect
from sqlalchemy.orm import Session as _AgenticSession


@_agentic_event.listens_for(_AgenticSession, "before_flush")
def _agentic_coerce_fk_ids(session, _flush_context, _instances):
    for _agentic_obj in list(session.new) + list(session.dirty):
        try:
            _agentic_mapper = _agentic_sa_inspect(_agentic_obj.__class__)
        except Exception:
            continue
        for _agentic_col in _agentic_mapper.columns:
            if not _agentic_col.foreign_keys:
                continue
            try:
                _agentic_value = getattr(_agentic_obj, _agentic_col.key, None)
            except Exception:
                continue
            if _agentic_value is None or isinstance(_agentic_value, (str, bytes, int, float, bool)):
                continue
            _agentic_id = getattr(_agentic_value, "id", None)
            if _agentic_id is None:
                try:
                    _agentic_identity = _agentic_sa_inspect(_agentic_value).identity
                except Exception:
                    _agentic_identity = None
                if _agentic_identity:
                    _agentic_id = _agentic_identity[0]
            if _agentic_id is None:
                continue
            try:
                setattr(_agentic_obj, _agentic_col.key, _agentic_id)
            except Exception:
                continue

class GUID(TypeDecorator):
    """Platform-independent GUID type that stores UUID as CHAR(36) on SQLite."""
    impl = String(36)
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == 'postgresql':
            return dialect.type_descriptor(PG_UUID(as_uuid=True))
        else:
            return dialect.type_descriptor(String(36))


def _get_database_url_for_engine() -> str:
    """Get database URL, raising if not configured."""
    url = get_database_url()
    if not url:
        raise RuntimeError("Database URL not configured. Set DATABASE_URL or DB_* components in app_secrets.")
    return url


# Create engine
_engine = None
_SessionLocal = None


def _ensure_engine():
    """Lazily create engine and session factory."""
    global _engine, _SessionLocal
    if _engine is None:
        url = _get_database_url_for_engine()
        _engine = create_engine(
            url,
            pool_pre_ping=True,
            pool_size=5,
            max_overflow=10,
            echo=False
        )
        _SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=_engine)
    return _engine, _SessionLocal


def get_engine():
    """Get the database engine."""
    engine, _ = _ensure_engine()
    return engine


def get_session_local():
    """Get the session factory."""
    _, session_local = _ensure_engine()
    return session_local


# Aliases for import compatibility
engine = property(get_engine)
SessionLocal = property(get_session_local)


def get_db() -> Generator[Session, None, None]:
    """Dependency that provides a database session."""
    _, SessionLocal = _ensure_engine()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database tables."""
    engine, _ = _ensure_engine()
    Base.metadata.create_all(bind=engine)
