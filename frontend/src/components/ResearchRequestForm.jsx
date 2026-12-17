import React, { useState } from 'react';

const initialForm = {
  company_name: '',
  ticker: '',
  country: '',
  website: '',
  sector: '',
  reporting_period: '',
  as_of_date: '',
  time_horizon: '',
  focus_areas: '',
  report_type: 'full_report'
};

export default function ResearchRequestForm({ onSubmit, submitting }) {
  const [formData, setFormData] = useState(initialForm);
  const [validationError, setValidationError] = useState('');

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
       ...prev,
       [name]: type === "checkbox" ? checked : value,
    }));
    if (validationError) setValidationError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const companyName = formData.company_name.trim();
    if (!companyName) {
      setValidationError('Enter a company name to continue.');
      return;
    }
    if (!['full_report', 'executive_brief'].includes(formData.report_type)) {
      setValidationError('Choose a supported report type.');
      return;
    }
    if (formData.website.trim()) {
      try {
        const parsed = new URL(formData.website.trim());
        if (!['http:', 'https:'].includes(parsed.protocol)) throw new Error('invalid');
      } catch {
        setValidationError('Enter a valid website URL beginning with http:// or https://.');
        return;
      }
    }
    const payload = {
      company_name: companyName,
      report_type: formData.report_type
    };
    ['ticker', 'country', 'website', 'sector', 'reporting_period', 'as_of_date', 'time_horizon'].forEach((field) => {
      const value = formData[field].trim();
      if (value) payload[field] = value;
    });
    const focusAreas = formData.focus_areas.split(',').map((item) => item.trim()).filter(Boolean);
    if (focusAreas.length > 30) {
      setValidationError('Enter no more than 30 focus areas.');
      return;
    }
    if (focusAreas.length) payload.focus_areas = focusAreas;
    await onSubmit(payload);
    setFormData(initialForm);
  };

  return (
    <section className="panel form-panel" aria-labelledby="request-form-title">
      <div className="panel-heading">
        <div>
          <h2 id="request-form-title">New research request</h2>
          <p>Set the company identity and scope. Research is not generated at submission.</p>
        </div>
      </div>
      <form onSubmit={handleSubmit} noValidate data-testid="research-request-form">
        <div className="form-grid">
          <label className="field field-wide" htmlFor="company_name">Company name <span className="required-mark">Required</span>
            <input id="company_name" name="company_name" value={formData.company_name} onChange={handleChange} maxLength="255" required data-testid="company-name" autoComplete="organization" />
          </label>
          <label className="field" htmlFor="ticker">Ticker
            <input id="ticker" name="ticker" value={formData.ticker} onChange={handleChange} maxLength="32" data-testid="company-ticker" />
          </label>
          <label className="field" htmlFor="country">Country
            <input id="country" name="country" value={formData.country} onChange={handleChange} maxLength="100" data-testid="company-country" />
          </label>
          <label className="field field-wide" htmlFor="website">Website
            <input id="website" name="website" type="url" value={formData.website} onChange={handleChange} maxLength="2048" placeholder="https://example.com" data-testid="company-website" />
          </label>
          <label className="field" htmlFor="sector">Sector
            <input id="sector" name="sector" value={formData.sector} onChange={handleChange} maxLength="150" data-testid="company-sector" />
          </label>
          <label className="field" htmlFor="reporting_period">Reporting period
            <input id="reporting_period" name="reporting_period" value={formData.reporting_period} onChange={handleChange} maxLength="100" placeholder="e.g. FY2025" data-testid="reporting-period" />
          </label>
          <label className="field" htmlFor="as_of_date">As-of date
            <input id="as_of_date" name="as_of_date" type="date" value={formData.as_of_date} onChange={handleChange} data-testid="as-of-date" />
          </label>
          <label className="field" htmlFor="time_horizon">Time horizon
            <input id="time_horizon" name="time_horizon" value={formData.time_horizon} onChange={handleChange} maxLength="100" placeholder="e.g. 3 years" data-testid="time-horizon" />
          </label>
          <label className="field field-wide" htmlFor="focus_areas">Focus areas <span className="field-hint">Separate items with commas; up to 30.</span>
            <textarea id="focus_areas" name="focus_areas" value={formData.focus_areas} onChange={handleChange} rows="3" data-testid="focus-areas" />
          </label>
          <fieldset className="field field-wide report-type-field">
            <legend>Report type</legend>
            <label className="choice-option"><input type="radio" name="report_type" value="full_report" checked={formData.report_type === 'full_report'} onChange={handleChange} data-testid="report-type-full" /> Full report</label>
            <label className="choice-option"><input type="radio" name="report_type" value="executive_brief" checked={formData.report_type === 'executive_brief'} onChange={handleChange} data-testid="report-type-brief" /> Executive brief</label>
          </fieldset>
        </div>
        {validationError && <p className="form-error" role="alert" data-testid="request-validation-error">{validationError}</p>}
        <div className="form-actions">
          <button className="primary-button" type="submit" disabled={submitting} data-testid="request-submit">{submitting ? 'Submitting…' : 'Submit request'}</button>
        </div>
      </form>
    </section>
  );
}
