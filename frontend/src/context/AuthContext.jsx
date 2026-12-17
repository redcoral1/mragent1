import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import * as api from '../services/api.js';

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [accessToken, setAccessTokenState] = useState(null);
  const [user, setUser] = useState(null);
  const [authReady, setAuthReady] = useState(false);

  const acceptSession = useCallback((token, nextUser) => {
    api.setAccessToken(token);
    setAccessTokenState(token || null);
    if (nextUser) setUser(nextUser);
  }, []);

  const clearSession = useCallback(() => {
    api.setAccessToken(null);
    setAccessTokenState(null);
    setUser(null);
  }, []);

  useEffect(() => {
    let active = true;
    const handleExpired = () => clearSession();
    window.addEventListener('mragent1:auth-expired', handleExpired);
    api.refreshSession()
      .then((result) => {
        if (active) acceptSession(result.access_token, null);
      })
      .catch(() => {
        if (active) clearSession();
      })
      .finally(() => {
        if (active) setAuthReady(true);
      });
    return () => {
      active = false;
      window.removeEventListener('mragent1:auth-expired', handleExpired);
    };
  }, [acceptSession, clearSession]);

  const signIn = useCallback(async (credentials) => {
    const result = await api.login(credentials);
    acceptSession(result.access_token, result.user);
    return result;
  }, [acceptSession]);

  const signOut = useCallback(async () => {
    try {
      await api.logout();
    } finally {
      clearSession();
    }
  }, [clearSession]);

  const value = useMemo(() => ({
    accessToken,
    user,
    authReady,
    signIn,
    signOut,
    acceptSession,
    clearSession
  }), [accessToken, user, authReady, signIn, signOut, acceptSession, clearSession]);

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const value = useContext(AuthContext);
  if (!value) throw new Error('useAuth must be used inside AuthProvider.');
  return value;
}
