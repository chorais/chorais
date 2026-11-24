// API client for authentication
export async function login(username: string, password: string) {
  const response = await fetch('/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    credentials: 'include',
    body: JSON.stringify({ username, password })
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Login failed');
  }
  
  return response.json();
}

export async function logout() {
  const response = await fetch('/auth/logout', {
    method: 'POST',
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error('Logout failed');
  }
}

export async function getMe() {
  const response = await fetch('/auth/me', {
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error('Failed to get user info');
  }
  
  return response.json();
}

export function getOAuthLoginUrl(provider: 'microsoft' | 'google') {
  return `/auth/login/${provider}`;
}

export async function startOAuthFlow(provider: 'microsoft' | 'google') {
  const response = await fetch(`/auth/login/${provider}`, {
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error(`OAuth flow failed: ${response.statusText}`);
  }
  
  const data = await response.json();
  return data.redirect_url;
}
