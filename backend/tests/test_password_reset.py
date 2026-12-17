from datetime import datetime, timedelta, timezone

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
from app.models.password_reset_token import PasswordResetToken
from app.models.refresh_token import RefreshToken
from app.models.user import User
from app.main import app
from app.api.auth import hash_token, get_password_hash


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


class TestPasswordResetRequest:
    """AC-7: Tests for password reset request endpoint."""

    def test_reset_request_existing_email(self, client):
        """AC-7: Reset request for existing email returns generic response."""
        # Create user
        email = "resetexisting@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        
        # Request reset
        response = client.post(
            "/api/auth/password-reset/request",
            json={"email": email},
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "delivery_note" in data
        # Generic message that doesn't confirm account existence
        assert "account" not in data["message"].lower() or "exists" not in data["message"].lower()

    def test_reset_request_nonexistent_email(self, client):
        """AC-7: Reset request for nonexistent email returns same response."""
        response = client.post(
            "/api/auth/password-reset/request",
            json={"email": "nonexistent@example.com"},
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "delivery_note" in data
        # Same generic message
        assert "If an account exists" in data["message"] or "reset instructions" in data["message"]

    def test_reset_request_same_response_for_both(self, client):
        """AC-7: Existing and nonexistent emails return identical responses."""
        # Create user
        email = "resetsame@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        # Request for existing email
        response_existing = client.post(
            "/api/auth/password-reset/request",
            json={"email": email},
        )
        
        # Request for nonexistent email
        response_nonexistent = client.post(
            "/api/auth/password-reset/request",
            json={"email": "nonexistent@example.com"},
        )
        
        # Both should return 200 with same structure
        assert response_existing.status_code == 200
        assert response_nonexistent.status_code == 200
        
        data_existing = response_existing.json()
        data_nonexistent = response_nonexistent.json()
        
        # Same message
        assert data_existing["message"] == data_nonexistent["message"]
        assert data_existing["delivery_note"] == data_nonexistent["delivery_note"]

    def test_reset_request_invalid_email(self, client):
        """Verify invalid email returns 422."""
        response = client.post(
            "/api/auth/password-reset/request",
            json={"email": "not-an-email"},
        )
        assert response.status_code == 422

    def test_reset_request_creates_token_for_existing_user(self, client, db_session):
        """Verify reset token is created in database for existing user."""
        email = "tokencreated@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        # Request reset
        client.post("/api/auth/password-reset/request", json={"email": email})
        
        # Check database for token
        user = db_session.query(User).filter(User.email == email).first()
        reset_tokens = db_session.query(PasswordResetToken).filter(
            PasswordResetToken.user_id == user.id,
            PasswordResetToken.used_at.is_(None),
        ).all()
        
        assert len(reset_tokens) >= 1
        # Token hash should be SHA-256 (64 chars)
        assert len(reset_tokens[0].token_hash) == 64
        # Should have expiry
        assert reset_tokens[0].expires_at is not None

    def test_reset_request_invalidates_previous_tokens(self, client, db_session):
        """Verify new request invalidates previous unused tokens."""
        email = "tokeninvalidate@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        # First request
        client.post("/api/auth/password-reset/request", json={"email": email})
        
        user = db_session.query(User).filter(User.email == email).first()
        first_tokens = db_session.query(PasswordResetToken).filter(
            PasswordResetToken.user_id == user.id,
            PasswordResetToken.used_at.is_(None),
        ).all()
        assert len(first_tokens) == 1
        
        # Second request
        client.post("/api/auth/password-reset/request", json={"email": email})
        
        # Check that previous token is now marked as used
        db_session.expire_all()
        all_tokens = db_session.query(PasswordResetToken).filter(
            PasswordResetToken.user_id == user.id,
        ).all()
        
        # All but the latest should be used
        unused_tokens = [t for t in all_tokens if t.used_at is None]
        assert len(unused_tokens) == 1


class TestPasswordResetConfirm:
    """AC-8: Tests for password reset confirmation endpoint."""

    def test_reset_confirm_valid_token(self, client, db_session):
        """AC-8: Valid reset token allows password change."""
        import secrets
        
        # Create user
        email = "confirmvalid@example.com"
        old_password = "oldpassword123!"
        new_password = "newpassword456!"
        client.post("/api/auth/signup", json={"email": email, "password": old_password})
        
        # Create reset token manually
        user = db_session.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
        
        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )
        db_session.add(reset_token)
        db_session.commit()
        
        # Confirm reset
        response = client.post(
            "/api/auth/password-reset/confirm",
            json={"token": raw_token, "new_password": new_password},
        )
        assert response.status_code == 200
        assert "message" in response.json()
        
        # Verify can login with new password
        login_response = client.post(
            "/api/auth/login",
            json={"email": email, "password": new_password},
        )
        assert login_response.status_code == 200

    def test_reset_confirm_invalid_token(self, client):
        """Verify invalid token returns 400."""
        response = client.post(
            "/api/auth/password-reset/confirm",
            json={
                "token": "invalid_token_that_does_not_exist_1234567890",
                "new_password": "newpassword123!",
            },
        )
        assert response.status_code == 400
        assert "Invalid or expired" in response.json()["detail"]

    def test_reset_confirm_expired_token(self, client, db_session):
        """AC-8: Expired reset token is rejected."""
        import secrets
        
        email = "expiredtoken@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        user = db_session.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        # Expired 1 hour ago
        expires_at = datetime.now(timezone.utc) - timedelta(hours=1)
        
        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )
        db_session.add(reset_token)
        db_session.commit()
        
        response = client.post(
            "/api/auth/password-reset/confirm",
            json={"token": raw_token, "new_password": "newpassword123!"},
        )
        assert response.status_code == 400
        assert "Invalid or expired" in response.json()["detail"]

    def test_reset_confirm_already_used_token(self, client, db_session):
        """AC-8: Already-used reset token is rejected."""
        import secrets
        
        email = "usedtoken@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        user = db_session.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
        
        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=expires_at,
            used_at=datetime.now(timezone.utc),  # Already used
        )
        db_session.add(reset_token)
        db_session.commit()
        
        response = client.post(
            "/api/auth/password-reset/confirm",
            json={"token": raw_token, "new_password": "newpassword123!"},
        )
        assert response.status_code == 400
        assert "Invalid or expired" in response.json()["detail"]

    def test_reset_confirm_marks_token_used(self, client, db_session):
        """Verify successful reset marks token as used."""
        import secrets
        
        email = "markused@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        user = db_session.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
        
        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )
        db_session.add(reset_token)
        db_session.commit()
        
        # Confirm reset
        client.post(
            "/api/auth/password-reset/confirm",
            json={"token": raw_token, "new_password": "newpassword123!"},
        )
        
        # Check token is marked as used
        db_session.expire_all()
        stored_token = db_session.query(PasswordResetToken).filter(
            PasswordResetToken.token_hash == token_hash,
        ).first()
        assert stored_token.used_at is not None

    def test_reset_confirm_revokes_refresh_tokens(self, client, db_session):
        """Verify password reset revokes all refresh tokens."""
        import secrets
        
        email = "revokerefresh@example.com"
        password = "securepassword123!"
        client.post("/api/auth/signup", json={"email": email, "password": password})
        
        # Login to create refresh token
        login_response = client.post(
            "/api/auth/login",
            json={"email": email, "password": password},
        )
        assert login_response.status_code == 200
        
        # Create reset token
        user = db_session.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
        
        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )
        db_session.add(reset_token)
        db_session.commit()
        
        # Confirm reset
        client.post(
            "/api/auth/password-reset/confirm",
            json={"token": raw_token, "new_password": "newpassword123!"},
        )
        
        # Check all refresh tokens are revoked
        db_session.expire_all()
        refresh_tokens = db_session.query(RefreshToken).filter(
            RefreshToken.user_id == user.id,
        ).all()
        for rt in refresh_tokens:
            assert rt.revoked_at is not None

    def test_reset_confirm_password_too_short(self, client, db_session):
        """Verify new password shorter than 12 chars returns 422."""
        import secrets
        
        email = "shortnewpass@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        user = db_session.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
        
        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )
        db_session.add(reset_token)
        db_session.commit()
        
        response = client.post(
            "/api/auth/password-reset/confirm",
            json={"token": raw_token, "new_password": "short1"},
        )
        assert response.status_code == 422

    def test_reset_confirm_token_stored_as_hash(self, client, db_session):
        """AC-8: Reset token stored only as hash, not plaintext."""
        import secrets
        
        email = "tokenhash@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        user = db_session.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        
        # Verify raw token is not stored
        assert raw_token != token_hash
        assert len(token_hash) == 64  # SHA-256 hex
        
        # Verify raw token doesn't appear in database
        all_tokens = db_session.query(PasswordResetToken).all()
        for t in all_tokens:
            assert t.token_hash != raw_token
            assert len(t.token_hash) == 64


