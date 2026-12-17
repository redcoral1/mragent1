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

from sqlalchemy import JSON
from datetime import datetime
from uuid import uuid4

from sqlalchemy import Column, String, DateTime, ForeignKey, Date, CheckConstraint, text
from sqlalchemy.dialects.postgresql import JSONB

from app.database import Base, GUID


# Default stages for a new report run
DEFAULT_STAGES = [
    {"name": "planning", "status": "not_started"},
    {"name": "source_collection", "status": "not_started"},
    {"name": "extraction", "status": "not_started"},
    {"name": "analysis", "status": "not_started"},
    {"name": "verification", "status": "not_started"},
    {"name": "report_generation", "status": "not_started"},
]


class ReportRun(Base):
    """User-submitted report requests and their research-stage tracking state."""
    
    __tablename__ = "companyresearch_report_runs"
    
    id = Column(GUID(), primary_key=True, default=uuid4)
    user_id = Column(
        GUID(),
        ForeignKey("companyresearch_users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    company_profile_id = Column(
        GUID(),
        ForeignKey("companyresearch_company_profiles.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )
    report_type = Column(String(30), nullable=False)
    reporting_period = Column(String(100), nullable=True)
    as_of_date = Column(Date, nullable=True)
    time_horizon = Column(String(100), nullable=True)
    focus_areas = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False, default=text("'[]'::jsonb"))
    status = Column(String(30), nullable=False, default="submitted")
    stages = Column(JSONB().with_variant(JSON(), "sqlite"), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (
        CheckConstraint(
            "report_type IN ('full_report', 'executive_brief')",
            name="ck_report_run_report_type"
        ),
        CheckConstraint(
            "status IN ('submitted', 'in_progress', 'completed', 'failed')",
            name="ck_report_run_status"
        ),
    )
