import React from 'react';
import { describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import LoginPage from './LoginPage.jsx';

vi.mock('../context/AuthContext.jsx', () => ({
  useAuth: () => ({
    accessToken: null,
    signIn: vi.fn(),
  }),
}));

describe('LoginPage syntax repair regression', () => {
  it('renders the sign-in screen and its labeled form controls', async () => {
    render(
      <MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <LoginPage />
      </MemoryRouter>
    );

    expect(await screen.findByRole('heading', { name: 'Sign in', level: 1 })).toBeTruthy();
    expect(await screen.findByRole('textbox', { name: 'Email' })).toBeTruthy();
    expect(await screen.findByLabelText('Password')).toBeTruthy();
  });
});
