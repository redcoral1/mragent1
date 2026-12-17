import React from 'react';

const stageLabels = {
  planning: 'Planning',
  source_collection: 'Source collection',
  extraction: 'Extraction',
  analysis: 'Analysis',
  verification: 'Verification',
  report_generation: 'Report generation'
};

function humanize(value) {
  return String(value || 'unknown').replaceAll('_', ' ');
}

function formatDate(value) {
  if (!value) return '—';
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? '—' : new Intl.DateTimeFormat(undefined, { dateStyle: 'medium' }).format(date);
}

export default function ReportRunList({ items, loading, error, onRetry }) {
  if (loading) return <section className="panel list-panel"><h2>Research requests</h2><p className="state-message" role="status" data-testid="reports-loading">Loading requests…</p></section>;
  if (error) return <section className="panel list-panel"><h2>Research requests</h2><div className="state-panel compact-state"><p className="error-text" role="alert" data-testid="reports-error">{error}</p><button className="secondary-button" type="button" onClick={onRetry} data-testid="reports-retry">Try again</button></div></section>;
  if (!items.length) return <section className="panel list-panel"><div className="panel-heading"><div><h2>Research requests</h2><p>Your submitted requests and their current stages.</p></div></div><div className="empty-state" data-testid="reports-empty"><span className="empty-mark" aria-hidden="true">—</span><p>No requests yet. Submit a company above to start your workspace.</p></div></section>;

  return (
    <section className="panel list-panel" aria-labelledby="reports-list-title">
      <div className="panel-heading"><div><h2 id="reports-list-title">Research requests</h2><p>Your submitted requests and their current stages.</p></div><span className="count-label" data-testid="reports-count">{items.length} shown</span></div>
      <div className="runs-list" data-testid="reports-list">
        {items.map((run) => (
          <article className="run-row" key={run.id} data-testid="report-row">
            <div className="run-main">
              <div className="run-title-line"><h3>{run.company?.company_name ?? 'Unnamed company'}</h3><span className={`status-pill status-${run.status || 'unknown'}`}>{humanize(run.status)}</span></div>
              <p className="run-meta">{run.company?.ticker ? `${run.company.ticker} · ` : ''}{run.company?.country ?? 'Country not specified'} · {run.report_type === 'executive_brief' ? 'Executive brief' : run.report_type === 'full_report' ? 'Full report' : 'Report type unavailable'} · Submitted {formatDate(run.created_at)}</p>
              {run.company?.sector && <p className="run-meta">Sector: {run.company.sector}</p>}
              {Array.isArray(run.focus_areas) && run.focus_areas.length > 0 && <p className="run-meta">Focus: {run.focus_areas.join(', ')}</p>}
            </div>
            <ol className="stage-track" aria-label={`Stages for ${run.company?.company_name ?? 'research request'}`}>
              {(Array.isArray(run.stages) ? run.stages : []).map((stage) => (
                <li className={`stage-item stage-${stage?.status || 'not_started'}`} key={`${run.id}-${stage?.name || 'stage'}`}>
                  <span className="stage-dot" aria-hidden="true">{stage?.status === 'completed' ? '✓' : stage?.status === 'failed' ? '!' : '·'}</span>
                  <span>{stageLabels[stage?.name] || humanize(stage?.name)}</span>
                  <span className="stage-status">{humanize(stage?.status)}</span>
                </li>
              ))}
            </ol>
          </article>
        ))}
      </div>
    </section>
  );
}
