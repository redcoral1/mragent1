from pydantic import ConfigDict
from datetime import date, datetime
from typing import Literal, Optional
from uuid import UUID

from pydantic import BaseModel, Field
from pydantic import field_validator as field_validator
# AGENTIC_SDLC_LENIENT_RESPONSE: output models take the database's values in
# the type they declare. Pydantic v2 refuses a date / number / UUID for a `str`
# field, 2.5 for an `int`, a timestamp for a `date`, JSON text for a list or a
# dict; PostgreSQL hands back Decimal and timezone-aware datetimes where SQLite
# did not. Each of those was a 500 on a GET. Request models are not touched.
def _agentic_lenient_value(cls, name, value):
    import datetime as _dt
    import decimal as _decimal
    import enum as _enum
    import json as _json
    import types as _types
    import typing as _typing
    import uuid as _uuid

    if value is None:
        return value
    field = getattr(cls, "model_fields", {}).get(name)
    if field is None:
        return value
    target = field.annotation
    if _typing.get_origin(target) in (_typing.Union, getattr(_types, "UnionType", None)):
        options = [a for a in _typing.get_args(target) if a is not type(None)]
        if len(options) != 1:
            return value
        target = options[0]
    origin = _typing.get_origin(target) or target
    try:
        if target is str and not isinstance(value, str):
            if isinstance(value, _enum.Enum):
                value = value.value
            if isinstance(value, (_dt.date, _dt.time)):
                return value.isoformat()
            if isinstance(value, (int, float, _decimal.Decimal, _uuid.UUID)) and not isinstance(value, bool):
                return str(value)
            return value
        if target is int and isinstance(value, (float, _decimal.Decimal)) and not isinstance(value, bool):
            return int(round(value))
        if target is _dt.date and isinstance(value, _dt.datetime):
            return value.date()
        if target is _dt.datetime and isinstance(value, _dt.date) and not isinstance(value, _dt.datetime):
            return _dt.datetime.combine(value, _dt.time())
        if origin in (list, tuple, set) and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, list) else value
        if origin is dict and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, dict) else value
    except Exception:
        return value
    return value


class CompanyProfileResponse(BaseModel):
    """Company profile data in responses."""
    id: Optional[UUID] = None
    company_name: Optional[str] = None
    ticker: Optional[str] = None
    country: Optional[str] = None
    website: Optional[str] = None
    sector: Optional[str] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ReportStage(BaseModel):
    """A single research stage with its status."""
    model_config = ConfigDict(from_attributes=True)
    name: Optional[Literal["planning", "source_collection", "extraction", "analysis", "verification", "report_generation"]] = None
    status: Optional[Literal["not_started", "in_progress", "completed", "failed"]] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class CreateReportRequest(BaseModel):
    """Request body for creating a research report request."""
    model_config = ConfigDict(from_attributes=True)
    company_name: str = Field(..., min_length=1, max_length=255)
    ticker: Optional[str] = Field(None, max_length=32)
    country: Optional[str] = Field(None, max_length=100)
    website: Optional[str] = Field(None, max_length=2048)
    sector: Optional[str] = Field(None, max_length=150)
    reporting_period: Optional[str] = Field(None, max_length=100)
    as_of_date: Optional[date] = None
    time_horizon: Optional[str] = Field(None, max_length=100)
    focus_areas: Optional[list[str]] = Field(None, max_length=30)
    report_type: Literal["full_report", "executive_brief"]


class ReportRunResponse(BaseModel):
    """Full report run data in responses."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[UUID] = None
    company: Optional[CompanyProfileResponse] = None
    report_type: Optional[Literal["full_report", "executive_brief"]] = None
    reporting_period: Optional[str] = None
    as_of_date: Optional[date] = None
    time_horizon: Optional[str] = None
    focus_areas: Optional[list[str]] = Field(default_factory=list)
    status: Optional[Literal["submitted", "in_progress", "completed", "failed"]] = None
    stages: Optional[list[ReportStage]] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ReportRunListResponse(BaseModel):
    """Paginated list of report runs."""
    model_config = ConfigDict(from_attributes=True)
    items: Optional[list[ReportRunResponse]] = None
    total: Optional[int] = None
    page: Optional[int] = None
    page_size: Optional[int] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)
