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
}

export async function getRuntimeSummary(): Promise<RuntimeSummary> {
  const response = await fetch('/api/runtime/summary', {
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error('Failed to fetch runtime summary');
  }
  
  return response.json();
}

export async function getArtifacts(): Promise<Artifact[]> {
  const response = await fetch('/api/runtime/artifacts', {
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error('Failed to fetch artifacts');
  }
  
  return response.json();
}
