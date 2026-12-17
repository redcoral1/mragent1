import React, { useCallback, useEffect, useState } from 'react';
import * as api from '../services/api.js';
import ResearchRequestForm from '../components/ResearchRequestForm.jsx';
import ReportRunList from '../components/ReportRunList.jsx';

export default function ResearchWorkspacePage() {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [listError, setListError] = useState('');
  const [submitError, setSubmitError] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [successMessage, setSuccessMessage] = useState('');

  const loadReports = useCallback(async () => {
    setLoading(true);
    setListError('');
    try {
      const result = await api.listReports({ page: 1, page_size: 20 });
      setItems(Array.isArray(result?.items) ? result.items : []);
    } catch (error) {
      setListError(error.message || 'Unable to load research requests.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadReports();
  }, [loadReports]);

  const handleCreate = async (payload) => {
    setSubmitting(true);
    setSubmitError('');
    setSuccessMessage('');
    try {
      const created = await api.createReport(payload);
      setItems((previous) => [created, ...previous.filter((item) => item?.id !== created?.id)]);
      setSuccessMessage(`Research request for ${created?.company?.company_name ?? payload.company_name} was submitted.`);
    } catch (error) {
      setSubmitError(error.message || 'Unable to submit the research request.');
      throw error;
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <main className="page-wrap workspace-page">
      <header className="page-heading workspace-heading"><div><p className="eyebrow">Company research</p><h1 className="page-title">Research workspace</h1><p className="page-intro">Submit and track your company research requests.</p></div></header>
      {submitError && <p className="form-error workspace-error" role="alert" data-testid="request-submit-error">{submitError}</p>}
      {successMessage && <p className="success-message workspace-success" role="status" data-testid="request-created-message">{successMessage}</p>}
      <div className="workspace-grid">
        <ResearchRequestForm onSubmit={handleCreate} submitting={submitting} />
        <ReportRunList items={items} loading={loading} error={listError} onRetry={loadReports} />
      </div>
    </main>
  );
}
