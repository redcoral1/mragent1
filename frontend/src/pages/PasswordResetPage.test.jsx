import React from 'react';
import { MemoryRouter } from 'react-router-dom';
import { fireEvent, render, screen } from '@testing-library/react';
import PasswordResetPage from './PasswordResetPage.jsx';

describe('PasswordResetPage', () => {
  it('shows the generic delivery response returned by the API', async () => {
    globalThis.fetch = vi.fn((url) => {
      if (String(url).endsWith('/auth/password-reset/request')) {
        return Promise.resolve({ ok: true, status: 200, headers: { get: () => 'application/json' }, json: async () => ({ message: 'If an account exists, reset instructions will be sent.', delivery_note: 'Email delivery is not configured.' }) });
      }
      return Promise.resolve({ ok: false, status: 401, headers: { get: () => 'application/json' }, json: async () => ({ detail: 'No session' }) });
    });
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><PasswordResetPage /></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Reset password' })).toBeInTheDocument();
    fireEvent.change(await screen.findByTestId('reset-email'), { target: { value: 'reader@example.com' } });
    fireEvent.click(await screen.findByTestId('reset-request-submit'));
    expect(await screen.findByTestId('reset-request-result')).toHaveTextContent('Email delivery is not configured.');
  });
});
