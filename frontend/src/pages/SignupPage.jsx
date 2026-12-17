import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import * as api from '../services/api.js';

export default function SignupPage() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({ email: '', password: '', confirm_password: '' });
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
       ...prev,
       [name]: type === "checkbox" ? checked : value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');
    const email = formData.email.trim();
    if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setError('Enter a valid email address.');
      return;
    }
    if (formData.password.length < 12 || formData.password.length > 128) {
      setError('Password must be between 12 and 128 characters.');
      return;
    }
    if (formData.password !== formData.confirm_password) {
      setError('The passwords do not match.');
      return;
    }
    setSubmitting(true);
    try {
      await api.signup({ email, password: formData.password });
      setSuccess('Your account is ready. Sign in to continue.');
      window.setTimeout(() => navigate('/login', { replace: true }), 700);
    } catch (submitError) {
      setError(submitError.message || 'Account creation failed. Try again.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <main className="page-wrap auth-page">
      <header className="page-heading"><div><p className="eyebrow">Research workspace</p><h1 className="page-title">Create account</h1><p className="page-intro">Create a secure account for your research workspace.</p></div></header>
      <section className="panel auth-panel">
        <form onSubmit={handleSubmit} noValidate data-testid="signup-form">
          <label className="field" htmlFor="signup-email">Email
            <input id="signup-email" name="email" type="email" autoComplete="email" maxLength="254" value={formData.email} onChange={handleChange} required data-testid="signup-email" />
          </label>
          <label className="field" htmlFor="signup-password">Password <span className="field-hint">12–128 characters</span>
            <input id="signup-password" name="password" type="password" autoComplete="new-password" minLength="12" maxLength="128" value={formData.password} onChange={handleChange} required data-testid="signup-password" />
          </label>
          <label className="field" htmlFor="signup-confirm-password">Confirm password
            <input id="signup-confirm-password" name="confirm_password" type="password" autoComplete="new-password" value={formData.confirm_password} onChange={handleChange} required data-testid="signup-confirm-password" />
          </label>
          {error && <p className="form-error" role="alert" data-testid="signup-error">{error}</p>}
          {success && <p className="success-message" role="status" data-testid="signup-success">{success}</p>}
          <button className="primary-button full-button" type="submit" disabled={submitting} data-testid="signup-submit">{submitting ? 'Creating account…' : 'Create account'}</button>
        </form>
        <p className="auth-footnote">Already registered? <Link to="/login">Sign in</Link></p>
      </section>
    </main>
  );
}
