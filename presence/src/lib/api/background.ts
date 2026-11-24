// Background jobs API client.
//
// P6 D-1 (DEMO-AL:1-P6-OPEN-01): the operator origin has NO background-job
// runtime state surface. `/api/runtime/background` 404s on the origin —
// that 404 is a truthful UNKNOWN, not an error. Nothing is fabricated.

import { fetchSurfaceState, type SurfaceState } from './surface';

export interface BackgroundJob {
  id: string;
  name: string;
  status: 'running' | 'completed' | 'failed';
  started_at: string;
  completed_at?: string;
  error?: string;
}

export function getBackgroundJobs(): Promise<SurfaceState<BackgroundJob[]>> {
  return fetchSurfaceState('/api/runtime/background', (payload: unknown) => {
    // The endpoint is only ever 'data' if a truthful origin surface exists
    // (none currently does). Accept a bare array or a {jobs: [...]} body.
    const jobs = Array.isArray(payload)
      ? payload
      : (payload as { jobs?: BackgroundJob[] } | null)?.jobs;
    return Array.isArray(jobs) ? (jobs as BackgroundJob[]) : [];
  });
}
