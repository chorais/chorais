import { writable } from 'svelte/store';

export interface User {
  email: string;
  roles: string[];
}

export interface AuthState {
  isAuthenticated: boolean;
  user: User | null;
  loading: boolean;
  /** True once the initial /auth/me check has settled (ok or failed). */
  initialized: boolean;
  error: string | null;
}

const initialState: AuthState = {
  isAuthenticated: false,
  user: null,
  loading: false,
  initialized: false,
  error: null
};

export const authStore = writable<AuthState>(initialState);

export async function checkAuth() {
  authStore.update(s => ({ ...s, loading: true }));
  try {
    const response = await fetch('/auth/me', {
      credentials: 'include'
    });
    if (response.ok) {
      // /auth/me returns { status, user: { user_id, email, roles } }
      const payload = await response.json();
      const rawUser = payload?.user ?? null;
      const user = rawUser
        ? {
            email: rawUser.email,
            roles: Array.isArray(rawUser.roles) ? rawUser.roles : []
          }
        : null;
      authStore.update(s => ({
        ...s,
        isAuthenticated: true,
        user,
        loading: false,
        initialized: true,
        error: null
      }));
    } else {
      authStore.update(s => ({
        ...s,
        isAuthenticated: false,
        user: null,
        loading: false,
        initialized: true,
        error: null
      }));
    }
  } catch (err) {
    authStore.update(s => ({
      ...s,
      isAuthenticated: false,
      user: null,
      loading: false,
      initialized: true,
      error: err instanceof Error ? err.message : 'Auth check failed'
    }));
  }
}

export function logout() {
  authStore.update(s => ({ ...s, loading: true }));
}

export function clearError() {
  authStore.update(s => ({ ...s, error: null }));
}
