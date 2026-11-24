// AD2-WP3 / D4 (ALPHA-DEMO:2): governed persona/cluster end-user client.
//
// One prompt -> governed persona or multi-persona cluster delegation ->
// consensus (cluster route) -> governance evidence -> trace hash, through the
// Sutarti `/api/execute` delegated-cognition path (the certified
// delegated-cognition pipeline). Types mirror the runtime contract in
// `sutarti/runtime/core.py` (`_execute_congregation_via_chorais`, the
// runtime-side module name for the delegated execution path).
//
// AP-1 note: callers must render `error` as an error and `output` only when
// `status === 'completed'` — an error is never presented as a model answer.

// The Vite dev/preview proxy (vite.config.ts) consumes VITE_API_ENDPOINT
// server-side, so browser calls stay same-origin relative paths. Calling the
// backend directly cross-origin would additionally require CORS support.
import { apiFetch } from './csrf';

export interface PersonaOption {
  reference: string;
  name: string;
  namespace: string;
  version: string;
}

export interface ClusterOption {
  reference: string;
  id: string;
  name: string;
  version: string;
  members: string[];
  description?: string;
}

export interface ActorRequest {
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

export interface ActorResult {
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
  // Legacy failure contract (no actor fields): error + exec_id only.
  error?: string;
}

export interface ActorResponse {
  exec_id: string;
  status: string;
  result: ActorResult | null;
  error?: string | null;
}

async function fetchCatalog<T>(path: string, label: string): Promise<T[]> {
  const response = await fetch(path, { credentials: 'include' });
  if (!response.ok) {
    throw new Error(`Failed to load ${label} (${response.status})`);
  }
  const payload = await response.json();
  const list = payload?.[label];
  return Array.isArray(list) ? (list as T[]) : [];
}

export async function listPersonas(): Promise<PersonaOption[]> {
  return fetchCatalog<PersonaOption>('/api/personas', 'personas');
}

export async function listClusters(): Promise<ClusterOption[]> {
  return fetchCatalog<ClusterOption>('/api/clusters', 'clusters');
}

export async function executeActor(request: ActorRequest): Promise<ActorResult> {
  const response = await apiFetch('/api/execute', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(request)
  });

  if (!response.ok) {
    const detail = await response.text();
    throw new Error(`Execution request failed (${response.status}): ${detail}`);
  }

  const body: ActorResponse = await response.json();
  if (!body.result) {
    throw new Error(body.error ?? 'Execution returned no result');
  }
  return body.result;
}
