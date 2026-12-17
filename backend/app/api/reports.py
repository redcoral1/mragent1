import logging
from datetime import datetime, timezone
from typing import Literal, Optional
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, HTTPException, Query, status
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

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.company_profile import CompanyProfile
from app.models.report_run import ReportRun, DEFAULT_STAGES
from app.models.user import User
from app.schemas.report import (
    CompanyProfileResponse,
    CreateReportRequest,
    ReportRunListResponse,
    ReportRunResponse,
    ReportStage,
)
from app.security import get_current_user

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.post("", response_model=ReportRunResponse, status_code=status.HTTP_201_CREATED)
def create_report(
    request: CreateReportRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict:
    """Submit a company research request."""
    # Create company profile
    company_profile = CompanyProfile(
        id=uuid4(),
        user_id=current_user.id,
        company_name=request.company_name,
        ticker=request.ticker,
        country=request.country,
        website=request.website,
        sector=request.sector,
    )
    db.add(company_profile)
    db.flush()  # Get the ID without committing

    # Create report run with initial stages
    report_run = ReportRun(
        id=uuid4(),
        user_id=current_user.id,
        company_profile_id=company_profile.id,
        report_type=request.report_type,
        reporting_period=request.reporting_period,
        as_of_date=request.as_of_date,
        time_horizon=request.time_horizon,
        focus_areas=request.focus_areas or [],
        status="submitted",
        stages=DEFAULT_STAGES,
    )
    db.add(report_run)
    db.commit()
    db.refresh(report_run)
    db.refresh(company_profile)

    return _build_report_run_response(report_run, company_profile)


@router.get("", response_model=ReportRunListResponse)
def list_reports(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status_filter: Optional[Literal["submitted", "in_progress", "completed", "failed"]] = Query(None, alias="status"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict:
    """List the authenticated user's research requests."""
    query = db.query(ReportRun).filter(ReportRun.user_id == current_user.id)

    if status_filter:
        query = query.filter(ReportRun.status == status_filter)

    # Get total count
    total = query.count()

    # Apply pagination
    offset = (page - 1) * page_size
    report_runs = query.order_by(ReportRun.created_at.desc()).offset(offset).limit(page_size).all()

    # Build response items with company profiles
    items = []
    for run in report_runs:
        company_profile = db.query(CompanyProfile).filter(
            CompanyProfile.id == run.company_profile_id
        ).first()
        if company_profile:
            items.append(_build_report_run_response(run, company_profile))

    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
    }


@router.get("/{report_run_id}", response_model=ReportRunResponse)
def get_report(
    report_run_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict:
    """Get one of the authenticated user's research requests."""
    report_run = db.query(ReportRun).filter(
        ReportRun.id == report_run_id,
        ReportRun.user_id == current_user.id,
    ).first()

    if not report_run:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Request not found or not owned by the authenticated user",
        )

    company_profile = db.query(CompanyProfile).filter(
        CompanyProfile.id == report_run.company_profile_id
    ).first()

    if not company_profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Request not found or not owned by the authenticated user",
        )

    return _build_report_run_response(report_run, company_profile)


def _build_report_run_response(run: ReportRun, company: CompanyProfile) -> dict:
    """Build the response dictionary for a report run."""
    # Parse stages from JSONB
    stages_data = run.stages if run.stages else DEFAULT_STAGES
    stages = [ReportStage(name=s["name"], status=s["status"]) for s in stages_data]

    # Parse focus areas from JSONB
    focus_areas = run.focus_areas if run.focus_areas else []

    return {
        "id": run.id,
        "company": CompanyProfileResponse(
            id=company.id,
            company_name=company.company_name,
            ticker=company.ticker,
            country=company.country,
            website=company.website,
            sector=company.sector,
        ),
        "report_type": run.report_type,
        "reporting_period": run.reporting_period,
        "as_of_date": run.as_of_date,
        "time_horizon": run.time_horizon,
        "focus_areas": focus_areas,
        "status": run.status,
        "stages": stages,
        "created_at": run.created_at,
        "updated_at": run.updated_at,
    }
