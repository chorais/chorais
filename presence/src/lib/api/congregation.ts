// AD2-WP3 / D4 (ALPHA-DEMO:2): governed congregation end-user client.
//
// One prompt -> governed congregation -> consensus -> governance evidence ->
// trace hash, through the Sutarti `/api/execute` congregation path (the
// certified delegated-cognition pipeline). Types mirror the runtime contract
// in `sutarti/runtime/core.py` (`_execute_congregation_via_chorais`).
//
// AP-1 note: callers must render `error` as an error and `output` only when
// `status === 'completed'` — an error is never presented as a model answer.

import { apiUrl } from './config';

export interface CongregationRequest {
  query: string;
  actor_reference: string;
  actor_type: 'persona' | 'cluster';
  provider: string;
  model: string;
}

export interface GovernanceOutcomes {
  evaluated?: unknown[];
  policy_version?: string;
  [key: string]: unknown;
}

export interface CongregationResult {
  exec_id: string;
  node_id: string;
  status: 'completed' | 'failed';
  query: string;
  actor_reference?: string;
  actor_type?: string;
  provider?: { provider: string; model: string };
  provider_attribution?: Record<string, unknown> | null;
  output?: string;
  selected_persona_id?: string | null;
  consensus_ranking?: string[] | null;
  governance_outcomes?: GovernanceOutcomes | null;
  trace_hash?: string;
  trace_artefact?: string;
  // Legacy failure contract (no congregation fields): error + exec_id only.
  error?: string;
}

export interface CongregationResponse {
  exec_id: string;
  status: string;
  result: CongregationResult | null;
  error?: string | null;
}

export async function executeCongregation(
  request: CongregationRequest
): Promise<CongregationResult> {
  const response = await fetch(apiUrl('/api/execute'), {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(request)
  });

  if (!response.ok) {
    const detail = await response.text();
    throw new Error(`Execution request failed (${response.status}): ${detail}`);
  }

  const body: CongregationResponse = await response.json();
  if (!body.result) {
    throw new Error(body.error ?? 'Execution returned no result');
  }
  return body.result;
}
