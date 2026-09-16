// Plugins API client

export interface Plugin {
  id: string;
  name: string;
  version: string;
  enabled: boolean;
  dashboard_url?: string;
}

export async function getPlugins(): Promise<Plugin[]> {
  const response = await fetch('/api/runtime/plugins', {
    credentials: 'include'
  });
  
  if (!response.ok) {
    throw new Error('Failed to fetch plugins');
  }
  
  return response.json();
}
