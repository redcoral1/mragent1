import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import * as api from '../services/api.js';

export default function PasswordResetPage() {
  const [formData, setFormData] = useState({ email: '', token: '', new_password: '' });
  const [requestResult, setRequestResult] = useState(null);
  const [confirmResult, setConfirmResult] = useState('');
  const [error, setError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
       ...prev,
       [name]: type === "checkbox" ? checked : value,
    }));
  };

  const handleRequest = async (e) => {
    e.preventDefault();
    setError('');
    setRequestResult(null);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email.trim())) {
      setError('Enter a valid email address.');
      return;
    }
    setSubmitting(true);
    try {
      const result = await api.requestPasswordReset({ email: formData.email.trim() });
      setRequestResult(result);
    } catch (requestError) {
      setError(requestError.message || 'Unable to submit the reset request.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleConfirm = async (e) => {
    e.preventDefault();
    setError('');
    setConfirmResult('');
    if (formData.token.trim().length < 32 || formData.token.trim().length > 512) {
      setError('Enter the reset token supplied to you (32–512 characters).');
      return;
    }
    if (formData.new_password.length < 12 || formData.new_password.length > 128) {
      setError('New password must be between 12 and 128 characters.');
      return;
    }
    setSubmitting(true);
    try {
      const result = await api.confirmPasswordReset({ token: formData.token.trim(), new_password: formData.new_password });
      setConfirmResult(result?.message || 'Password reset completed.');
      setFormData((prev) => ({ ...prev, token: '', new_password: '' }));
    } catch (confirmError) {
      setError(confirmError.message || 'Unable to reset the password.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <main className="page-wrap auth-page">
      <header className="page-heading"><div><p className="eyebrow">Account recovery</p><h1 className="page-title">Reset password</h1><p className="page-intro">Request reset instructions or confirm a reset with a token.</p></div></header>
      <div className="reset-grid">
        <section className="panel auth-panel" aria-labelledby="reset-request-heading">
          <h2 id="reset-request-heading">Request instructions</h2>
          <p className="panel-copy">The response is the same whether or not an account exists.</p>
          <form onSubmit={handleRequest} noValidate data-testid="reset-request-form">
            <label className="field" htmlFor="reset-email">Email
              <input id="reset-email" name="email" type="email" autoComplete="email" maxLength="254" value={formData.email} onChange={handleChange} data-testid="reset-email" />
            </label>
            <button className="primary-button" type="submit" disabled={submitting} data-testid="reset-request-submit">{submitting ? 'Sending…' : 'Request reset'}</button>
          </form>
          {requestResult && <div className="notice-panel" role="status" data-testid="reset-request-result"><p>{requestResult.message ?? 'If an account exists, reset instructions will be sent.'}</p><p>{requestResult.delivery_note ?? ''}</p></div>}
        </section>
        <section className="panel auth-panel" aria-labelledby="reset-confirm-heading">
          <h2 id="reset-confirm-heading">Set a new password</h2>
          <p className="panel-copy">Use the single-use reset token provided by your administrator.</p>
          <form onSubmit={handleConfirm} noValidate data-testid="reset-confirm-form">
            <label className="field" htmlFor="reset-token">Reset token
              <input id="reset-token" name="token" value={formData.token} onChange={handleChange} minLength="32" maxLength="512" data-testid="reset-token" />
            </label>
            <label className="field" htmlFor="reset-new-password">New password <span className="field-hint">12–128 characters</span>
              <input id="reset-new-password" name="new_password" type="password" autoComplete="new-password" minLength="12" maxLength="128" value={formData.new_password} onChange={handleChange} data-testid="reset-new-password" />
            </label>
            <button className="secondary-button" type="submit" disabled={submitting} data-testid="reset-confirm-submit">{submitting ? 'Updating…' : 'Set new password'}</button>
          </form>
          {confirmResult && <p className="success-message" role="status" data-testid="reset-confirm-result">{confirmResult}</p>}
        </section>
      </div>
      {error && <p className="form-error reset-error" role="alert" data-testid="reset-error">{error}</p>}
      <p className="auth-footnote"><Link to="/login">Return to sign in</Link></p>
    </main>
  );
}
