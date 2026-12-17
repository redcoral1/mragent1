import React from 'react';
import { Link, NavLink, Navigate, Route, Routes, useNavigate } from 'react-router-dom';
import { useAuth } from './context/AuthContext.jsx';
import ProtectedRoute from './components/ProtectedRoute.jsx';
import LoginPage from './pages/LoginPage.jsx';
import SignupPage from './pages/SignupPage.jsx';
import PasswordResetPage from './pages/PasswordResetPage.jsx';
import ResearchWorkspacePage from './pages/ResearchWorkspacePage.jsx';

function AppShell({ children }) {
  const { accessToken, user, signOut } = useAuth();
  const navigate = useNavigate();

  const handleLogout = async () => {
    await signOut();
    navigate('/login', { replace: true });
  };

  return (
    <div className="app-shell">
      <header className="app-header">
        <Link className="brand" to={accessToken ? '/' : '/login'} aria-label="MRAgent1 home">
          <svg className="brand-mark" viewBox="0 0 32 32" aria-hidden="true">
            <path d="M5 25V7h5l6 8 6-8h5v18h-5V15l-6 7-6-7v10z" fill="currentColor" />
          </svg>
          <span>MRAgent1</span>
        </Link>
        <nav className="top-nav" aria-label="Main navigation">
          {accessToken ? (
            <>
              <NavLink
                to="/"
                end
                className={({ isActive }) => (isActive ? 'nav-link active' : 'nav-link')}
              >
                Research workspace
              </NavLink>
              <span className="nav-user" title={user?.email || 'Signed in'}>
                {user?.email || 'Signed in'}
              </span>
              <button
                className="nav-link nav-button"
                type="button"
                onClick={handleLogout}
                data-testid="logout-button"
              >
                Sign out
              </button>
            </>
          ) : (
            <>
              <NavLink
                to="/login"
                className={({ isActive }) => (isActive ? 'nav-link active' : 'nav-link')}
              >
                Sign in
              </NavLink>
              <NavLink
                to="/signup"
                className={({ isActive }) => (isActive ? 'nav-link active' : 'nav-link')}
              >
                Create account
              </NavLink>
            </>
          )}
        </nav>
      </header>
      {children}
    </div>
  );
}

export default function App() {
  return (
    <AppShell>
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/signup" element={<SignupPage />} />
        <Route path="/password-reset" element={<PasswordResetPage />} />
        <Route
          path="/"
          element={
            <ProtectedRoute>
              <ResearchWorkspacePage />
            </ProtectedRoute>
          }
        />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </AppShell>
  );
}
