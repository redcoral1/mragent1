import pytest
from datetime import date, datetime
from uuid import UUID, uuid4

from fastapi.testclient import TestClient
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

from sqlalchemy.orm import Session

from app.database import get_db, init_db
from app.models.company_profile import CompanyProfile
from app.models.report_run import ReportRun, DEFAULT_STAGES
from app.models.user import User
from app.main import app
from app.api.auth import get_password_hash


@pytest.fixture(scope="module")
def client():
    """Create a test client."""
    init_db()
    with TestClient(app) as c:
        yield c


@pytest.fixture
def db_session():
    """Get a database session."""
    db_gen = get_db()
    db = next(db_gen)
    try:
        yield db
    finally:
        db.close()


class TestCreateReport:
    """Tests for creating report requests."""

    def test_create_report_minimal(self, client):
        """Test creating a report with only required fields."""
        email = "minimalreport@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"company_name": "Minimal Company", "report_type": "full_report"},
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["company"]["company_name"] == "Minimal Company"
        assert data["report_type"] == "full_report"
        assert data["status"] == "submitted"
        assert len(data["stages"]) == 6

    def test_create_report_executive_brief(self, client):
        """Test creating an executive brief report."""
        email = "executivebrief@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"company_name": "Executive Test Company", "report_type": "executive_brief"},
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["report_type"] == "executive_brief"

    def test_create_report_with_optional_fields(self, client):
        """Test creating a report with optional fields."""
        email = "optionalfields@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={
                "company_name": "Optional Fields Company",
                "ticker": "OFC",
                "country": "Canada",
                "website": "https://www.optionalfields.example.com",
                "sector": "Healthcare",
                "reporting_period": "Q1 2024",
                "as_of_date": "2024-03-31",
                "time_horizon": "3 years",
                "focus_areas": ["R&D Pipeline", "Regulatory Approvals"],
                "report_type": "full_report",
            },
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["company"]["ticker"] == "OFC"
        assert data["company"]["country"] == "Canada"
        assert data["company"]["sector"] == "Healthcare"
        assert data["reporting_period"] == "Q1 2024"
        assert data["as_of_date"] == "2024-03-31"
        assert data["time_horizon"] == "3 years"
        assert len(data["focus_areas"]) == 2

    def test_create_report_invalid_type(self, client):
        """Test creating a report with invalid report type returns 422."""
        email = "invalidtype@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"company_name": "Invalid Type Company", "report_type": "invalid_type"},
            headers=headers,
        )
        assert response.status_code == 422

    def test_create_report_missing_company_name(self, client):
        """Test creating a report without company name returns 422."""
        email = "missingname@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"report_type": "full_report"},
            headers=headers,
        )
        assert response.status_code == 422

    def test_create_report_empty_company_name(self, client):
        """Test creating a report with empty company name returns 422."""
        email = "emptyname@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"company_name": "", "report_type": "full_report"},
            headers=headers,
        )
        assert response.status_code == 422

    def test_create_report_unauthorized(self, client):
        """Test creating a report without authentication returns 401."""
        response = client.post(
            "/api/reports",
            json={"company_name": "Unauthorized Company", "report_type": "full_report"},
        )
        assert response.status_code == 401

    def test_create_report_focus_areas_max_items(self, client):
        """Test creating a report with maximum focus areas."""
        email = "maxfocus@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        focus_areas = [f"Focus Area {i}" for i in range(30)]
        response = client.post(
            "/api/reports",
            json={
                "company_name": "Max Focus Company",
                "focus_areas": focus_areas,
                "report_type": "full_report",
            },
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert len(data["focus_areas"]) == 30

    def test_create_report_too_many_focus_areas(self, client):
        """Test creating a report with more than 30 focus areas returns 422."""
        email = "toomanyfocus@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        focus_areas = [f"Focus Area {i}" for i in range(31)]
        response = client.post(
            "/api/reports",
            json={
                "company_name": "Too Many Focus Company",
                "focus_areas": focus_areas,
                "report_type": "full_report",
            },
            headers=headers,
        )
        assert response.status_code == 422


class TestListReports:
    """Tests for listing report requests."""

    def test_list_reports_empty(self, client):
        """Test listing reports when user has none."""
        email = "emptylist@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.get("/api/reports", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["items"] == []
        assert data["total"] == 0
        assert data["page"] == 1
        assert data["page_size"] == 20

    def test_list_reports_with_data(self, client):
        """Test listing reports when user has reports."""
        email = "listwithdata@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        # Create some reports
        for i in range(3):
            client.post(
                "/api/reports",
                json={"company_name": f"List Company {i}", "report_type": "full_report"},
                headers=headers,
            )

        response = client.get("/api/reports", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["total"] >= 3
        assert len(data["items"]) >= 3

    def test_list_reports_pagination(self, client):
        """Test pagination parameters."""
        email = "paginationtest@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        # Create 5 reports
        for i in range(5):
            client.post(
                "/api/reports",
                json={"company_name": f"Page Company {i}", "report_type": "full_report"},
                headers=headers,
            )

        # Get first page
        response = client.get("/api/reports?page=1&page_size=2", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 1
        assert data["page_size"] == 2
        assert len(data["items"]) == 2

        # Get second page
        response = client.get("/api/reports?page=2&page_size=2", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 2
        assert len(data["items"]) == 2

    def test_list_reports_status_filter(self, client):
        """Test filtering by status."""
        email = "statusfilter@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        # Create a report
        client.post(
            "/api/reports",
            json={"company_name": "Status Filter Company", "report_type": "full_report"},
            headers=headers,
        )

        # Filter by submitted status
        response = client.get("/api/reports?status=submitted", headers=headers)
        assert response.status_code == 200
        data = response.json()
        for item in data["items"]:
            assert item["status"] == "submitted"

    def test_list_reports_invalid_status(self, client):
        """Test filtering with invalid status returns 422."""
        email = "invalidstatus@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.get("/api/reports?status=invalid_status", headers=headers)
        assert response.status_code == 422

    def test_list_reports_unauthorized(self, client):
        """Test listing reports without authentication returns 401."""
        response = client.get("/api/reports")
        assert response.status_code == 401


class TestGetReport:
    """Tests for getting a single report."""

    def test_get_report_success(self, client):
        """Test getting a report by ID."""
        email = "getreport@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        # Create a report
        create_response = client.post(
            "/api/reports",
            json={"company_name": "Get Report Company", "report_type": "full_report"},
            headers=headers,
        )
        report_id = create_response.json()["id"]

        # Get the report
        response = client.get(f"/api/reports/{report_id}", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == report_id
        assert data["company"]["company_name"] == "Get Report Company"

    def test_get_report_not_found(self, client):
        """Test getting a nonexistent report returns 404."""
        email = "notfound@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        fake_id = str(uuid4())
        response = client.get(f"/api/reports/{fake_id}", headers=headers)
        assert response.status_code == 404

    def test_get_report_invalid_id(self, client):
        """Test getting a report with invalid ID returns 422."""
        email = "invalidid@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.get("/api/reports/not-a-uuid", headers=headers)
        assert response.status_code == 422

    def test_get_report_unauthorized(self, client):
        """Test getting a report without authentication returns 401."""
        fake_id = str(uuid4())
        response = client.get(f"/api/reports/{fake_id}")
        assert response.status_code == 401

    def test_get_report_cross_user(self, client):
        """Test getting another user's report returns 404."""
        # Create user1 and a report
        user1_email = "crossuser1@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": user1_email, "password": password})
        login1 = client.post("/api/auth/login", json={"email": user1_email, "password": password})
        token1 = login1.json()["access_token"]
        headers1 = {"Authorization": f"Bearer {token1}"}

        create_response = client.post(
            "/api/reports",
            json={"company_name": "Cross User Company", "report_type": "full_report"},
            headers=headers1,
        )
        report_id = create_response.json()["id"]

        # Create user2 and try to access user1's report
        user2_email = "crossuser2@example.com"
        client.post("/api/auth/signup", json={"email": user2_email, "password": password})
        login2 = client.post("/api/auth/login", json={"email": user2_email, "password": password})
        token2 = login2.json()["access_token"]
        headers2 = {"Authorization": f"Bearer {token2}"}

        response = client.get(f"/api/reports/{report_id}", headers=headers2)
        assert response.status_code == 404


class TestReportResponseSchema:
    """Tests for report response schema validation."""

    def test_response_has_required_fields(self, client):
        """Verify response includes all required fields."""
        email = "schemafields@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"company_name": "Schema Test Company", "report_type": "full_report"},
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()

        # Required fields
        assert "id" in data
        assert "company" in data
        assert "report_type" in data
        assert "status" in data
        assert "stages" in data
        assert "created_at" in data
        assert "updated_at" in data

        # Company required fields
        assert "id" in data["company"]
        assert "company_name" in data["company"]

        # Validate UUID format
        UUID(data["id"])
        UUID(data["company"]["id"])

        # Validate datetime format
        datetime.fromisoformat(data["created_at"].replace("Z", "+00:00"))
        datetime.fromisoformat(data["updated_at"].replace("Z", "+00:00"))

    def test_response_nullable_fields(self, client):
        """Verify nullable fields can be null."""
        email = "nullablefields@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"company_name": "Nullable Test Company", "report_type": "full_report"},
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()

        # These fields can be null
        assert data["reporting_period"] is None
        assert data["as_of_date"] is None
        assert data["time_horizon"] is None
        assert data["company"]["ticker"] is None
        assert data["company"]["country"] is None
        assert data["company"]["website"] is None
        assert data["company"]["sector"] is None

    def test_response_focus_areas_default_empty(self, client):
        """Verify focus_areas defaults to empty list."""
        email = "defaultfocus@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"company_name": "Default Focus Company", "report_type": "full_report"},
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["focus_areas"] == []
