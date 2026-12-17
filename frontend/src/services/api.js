let accessToken = null;

export function setAccessToken(token) {
  accessToken = token || null;
}

export function getAccessToken() {
  return accessToken;
}

function announceAuthExpired() {
  if (typeof window !== 'undefined') {
    window.dispatchEvent(new Event('mragent1:auth-expired'));
  }
}

async function parseResponse(response) {
  if (response.status === 204) return null;
  const contentType = response.headers?.get?.('content-type') || '';
  if (!contentType.includes('application/json')) return null;
  try {
    return await response.json();
  } catch {
    return null;
  }
}

async function send(path, options = {}, retryAfterRefresh = true) {
  const { protectedRequest = false, ...requestOptions } = options;
  const headers = new Headers(requestOptions.headers || {});
  if (requestOptions.body && !headers.has('Content-Type')) {
    headers.set('Content-Type', 'application/json');
  }
  if (protectedRequest && accessToken) {
    headers.set('Authorization', `Bearer ${accessToken}`);
  }

  let response;
  try {
    response = await fetch(`/api${path}`, {
      ...requestOptions,
      headers,
      credentials: 'include'
    });
  } catch {
    throw new Error('Unable to reach the service. Check your connection and try again.');
  }

  if (response.status === 401 && protectedRequest && retryAfterRefresh) {
    try {
      const refreshed = await send('/auth/refresh', { method: 'POST' }, false);
      setAccessToken(refreshed.access_token);
      return send(path, options, false);
    } catch {
      setAccessToken(null);
      announceAuthExpired();
      throw new Error('Your session has expired. Sign in again.');
    }
  }

  const data = await parseResponse(response);
  if (!response.ok) {
    const detail = Array.isArray(data?.detail)
      ? data.detail.map((item) => item?.msg).filter(Boolean).join(' ')
      : data?.detail;
    throw new Error(detail || `Request failed (${response.status}).`);
  }
  return data;
}

export async function signup(payload) {
  return send('/auth/signup', { method: 'POST', body: JSON.stringify(payload) });
}

export async function login(payload) {
  return send('/auth/login', { method: 'POST', body: JSON.stringify(payload) });
}

export async function refreshSession() {
  return send('/auth/refresh', { method: 'POST' }, false);
}

export async function logout() {
  try {
    await send('/auth/logout', { method: 'POST' }, false);
  } finally {
    setAccessToken(null);
  }
}

export async function requestPasswordReset(payload) {
  return send('/auth/password-reset/request', { method: 'POST', body: JSON.stringify(payload) });
}

export async function confirmPasswordReset(payload) {
  return send('/auth/password-reset/confirm', { method: 'POST', body: JSON.stringify(payload) });
}

export async function createReport(payload) {
  return send('/reports', { method: 'POST', body: JSON.stringify(payload), protectedRequest: true });
}

export async function listReports({ page = 1, page_size = 20, status } = {}) {
  const query = new URLSearchParams({ page: String(page), page_size: String(page_size) });
  if (status) query.set('status', status);
  return send(`/reports?${query.toString()}`, { method: 'GET', protectedRequest: true });
}

export async function getReport(reportRunId) {
  return send(`/reports/${encodeURIComponent(reportRunId)}`, { method: 'GET', protectedRequest: true });
}
