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

// OAuth front-end residue removed under AD-DEMO-AL2-COMPOSITE-01 ruling Q5
// (REMOVE USER-FACING RESIDUE / ARCHIVE). The origin does not serve
// /auth/login/{microsoft|google}; the original client, including the dormant
// OAuth functions, is archived at
// archive/DEMO-ALIGNMENT/presence/src/lib/api/auth.ts. Backend OAuth
// capability is preserved unchanged per AD-P7-REVIEW-01 ruling D-A.
