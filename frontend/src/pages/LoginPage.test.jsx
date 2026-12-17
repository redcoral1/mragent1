import React from 'react';
import { MemoryRouter } from 'react-router-dom';
import { fireEvent, render, screen } from '@testing-library/react';
import { AuthProvider } from '../context/AuthContext.jsx';
import LoginPage from './LoginPage.jsx';

describe('LoginPage', () => {
  it('validates required credentials before making a login request', async () => {
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><AuthProvider><LoginPage /></AuthProvider></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Sign in' })).toBeInTheDocument();
    fireEvent.click(await screen.findByTestId('login-submit'));
    expect(await screen.findByRole('alert')).toHaveTextContent('Enter your email and password.');
    expect(globalThis.fetch).not.toHaveBeenCalledWith('/api/auth/login', expect.anything());
  });
});
