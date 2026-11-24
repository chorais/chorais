// Runtime API client

export interface RuntimeSummary {
  status: string;
  uptime: number;
  version: string;
  mode: string;
}

export interface Artifact {
  id: string;
  name: string;
  created_at: string;
  size: number;
  content?: unknown;
}

export async function getRuntimeSummary(): Promise<RuntimeSummary> {
  const response = await fetch('/api/runtime/summary', {
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error('Failed to fetch runtime summary');
  }
  
  // Sutarti (operator/demo origin) returns the flat summary; the web-app
  // standalone fixture nests it under `summary`. Normalize to the flat
  // shape the panel renders.
  const payload = await response.json();
  const s = (payload?.summary ?? payload ?? {}) as Record<string, unknown>;
  return {
    status: typeof s.status === 'string' ? s.status : 'unknown',
    uptime: typeof s.uptime === 'number' ? s.uptime : 0,
    version: typeof s.version === 'string' ? s.version : '',
    mode: typeof s.mode === 'string' ? s.mode : ''
  };
}

export async function getArtifacts(): Promise<Artifact[]> {
  const response = await fetch('/api/runtime/artifacts', {
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error('Failed to fetch artifacts');
  }
  
  // Sutarti returns {artifacts: [{id, name, created_at, size}]}; the
  // web-app standalone fixture returns {status, artifacts: {type: summary}}
  // keyed by artifact type. Normalize both to the row list the panel renders.
  const payload = await response.json();
  const list = payload?.artifacts;
  if (Array.isArray(list)) {
    return list as Artifact[];
  }
  if (list && typeof list === 'object') {
    return Object.entries(list).map(([name, info]) => ({
      id: name,
      name,
      created_at: (info as Record<string, unknown> | null)?.created_at as string ?? '',
      size: 0
    }));
  }
  if (Array.isArray(payload)) {
    return payload as Artifact[];
  }
  return [];
}

export async function getArtifactContent(name: string): Promise<Artifact> {
  const response = await fetch(`/api/runtime/artifacts/${encodeURIComponent(name)}`, {
    credentials: 'include'
  });

  if (!response.ok) {
    throw new Error(
      response.status === 404
        ? 'Artifact not found'
        : `Failed to fetch artifact (${response.status})`
    );
  }

  const payload = await response.json();
  const artifact = payload?.artifact ?? payload;
  if (!artifact || typeof artifact !== 'object') {
    throw new Error('Malformed artifact response');
  }
  return artifact as Artifact;
}
