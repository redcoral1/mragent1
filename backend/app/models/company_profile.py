from datetime import datetime
from uuid import uuid4

# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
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

from sqlalchemy import Column, String, DateTime, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID

from app.database import Base, GUID


class CompanyProfile(Base):
    """Company profile submitted by a user for research."""
    
    __tablename__ = "companyresearch_company_profiles"
    
    id = Column(GUID(), primary_key=True, default=uuid4)
    user_id = Column(
        GUID(),
        ForeignKey("companyresearch_users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    company_name = Column(String(255), nullable=False)
    ticker = Column(String(32), nullable=True)
    country = Column(String(100), nullable=True)
    website = Column(String(2048), nullable=True)
    sector = Column(String(150), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
