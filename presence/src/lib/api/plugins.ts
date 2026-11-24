// Plugins API client.
//
// P6 D-2 (DEMO-AL:1-P6-OPEN-01): the operator origin serves a
// REGISTRY-DERIVED plugin catalogue (`GET /api/runtime/plugins` — Registry
// State). It carries catalogue entries only: the origin has NO plugin-UI
// service, health state, or hot-reload capability, so no such field is
// asserted here. Per-plugin runtime detail is UNKNOWN, never simulated.

import { fetchSurfaceState, type SurfaceState } from './surface';

/** A registry-derived catalogue entry (RegistryEntryInfo.to_dict shape). */
export interface RegistryPlugin {
  key: string;
  name: string;
  version: string;
  category: string;
  governance_posture: string;
  provenance_hash: string;
  metadata: Record<string, unknown>;
}

function parseEntry(entry: Record<string, unknown>): RegistryPlugin {
  const key = String(entry.key ?? '');
  const version = String(entry.version ?? '');
  const name = key.includes('@') ? key.slice(0, key.lastIndexOf('@')) : key;
  return {
    key,
    name: name || key,
    version: version || (key.includes('@') ? key.slice(key.lastIndexOf('@') + 1) : ''),
    category: String(entry.category ?? ''),
    governance_posture: String(entry.governance_posture ?? 'default'),
    provenance_hash: String(entry.provenance_hash ?? ''),
    metadata: (entry.metadata as Record<string, unknown>) ?? {}
  };
}

export function getPlugins(): Promise<SurfaceState<RegistryPlugin[]>> {
  return fetchSurfaceState('/api/runtime/plugins', (payload: unknown) => {
    const plugins = (payload as { plugins?: unknown[] } | null)?.plugins;
    return Array.isArray(plugins) ? plugins.map((e) => parseEntry(e as Record<string, unknown>)) : [];
  });
}
