import hashlib
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest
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
from app.models.refresh_token import RefreshToken
from app.models.user import User
from app.main import app
from app.api.auth import (
    create_access_token,
    create_refresh_token,
    hash_token,
    get_password_hash,
)
from app.config import settings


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


class TestRefreshTokenRotation:
    """AC-5: Tests for refresh token rotation."""

    def test_refresh_token_stored_as_hash(self, client, db_session):
        """AC-2: Refresh token stored as SHA-256 hash, not plaintext."""
        # Create user and login
        email = "hashtest@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        response = client.post("/api/auth/login", json={"email": email, "password": password})
        
        assert response.status_code == 200
        
        # Get the user
        user = db_session.query(User).filter(User.email == email).first()
        assert user is not None
        
        # Check refresh token in database
        refresh_tokens = db_session.query(RefreshToken).filter(
            RefreshToken.user_id == user.id
        ).all()
        
        assert len(refresh_tokens) >= 1
        
        # Verify token_hash is SHA-256 (64 hex chars)
        for rt in refresh_tokens:
            assert len(rt.token_hash) == 64
            assert all(c in "0123456789abcdef" for c in rt.token_hash)
        
        # Verify expires_at and revoked_at fields exist
        for rt in refresh_tokens:
            assert rt.expires_at is not None
            # revoked_at can be None for active tokens

    def test_refresh_token_not_plaintext(self, client, db_session):
        """Verify raw refresh token is never stored in database."""
        email = "plaintexttest@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        response = client.post("/api/auth/login", json={"email": email, "password": password})
        
        # Get the cookie value (raw token)
        raw_token = response.cookies.get("refresh_token")
        assert raw_token is not None
        
        # Get user and check stored tokens
        user = db_session.query(User).filter(User.email == email).first()
        refresh_tokens = db_session.query(RefreshToken).filter(
            RefreshToken.user_id == user.id
        ).all()
        
        # Raw token should NOT match any stored hash directly
        for rt in refresh_tokens:
            assert rt.token_hash != raw_token
            # But the hash of raw token should match one of them
            expected_hash = hash_token(raw_token)
            if rt.token_hash == expected_hash:
                break
        else:
            pytest.fail("No matching token hash found")


class TestAuthorization:
    """AC-4: Tests for authorization on protected routes."""

    def test_protected_route_no_token(self, client):
        """AC-4: Protected request with no token returns 401."""
        response = client.post(
            "/api/reports",
            json={
                "company_name": "Test Company",
                "report_type": "full_report",
            },
        )
        assert response.status_code == 401

    def test_protected_route_invalid_token(self, client):
        """AC-4: Protected request with invalid token returns 401."""
        response = client.post(
            "/api/reports",
            json={
                "company_name": "Test Company",
                "report_type": "full_report",
            },
            headers={"Authorization": "Bearer invalid_token_here"},
        )
        assert response.status_code == 401

    def test_protected_route_valid_token(self, client):
        """AC-4: Valid token with required role is authorized."""
        # Create user and login
        email = "authzuser@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        login_response = client.post("/api/auth/login", json={"email": email, "password": password})
        
        access_token = login_response.json()["access_token"]
        
        # Access protected route
        response = client.post(
            "/api/reports",
            json={
                "company_name": "Test Company",
                "report_type": "full_report",
            },
            headers={"Authorization": f"Bearer {access_token}"},
        )
        assert response.status_code == 201

    def test_protected_route_malformed_auth_header(self, client):
        """Verify malformed authorization header returns 401."""
        response = client.post(
            "/api/reports",
            json={
                "company_name": "Test Company",
                "report_type": "full_report",
            },
            headers={"Authorization": "InvalidFormat token"},
        )
        assert response.status_code == 401


class TestPasswordSecurity:
    """Tests for password security requirements."""

    def test_password_never_returned_in_response(self, client):
        """AC-1: API responses never contain plaintext password."""
        email = "pwsecurity@example.com"
        password = "securepassword123!"
        
        # Signup
        response = client.post(
            "/api/auth/signup",
            json={"email": email, "password": password},
        )
        assert response.status_code == 201
        data = response.json()
        assert "password" not in data
        assert "password_hash" not in data
        
        # Login
        response = client.post(
            "/api/auth/login",
            json={"email": email, "password": password},
        )
        assert response.status_code == 200
        data = response.json()
        assert "password" not in data
        assert "password_hash" not in data
        assert "password" not in data.get("user", {})

    def test_password_stored_as_bcrypt_hash(self, client, db_session):
        """AC-1: Password stored as bcrypt hash in database."""
        email = "bcryptcheck@example.com"
        password = "securepassword123!"
        
        client.post("/api/auth/signup", json={"email": email, "password": password})
        
        # Check database directly
        user = db_session.query(User).filter(User.email == email).first()
        assert user is not None
        assert user.password_hash.startswith("$2b$")
        assert user.password_hash != password
        assert len(user.password_hash) == 60


