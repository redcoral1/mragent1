import pytest
from fastapi.testclient import TestClient

from app.database import init_db
from app.main import app


@pytest.fixture(scope="module")
def client():
    """Create a test client."""
    init_db()
    with TestClient(app) as c:
        yield c


class TestReportJourney:
    """End-to-end tests for the report request journey."""

    def test_full_journey_signup_to_report(self, client):
        """Test complete journey from signup to creating and viewing a report."""
        # Step 1: Sign up
        email = "journeyuser@example.com"
        password = "securepassword123!"
        signup_response = client.post(
            "/api/auth/signup",
            json={"email": email, "password": password},
        )
        assert signup_response.status_code == 201
        user_data = signup_response.json()
        assert user_data["email"] == email
        assert user_data["role"] == "user"
        assert "password" not in user_data
        assert "password_hash" not in user_data

        # Step 2: Login
        login_response = client.post(
            "/api/auth/login",
            json={"email": email, "password": password},
        )
        assert login_response.status_code == 200
        login_data = login_response.json()
        access_token = login_data["access_token"]
        assert access_token is not None
        assert login_data["token_type"] == "bearer"
        assert login_data["user"]["email"] == email
        assert "refresh_token" in login_response.cookies

        # Step 3: Create a report request
        headers = {"Authorization": f"Bearer {access_token}"}
        create_response = client.post(
            "/api/reports",
            json={
                "company_name": "Journey Test Company",
                "report_type": "full_report",
                "ticker": "JTC",
                "country": "United States",
                "sector": "Technology",
                "focus_areas": ["Financial Performance", "Market Position"],
            },
            headers=headers,
        )
        assert create_response.status_code == 201
        report_data = create_response.json()
        assert report_data["company"]["company_name"] == "Journey Test Company"
        assert report_data["report_type"] == "full_report"
        assert report_data["status"] == "submitted"
        assert len(report_data["stages"]) == 6
        report_id = report_data["id"]

        # Step 4: List reports
        list_response = client.get("/api/reports", headers=headers)
        assert list_response.status_code == 200
        list_data = list_response.json()
        assert list_data["total"] >= 1
        assert any(r["id"] == report_id for r in list_data["items"])

        # Step 5: Get specific report
        get_response = client.get(f"/api/reports/{report_id}", headers=headers)
        assert get_response.status_code == 200
        get_data = get_response.json()
        assert get_data["id"] == report_id
        assert get_data["company"]["company_name"] == "Journey Test Company"

        # Step 6: Logout
        logout_response = client.post("/api/auth/logout")
        assert logout_response.status_code == 204

    def test_multiple_reports_for_user(self, client):
        """Test creating and listing multiple reports for a user."""
        # Sign up and login
        email = "multiplereports@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        # Create multiple reports
        report_ids = []
        for i in range(3):
            response = client.post(
                "/api/reports",
                json={
                    "company_name": f"Company {i}",
                    "report_type": "executive_brief" if i % 2 == 0 else "full_report",
                },
                headers=headers,
            )
            assert response.status_code == 201
            report_ids.append(response.json()["id"])

        # List all reports
        list_response = client.get("/api/reports", headers=headers)
        assert list_response.status_code == 200
        list_data = list_response.json()
        assert list_data["total"] >= 3

        # Verify all created reports are in the list
        listed_ids = [r["id"] for r in list_data["items"]]
        for rid in report_ids:
            assert rid in listed_ids

    def test_report_with_all_optional_fields(self, client):
        """Test creating a report with all optional fields populated."""
        email = "allfields@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={
                "company_name": "Full Fields Company",
                "ticker": "FFC",
                "country": "United Kingdom",
                "website": "https://www.fullfields.example.com",
                "sector": "Financial Services",
                "reporting_period": "FY2024",
                "as_of_date": "2024-12-31",
                "time_horizon": "5 years",
                "focus_areas": ["Revenue Growth", "Profit Margins", "Market Share"],
                "report_type": "full_report",
            },
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["company"]["company_name"] == "Full Fields Company"
        assert data["company"]["ticker"] == "FFC"
        assert data["company"]["country"] == "United Kingdom"
        assert data["company"]["website"] == "https://www.fullfields.example.com"
        assert data["company"]["sector"] == "Financial Services"
        assert data["reporting_period"] == "FY2024"
        assert data["as_of_date"] == "2024-12-31"
        assert data["time_horizon"] == "5 years"
        assert len(data["focus_areas"]) == 3
        assert data["report_type"] == "full_report"

    def test_report_stages_initialized_correctly(self, client):
        """Verify all six stages are initialized with not_started status."""
        email = "stagesinit@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        response = client.post(
            "/api/reports",
            json={"company_name": "Stages Test Company", "report_type": "executive_brief"},
            headers=headers,
        )
        assert response.status_code == 201
        data = response.json()

        # Verify six stages
        assert len(data["stages"]) == 6

        # Verify stage names
        stage_names = [s["name"] for s in data["stages"]]
        expected_names = [
            "planning",
            "source_collection",
            "extraction",
            "analysis",
            "verification",
            "report_generation",
        ]
        assert stage_names == expected_names

        # Verify all stages start as not_started
        for stage in data["stages"]:
            assert stage["status"] == "not_started"

    def test_cross_user_isolation_journey(self, client):
        """Verify users cannot access each other's reports in a full journey."""
        # Create two users
        user1_email = "isolation1@example.com"
        user2_email = "isolation2@example.com"
        password = "securepassword123!"

        client.post("/api/auth/signup", json={"email": user1_email, "password": password})
        client.post("/api/auth/signup", json={"email": user2_email, "password": password})

        # Login as user1
        login1 = client.post("/api/auth/login", json={"email": user1_email, "password": password})
        token1 = login1.json()["access_token"]
        headers1 = {"Authorization": f"Bearer {token1}"}

        # Login as user2
        login2 = client.post("/api/auth/login", json={"email": user2_email, "password": password})
        token2 = login2.json()["access_token"]
        headers2 = {"Authorization": f"Bearer {token2}"}

        # User1 creates a report
        report1 = client.post(
            "/api/reports",
            json={"company_name": "User1 Company", "report_type": "full_report"},
            headers=headers1,
        )
        assert report1.status_code == 201
        report1_id = report1.json()["id"]

        # User2 creates a report
        report2 = client.post(
            "/api/reports",
            json={"company_name": "User2 Company", "report_type": "executive_brief"},
            headers=headers2,
        )
        assert report2.status_code == 201
        report2_id = report2.json()["id"]

        # User2 cannot access User1's report
        response = client.get(f"/api/reports/{report1_id}", headers=headers2)
        assert response.status_code == 404

        # User1 cannot access User2's report
        response = client.get(f"/api/reports/{report2_id}", headers=headers1)
        assert response.status_code == 404

        # User1 can access their own report
        response = client.get(f"/api/reports/{report1_id}", headers=headers1)
        assert response.status_code == 200

        # User2 can access their own report
        response = client.get(f"/api/reports/{report2_id}", headers=headers2)
        assert response.status_code == 200

    def test_pagination_journey(self, client):
        """Test pagination of reports list."""
        email = "pagination@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        access_token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {access_token}"}

        # Create 25 reports
        for i in range(25):
            client.post(
                "/api/reports",
                json={"company_name": f"Pagination Company {i}", "report_type": "full_report"},
                headers=headers,
            )

        # Get first page
        response = client.get("/api/reports?page=1&page_size=10", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 1
        assert data["page_size"] == 10
        assert len(data["items"]) == 10
        assert data["total"] >= 25

        # Get second page
        response = client.get("/api/reports?page=2&page_size=10", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 2
        assert len(data["items"]) == 10

        # Get third page
        response = client.get("/api/reports?page=3&page_size=10", headers=headers)
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 3
        # May have fewer items
        assert len(data["items"]) <= 10
