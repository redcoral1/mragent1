import React from 'react';
import { MemoryRouter } from 'react-router-dom';
import { render, screen } from '@testing-library/react';
import { AuthProvider } from './context/AuthContext.jsx';
import ResearchWorkspacePage from './pages/ResearchWorkspacePage.jsx';

describe('research workspace route screen', () => {
  it('shows its page heading and an empty list when no requests are returned', async () => {
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><AuthProvider><ResearchWorkspacePage /></AuthProvider></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Research workspace' })).toBeInTheDocument();
    expect(await screen.findByTestId('reports-empty')).toHaveTextContent('No requests yet.');
  });
});
