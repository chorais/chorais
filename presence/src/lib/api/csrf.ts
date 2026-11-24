// CSRF support for the Presence UI.
//
// The backend (chorais/web/auth/csrf.py) uses a double-submit pattern: at
// login it sets a JS-readable `csrf_token` cookie and requires mutating
// requests (POST/PUT/PATCH/DELETE) to echo that value in the X-CSRF-Token
// header. Without the header, every mutating call fails with
// 403 "Missing CSRF token in header".
//
// Use `apiFetch` in place of `fetch` for backend calls; it attaches the
// header automatically for protected methods.

const CSRF_COOKIE_NAME = 'csrf_token';
const CSRF_HEADER_NAME = 'X-CSRF-Token';
const PROTECTED_METHODS = new Set(['POST', 'PUT', 'PATCH', 'DELETE']);

export function getCsrfToken(): string | null {
  if (typeof document === 'undefined') return null;
  const match = document.cookie.match(new RegExp(`(?:^|;\\s*)${CSRF_COOKIE_NAME}=([^;]*)`));
  return match ? decodeURIComponent(match[1]) : null;
}

export async function apiFetch(path: string, init: RequestInit = {}): Promise<Response> {
  const method = (init.method ?? 'GET').toUpperCase();
  const headers = new Headers(init.headers);

  if (PROTECTED_METHODS.has(method)) {
    const token = getCsrfToken();
    if (token) {
      headers.set(CSRF_HEADER_NAME, token);
    }
  }

  return fetch(path, { ...init, headers, credentials: 'include' });
}
