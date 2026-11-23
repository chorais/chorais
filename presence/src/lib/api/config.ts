// D1 (ALPHA-DEMO:2): backend addressing for the Presence UI.
//
// `VITE_API_ENDPOINT` is produced by `chorais/cli/presence_runner.py` (dev
// mode) and consumed here for the first time — previously the runner set it
// and nothing read it. An empty/undefined value falls back to same-origin
// relative paths, which is exactly the existing behaviour of the other API
// modules (they fetch relative `/api/...` paths), so this is purely additive.

export const API_ENDPOINT: string =
  (import.meta.env.VITE_API_ENDPOINT as string | undefined) ?? '';

export function apiUrl(path: string): string {
  return `${API_ENDPOINT}${path}`;
}
