// Background jobs API client

export interface BackgroundJob {
  id: string;
  name: string;
  status: 'running' | 'completed' | 'failed';
  started_at: string;
  completed_at?: string;
  error?: string;
}

export async function getBackgroundJobs(): Promise<BackgroundJob[]> {
  const response = await fetch('/api/runtime/background', {
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error('Failed to fetch background jobs');
  }
  
  return response.json();
}
