import React from 'react';
import { MemoryRouter } from 'react-router-dom';
import { fireEvent, render, screen } from '@testing-library/react';
import * as api from '../services/api.js';
import ResearchWorkspacePage from './ResearchWorkspacePage.jsx';

const sampleRun = {
  id: 'run-1',
  company: { id: 'company-1', company_name: 'Northstar Systems', ticker: 'NSS', country: 'Canada', sector: 'Technology' },
  report_type: 'full_report',
  status: 'submitted',
  stages: [{ name: 'planning', status: 'not_started' }, { name: 'source_collection', status: 'not_started' }],
  focus_areas: [],
  created_at: '2025-01-15T12:00:00Z',
  updated_at: '2025-01-15T12:00:00Z'
};

describe('ResearchWorkspacePage', () => {
  it('renders the loaded request and its initial stage', async () => {
    vi.spyOn(api, 'listReports').mockResolvedValue({ items: [sampleRun], total: 1, page: 1, page_size: 20 });
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ResearchWorkspacePage /></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Research workspace' })).toBeInTheDocument();
    expect(await screen.findByText('Northstar Systems')).toBeInTheDocument();
    expect(await screen.findByText('Planning')).toBeInTheDocument();
  });

  it('validates a missing company name and does not submit', async () => {
    const createSpy = vi.spyOn(api, 'createReport').mockResolvedValue(sampleRun);
    vi.spyOn(api, 'listReports').mockResolvedValue({ items: [], total: 0, page: 1, page_size: 20 });
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ResearchWorkspacePage /></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Research workspace' })).toBeInTheDocument();
    fireEvent.click(await screen.findByTestId('request-submit'));
    expect(await screen.findByTestId('request-validation-error')).toHaveTextContent('Enter a company name');
    expect(createSpy).not.toHaveBeenCalled();
  });

  it('shows a list error and allows a retry', async () => {
    const listSpy = vi.spyOn(api, 'listReports')
      .mockRejectedValueOnce(new Error('Service unavailable'))
      .mockResolvedValueOnce({ items: [], total: 0, page: 1, page_size: 20 });
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><ResearchWorkspacePage /></MemoryRouter>);
    expect(await screen.findByTestId('reports-error')).toHaveTextContent('Service unavailable');
    fireEvent.click(await screen.findByTestId('reports-retry'));
    expect(await screen.findByTestId('reports-empty')).toHaveTextContent('No requests yet.');
    expect(listSpy).toHaveBeenCalledTimes(2);
  });
});