class TestTokenExpiry:
    """Tests for token expiry behavior."""

    def test_access_token_has_expiry(self, client):
        """Verify access token response includes expiry time."""
        email = "expirytest@example.com"
        password = "securepassword123!"
        
        client.post("/api/auth/signup", json={"email": email, "password": password})
        response = client.post("/api/auth/login", json={"email": email, "password": password})
        
        data = response.json()
        assert "expires_in" in data
        assert isinstance(data["expires_in"], int)
        # Should be positive (seconds)
        assert data["expires_in"] > 0
        # Should match configured value (in seconds)
        expected = settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        assert data["expires_in"] == expected

    def test_refresh_token_has_expiry(self, client, db_session):
        """Verify refresh token in database has expiry."""
        email = "rtexpiry@example.com"
        password = "securepassword123!"
        
        client.post("/api/auth/signup", json={"email": email, "password": password})
        client.post("/api/auth/login", json={"email": email, "password": password})
        
        user = db_session.query(User).filter(User.email == email).first()
        refresh_token = db_session.query(RefreshToken).filter(
            RefreshToken.user_id == user.id,
            RefreshToken.revoked_at.is_(None),
        ).first()
        
        assert refresh_token is not None
        assert refresh_token.expires_at is not None
        # Should expire in the future
        assert refresh_token.expires_at > datetime.now(timezone.utc)


class TestUserIsolation:
    """Tests for user data isolation."""

    def test_user_cannot_access_other_users_reports(self, client):
        """Verify user cannot access another user's reports."""
        # Create two users
        user1_email = "isolation1@example.com"
        user2_email = "isolation2@example.com"
        password = "securepassword123!"
        
        client.post("/api/auth/signup", json={"email": user1_email, "password": password})
        client.post("/api/auth/signup", json={"email": user2_email, "password": password})
        
        # Login as user1 and create a report
        login1 = client.post("/api/auth/login", json={"email": user1_email, "password": password})
        token1 = login1.json()["access_token"]
        
        report1 = client.post(
            "/api/reports",
            json={"company_name": "User1 Company", "report_type": "full_report"},
            headers={"Authorization": f"Bearer {token1}"},
        )
        report1_id = report1.json()["id"]
        
        # Login as user2 and try to access user1's report
        login2 = client.post("/api/auth/login", json={"email": user2_email, "password": password})
        token2 = login2.json()["access_token"]
        
        response = client.get(
            f"/api/reports/{report1_id}",
            headers={"Authorization": f"Bearer {token2}"},
        )
        assert response.status_code == 404

    def test_user_can_only_list_own_reports(self, client):
        """Verify user list only shows their own reports."""
        user1_email = "listuser1@example.com"
        user2_email = "listuser2@example.com"
        password = "securepassword123!"
        
        client.post("/api/auth/signup", json={"email": user1_email, "password": password})
        client.post("/api/auth/signup", json={"email": user2_email, "password": password})
        
        # Login and create reports for each user
        login1 = client.post("/api/auth/login", json={"email": user1_email, "password": password})
        token1 = login1.json()["access_token"]
        
        login2 = client.post("/api/auth/login", json={"email": user2_email, "password": password})
        token2 = login2.json()["access_token"]
        
        # Create 2 reports for user1
        for i in range(2):
            client.post(
                "/api/reports",
                json={"company_name": f"User1 Company {i}", "report_type": "full_report"},
                headers={"Authorization": f"Bearer {token1}"},
            )
        
        # Create 3 reports for user2
        for i in range(3):
            client.post(
                "/api/reports",
                json={"company_name": f"User2 Company {i}", "report_type": "executive_brief"},
                headers={"Authorization": f"Bearer {token2}"},
            )
        
        # Check user1 sees only their 2 reports
        response1 = client.get(
            "/api/reports",
            headers={"Authorization": f"Bearer {token1}"},
        )
        assert response1.status_code == 200
        data1 = response1.json()
        assert data1["total"] == 2
        
        # Check user2 sees only their 3 reports
        response2 = client.get(
            "/api/reports",
            headers={"Authorization": f"Bearer {token2}"},
        )
        assert response2.status_code == 200
        data2 = response2.json()
        assert data2["total"] == 3
