// Truthful surface-state convention (DEMO-AL:1-P6-OPEN-01; P6-AC-1, P6-AC-3).
//
// Every Presence surface fetch resolves into exactly one of four states:
//
//   data        — truthful payload from the operator origin
//                 (Runtime / Governance / Evidence derived)
//   unknown     — the capability is not served by the operator origin
//                 (HTTP 404). This is a first-class truthful state (the
//                 Truthful 404 Principle), NOT an error. It must render as
//                 UNKNOWN — never as a placeholder, synthetic value, or
//                 fabricated payload.
//   unavailable — the origin answered but the capability failed (5xx,
//                 malformed body)
//   error       — transport or authorisation failure (network, 401, 403)
//
// UNKNOWN is visually distinct from error/unavailable/loading via the
// shared <SurfaceUnknown> component. A 404 never triggers fabrication.

/**
 * Error thrown by adapters whose read methods fetch directly. Carries the
 * HTTP status so pages can distinguish a truthful 404 (capability not
 * served -> render UNKNOWN via <SurfaceUnknown>) from other failures.
 */
export class SurfaceHttpError extends Error {
  readonly status: number;

  constructor(status: number, message?: string) {
    super(message ?? `Operator origin returned ${status}`);
    this.name = 'SurfaceHttpError';
    this.status = status;
  }
}

export type SurfaceState<T> =
  | { kind: 'data'; data: T }
  | { kind: 'unknown'; reason: string }
  | { kind: 'unavailable'; status: number; reason: string }
  | { kind: 'error'; status: number | null; reason: string };

export async function fetchSurfaceState<T>(
  url: string,
  parse: (payload: unknown) => T
): Promise<SurfaceState<T>> {
  let response: Response;
  try {
    response = await fetch(url, { credentials: 'include' });
  } catch (err) {
    return {
      kind: 'error',
      status: null,
      reason: err instanceof Error ? err.message : 'Network failure'
    };
  }

  if (response.status === 404) {
    return {
      kind: 'unknown',
      reason: `${url} is not served by the operator origin`
    };
  }
  if (response.status === 401 || response.status === 403) {
    return {
      kind: 'error',
      status: response.status,
      reason: `Not authorised (${response.status})`
    };
  }
  if (!response.ok) {
    return {
      kind: 'unavailable',
      status: response.status,
      reason: `Operator origin returned ${response.status}`
    };
  }

  try {
    const payload: unknown = await response.json();
    return { kind: 'data', data: parse(payload) };
  } catch {
    return {
      kind: 'unavailable',
      status: response.status,
      reason: 'Malformed response body'
    };
  }
}
