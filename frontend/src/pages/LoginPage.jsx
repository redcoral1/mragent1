import React, { useState } from 'react';
import { Link, Navigate, useLocation, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext.jsx';

export default function LoginPage() {
  const { accessToken, signIn } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const [formData, setFormData] = useState({ email: '', password: '' });
  const [error, setError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    if (!formData.email.trim() || !formData.password) {
      setError('Enter your email and password.');
      return;
    }

    setSubmitting(true);
    try {
      await signIn({ email: formData.email.trim(), password: formData.password });
      navigate(location.state?.from || '/', { replace: true });
    } catch (submitError) {
      setError(submitError?.message || 'Sign in failed. Try again.');
    } finally {
      setSubmitting(false);
    }
  };

  if (accessToken) {
    return <Navigate to="/" replace />;
  }

  return (
    <main className="page-wrap auth-page">
      <header className="page-heading">
        <div>
          <p className="eyebrow">Research workspace</p>
          <h1 className="page-title">Sign in</h1>
          <p className="page-intro">Access your company research requests.</p>
        </div>
      </header>
      <section className="panel auth-panel">
        <form onSubmit={handleSubmit} noValidate data-testid="login-form">
          <label className="field" htmlFor="login-email">
            Email
            <input
              id="login-email"
              name="email"
              type="email"
              autoComplete="email"
              maxLength="254"
              value={formData.email}
              onChange={handleChange}
              required
              data-testid="login-email"
            />
          </label>
          <label className="field" htmlFor="login-password">
            Password
            <input
              id="login-password"
              name="password"
              type="password"
              autoComplete="current-password"
              maxLength="128"
              value={formData.password}
              onChange={handleChange}
              required
              data-testid="login-password"
            />
          </label>
          {error && <p className="form-error" role="alert" data-testid="login-error">{error}</p>}
          <button
            className="primary-button full-button"
            type="submit"
            disabled={submitting}
            data-testid="login-submit"
          >
            {submitting ? 'Signing in…' : 'Sign in'}
          </button>
        </form>
        <div className="auth-links">
          <Link to="/password-reset">Forgot password?</Link>
          <span>
            New to MRAgent1? <Link to="/signup">Create an account</Link>
          </span>
        </div>
      </section>
    </main>
  );
}
