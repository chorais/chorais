// WS-9 (AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-
// IMPLEMENTATION-COMMISSION-01): additive demo API client for the Presence
// /demo MVP demonstration route.
//
// Every type below mirrors the REAL Sutarti wire contract — verified
// against the serving runtime during WS9-M1 (WS9-IMPL-D2 evidence):
//   - GET /api/demo/chord-fixtures  -> server-side allow-list only (A-1)
//   - POST /api/execute             -> existing chord execution admission
//   - live channel 'executions'     -> existing ExecutionEvent contract
//
// AP-1: callers render `error` as an error and `output` only when
// `result.status === 'completed'` — a failure is never presented as a
// successful execution.

import { apiFetch } from './csrf';

export interface DemoFixture {
  id: string;
  name: string;
  path: string;
  description: string;
  category: string;
}

export interface DemoFixturesResponse {
  fixtures: DemoFixture[];
  timestamp: string;
}

// Canonical error projection (A-2): additive carriage on chord failures,
// projected from the exception's own existing identity — no invented fields.
export interface CanonicalError {
  error_code?: string;
  error_type?: string;
  message?: string;
  details?: Record<string, unknown>;
  filename?: string;
}

export interface TraceEvent {
  event_id: string;
  event_kind: string;
  source: string;
  logical_time: number;
  metadata?: {
    stage_id?: string;
    [key: string]: unknown;
  };
}

// Wire shape of the RuntimeResult dataclass (FastAPI jsonable_encoder):
// verified field-for-field against the serving runtime in WS9-M1.
export interface ChordRuntimeOutput {
  status: string;
  final_stage_id: string | null;
  termination_reason: string | null;
  accumulated_outputs: Record<string, unknown>;
  memory_deltas: unknown[];
  trace: TraceEvent[];
  canonical_errors: unknown[];
  observability_report: Record<string, unknown>;
  debug_snapshots: unknown[];
  state_transition_snapshot: Record<string, unknown> | null;
}

// The chord execution result dict carried by ExecuteResponse.result.
export interface ChordExecutionResult {
  exec_id: string;
  node_id: string;
  status: 'completed' | 'failed';
  output?: ChordRuntimeOutput;
  trace_artefact?: string | null;
  query?: string;
  persona?: string | null;
  scenario?: string | null;
  // Failure carriage (existing string contract + A-2 canonical projection).
  error?: string;
  canonical_error?: CanonicalError | null;
}

export interface ExecuteResponse {
  exec_id: string;
  status: string;
  result: ChordExecutionResult | null;
  error?: string | null;
}

export async function listDemoChordFixtures(): Promise<DemoFixture[]> {
  const response = await apiFetch('/api/demo/chord-fixtures');
  if (!response.ok) {
    throw new Error(`Failed to load demo fixtures (${response.status})`);
  }
  const body: DemoFixturesResponse = await response.json();
  return Array.isArray(body?.fixtures) ? body.fixtures : [];
}

export async function executeChordFixture(
  chordFile: string,
  query: string
): Promise<ChordExecutionResult> {
  const response = await apiFetch('/api/execute', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ chord_file: chordFile, query })
  });

  if (!response.ok) {
    const detail = await response.text();
    throw new Error(`Execution request failed (${response.status}): ${detail}`);
  }

  const body: ExecuteResponse = await response.json();
  if (!body.result) {
    throw new Error(body.error ?? 'Execution returned no result');
  }
  return body.result;
}

// Presentational hint only — never a new error taxonomy: the canonical
// message of the deterministic fail-closed precondition refusal names the
// unmet provider precondition.
export function looksLikeGovernanceRefusal(canonical: CanonicalError): boolean {
  const message = (canonical.message ?? '').toLowerCase();
  return (
    /not set|not configured|declared but/.test(message) ||
    /disallowed|refused|denied/.test(message)
  );
}

// Post-hoc stage timeline derived from the real trace: stages appear in
// first-appearance order; only actual trace events are shown.
export interface StageTimelineEntry {
  stageId: string;
  events: TraceEvent[];
}

export function buildStageTimeline(trace: TraceEvent[]): StageTimelineEntry[] {
  const order: string[] = [];
  const byStage = new Map<string, TraceEvent[]>();
  for (const event of trace) {
    const stageId = event.metadata?.stage_id;
    if (!stageId) continue;
    if (!byStage.has(stageId)) {
      byStage.set(stageId, []);
      order.push(stageId);
    }
    byStage.get(stageId)!.push(event);
  }
  return order.map((stageId) => ({ stageId, events: byStage.get(stageId)! }));
}
