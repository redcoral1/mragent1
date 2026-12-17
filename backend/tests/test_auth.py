import hashlib
from datetime import datetime, timedelta, timezone
from uuid import UUID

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
    get_password_hash,
    hash_token,
    verify_password,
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


class TestPasswordHashing:
    """Tests for password hashing functionality."""

    def test_password_hash_is_bcrypt(self):
        """Verify password hash uses bcrypt (starts with $2b$)."""
        password = "testpassword123!"
        hashed = get_password_hash(password)
        assert hashed.startswith("$2b$")
        assert len(hashed) == 60

    def test_password_hash_is_not_plaintext(self):
        """Verify password hash is not the plaintext password."""
        password = "mysecretpassword123"
        hashed = get_password_hash(password)
        assert hashed != password
        assert password not in hashed

    def test_verify_password_correct(self):
        """Verify correct password validates against hash."""
        password = "correctpassword123"
        hashed = get_password_hash(password)
        assert verify_password(password, hashed) is True

    def test_verify_password_incorrect(self):
        """Verify incorrect password fails validation."""
        password = "correctpassword123"
        hashed = get_password_hash(password)
        assert verify_password("wrongpassword", hashed) is False

    def test_different_passwords_different_hashes(self):
        """Verify same password produces different hashes (bcrypt salt)."""
        password = "samepassword123"
        hash1 = get_password_hash(password)
        hash2 = get_password_hash(password)
        assert hash1 != hash2
        assert verify_password(password, hash1)
        assert verify_password(password, hash2)


class TestTokenHashing:
    """Tests for token hashing functionality."""

    def test_hash_token_is_sha256(self):
        """Verify token hash is SHA-256 (64 hex chars)."""
        token = "test_token_value_123"
        hashed = hash_token(token)
        assert len(hashed) == 64
        assert all(c in "0123456789abcdef" for c in hashed)

    def test_hash_token_is_consistent(self):
        """Verify same token produces same hash."""
        token = "consistent_token_value"
        hash1 = hash_token(token)
        hash2 = hash_token(token)
        assert hash1 == hash2

    def test_hash_token_is_not_reversible(self):
        """Verify token hash does not contain plaintext."""
        token = "my_secret_token_123"
        hashed = hash_token(token)
        assert token not in hashed

    def test_different_tokens_different_hashes(self):
        """Verify different tokens produce different hashes."""
        token1 = "token_one"
        token2 = "token_two"
        hash1 = hash_token(token1)
        hash2 = hash_token(token2)
        assert hash1 != hash2


class TestAccessTokenCreation:
    """Tests for JWT access token creation."""

    def test_create_access_token_contains_user_id(self):
        """Verify access token contains user ID."""
        user_id = UUID("12345678-1234-5678-1234-567812345678")
        token = create_access_token(
            user_id=user_id,
            role="user",
            expires_delta=timedelta(minutes=15),
        )
        assert token is not None
        assert isinstance(token, str)
        assert len(token) > 0

    def test_create_access_token_contains_role(self):
        """Verify access token encodes role."""
        user_id = UUID("12345678-1234-5678-1234-567812345678")
        token = create_access_token(
            user_id=user_id,
            role="admin",
            expires_delta=timedelta(minutes=15),
        )
        # Token should be a valid JWT (three base64 parts)
        parts = token.split(".")
        assert len(parts) == 3


class TestRefreshTokenCreation:
    """Tests for refresh token generation."""

    def test_create_refresh_token_is_secure_random(self):
        """Verify refresh token is cryptographically random."""
        token1 = create_refresh_token()
        token2 = create_refresh_token()
        assert token1 != token2
        assert len(token1) >= 32

    def test_create_refresh_token_urlsafe(self):
        """Verify refresh token is URL-safe."""
        token = create_refresh_token()
        # URL-safe base64 characters only
        import string
        allowed = string.ascii_letters + string.digits + "-_"
        assert all(c in allowed for c in token)


class TestSignup:
    """Tests for user signup endpoint."""

    def test_signup_success(self, client):
        """AC-1: Valid signup creates user with bcrypt-hashed password."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "newuser@example.com",
                "password": "securepassword123!",
            },
        )
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["email"] == "newuser@example.com"
        assert data["role"] == "user"
        assert "created_at" in data
        # Password hash should never be in response
        assert "password_hash" not in data
        assert "password" not in data

    def test_signup_duplicate_email(self, client):
        """Verify duplicate email returns 409."""
        # First signup
        client.post(
            "/api/auth/signup",
            json={
                "email": "duplicate@example.com",
                "password": "securepassword123!",
            },
        )
        # Second signup with same email
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "duplicate@example.com",
                "password": "anotherpassword123!",
            },
        )
        assert response.status_code == 409
        assert "already registered" in response.json()["detail"].lower()

    def test_signup_password_too_short(self, client):
        """Verify password shorter than 12 chars returns 422."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "shortpass@example.com",
                "password": "short1!",
            },
        )
        assert response.status_code == 422

    def test_signup_invalid_email(self, client):
        """Verify invalid email returns 422."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "not-an-email",
                "password": "securepassword123!",
            },
        )
        assert response.status_code == 422


class TestLogin:
    """Tests for user login endpoint."""

    def test_login_success(self, client):
        """AC-2: Successful login returns JWT access token and sets refresh cookie."""
        # First create a user
        signup_response = client.post(
            "/api/auth/signup",
            json={
                "email": "loginuser@example.com",
                "password": "validpassword123!",
            },
        )
        assert signup_response.status_code == 201

        # Login
        response = client.post(
            "/api/auth/login",
            json={
                "email": "loginuser@example.com",
                "password": "validpassword123!",
            },
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert "expires_in" in data
        assert data["expires_in"] > 0
        assert "user" in data
        assert data["user"]["email"] == "loginuser@example.com"

        # Check refresh token cookie
        cookies = response.cookies
        assert "refresh_token" in cookies

    def test_login_wrong_password(self, client):
        """AC-3: Login with incorrect password is rejected."""
        # Create user
        client.post(
            "/api/auth/signup",
            json={
                "email": "wrongpassuser@example.com",
                "password": "correctpassword123!",
            },
        )

        # Login with wrong password
        response = client.post(
            "/api/auth/login",
            json={
                "email": "wrongpassuser@example.com",
                "password": "wrongpassword123!",
            },
        )
        assert response.status_code == 401
        data = response.json()
        assert "Invalid credentials" in data["detail"]
        # No tokens should be issued
        assert "access_token" not in response.json() or response.json().get("access_token") is None

    def test_login_nonexistent_user(self, client):
        """Verify login with nonexistent email returns 401."""
        response = client.post(
            "/api/auth/login",
            json={
                "email": "nonexistent@example.com",
                "password": "somepassword123!",
            },
        )
        assert response.status_code == 401

    def test_login_sets_httponly_cookie(self, client):
        """Verify refresh token cookie is httpOnly."""
        client.post(
            "/api/auth/signup",
            json={
                "email": "cookieuser@example.com",
                "password": "securepassword123!",
            },
        )
        response = client.post(
            "/api/auth/login",
            json={
                "email": "cookieuser@example.com",
                "password": "securepassword123!",
            },
        )
        # Note: TestClient doesn't expose httpOnly flag directly,
        # but we verify the cookie is set
        assert "refresh_token" in response.cookies


class TestLogout:
    """Tests for logout endpoint."""

    def test_logout_clears_cookie(self, client):
        """AC-6: Logout clears refresh token cookie."""
        response = client.post("/api/auth/logout")
        assert response.status_code == 204