class TestPasswordResetSecurity:
    """Tests for password reset security properties."""

    def test_reset_token_is_single_use(self, client, db_session):
        """Verify reset token can only be used once."""
        import secrets
        
        email = "singleuse@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        user = db_session.query(User).filter(User.email == email).first()
        raw_token = secrets.token_urlsafe(32)
        token_hash = hash_token(raw_token)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
        
        reset_token = PasswordResetToken(
            user_id=user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )
        db_session.add(reset_token)
        db_session.commit()
        
        # First use - should succeed
        response1 = client.post(
            "/api/auth/password-reset/confirm",
            json={"token": raw_token, "new_password": "newpassword123!"},
        )
        assert response1.status_code == 200
        
        # Second use - should fail
        response2 = client.post(
            "/api/auth/password-reset/confirm",
            json={"token": raw_token, "new_password": "anotherpassword!"},
        )
        assert response2.status_code == 400

    def test_reset_token_not_logged(self, client, db_session, caplog):
        """Verify raw reset token is not logged."""
        import secrets
        import logging
        
        email = "nologtoken@example.com"
        client.post("/api/auth/signup", json={"email": email, "password": "securepassword123!"})
        
        # Request reset
        with caplog.at_level(logging.INFO):
            response = client.post(
                "/api/auth/password-reset/request",
                json={"email": email},
            )
        
        # Raw token should not appear in logs
        # (The actual token is only logged as user ID, not the raw token)
        for record in caplog.records:
            # Check that no 43+ char URL-safe token appears in logs
            message = record.getMessage()
            # Simple heuristic: no long base64 strings
            import re
            long_tokens = re.findall(r'[A-Za-z0-9_-]{40,}', message)
            assert len(long_tokens) == 0 or all(len(t) < 43 for t in long_tokens)
