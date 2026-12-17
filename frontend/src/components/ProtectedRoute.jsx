import React from 'react';
import { Navigate, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext.jsx';

export default function ProtectedRoute({ children, allowedRoles }) {
  const { accessToken, user, authReady } = useAuth();
  const location = useLocation();

  if (!authReady) {
    return <main className="page-wrap"><p className="state-message" role="status">Checking your session…</p></main>;
  }
  if (!accessToken) {
    return <Navigate to="/login" replace state={{ from: location.pathname }} />;
  }
  if (allowedRoles && user && !allowedRoles.includes(user.role)) {
    return <main className="page-wrap"><section className="state-panel"><h1 className="page-title">Access unavailable</h1><p>Your account does not have permission to view this page.</p></section></main>;
  }
  return children;
}
