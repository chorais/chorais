import { writable } from 'svelte/store';

export interface User {
  email: string;
  roles: string[];
}

export interface AuthState {
  isAuthenticated: boolean;
  user: User | null;
  loading: boolean;
  error: string | null;
}

const initialState: AuthState = {
  isAuthenticated: false,
  user: null,
  loading: false,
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
      const user = await response.json();
      authStore.update(s => ({
        ...s,
        isAuthenticated: true,
        user,
        loading: false,
        error: null
      }));
    } else {
      authStore.update(s => ({
        ...s,
        isAuthenticated: false,
        user: null,
        loading: false,
        error: null
      }));
    }
  } catch (err) {
    authStore.update(s => ({
      ...s,
      isAuthenticated: false,
      user: null,
      loading: false,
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
