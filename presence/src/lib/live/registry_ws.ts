/**
 * Registry Live WebSocket Client
 * 
 * Real-time distributed registry changes:
 * - Registry entry additions/updates/deletions
 * - Distributed registry synchronization events
 * - Provider registration changes
 * - Persona and scena updates
 */

import { writable, type Writable } from 'svelte/store';

export interface RegistryEntry {
  entry_id: string;
  object_type: string;
  object_name: string;
  node_id: string;
  timestamp: string;
  version: string;
  metadata?: Record<string, any>;
}

export interface RegistryState {
  total_entries: number;
  by_type: Record<string, number>;
  last_sync: string;
  entries: RegistryEntry[];
}

export interface RegistryEvent {
  event_id: string;
  event_type: 'entry_added' | 'entry_updated' | 'entry_deleted' | 'sync_complete';
  timestamp: string;
  entry?: RegistryEntry;
  affected_entries?: number;
}

export class RegistryLiveClient {
  private ws: WebSocket | null = null;
  private wsUrl: string;
  private restUrl: string;
  private isConnected: Writable<boolean>;
  private registryState: Writable<RegistryState | null>;
  private events: Writable<RegistryEvent[]>;
  private reconnectAttempts = 0;
  private maxReconnectAttempts = 10;
  private reconnectDelay = 1000;
  private maxReconnectDelay = 30000;
  private heartbeatInterval: any;
  private filters: {
    object_type?: string;
    node_id?: string;
  } = {};

  constructor(baseUrl: string = '') {
    const protocol = baseUrl ? new URL(baseUrl).protocol : window.location.protocol;
    const host = baseUrl ? new URL(baseUrl).host : window.location.host;
    
    const wsProtocol = protocol === 'https:' ? 'wss:' : 'ws:';
    
    this.wsUrl = `${wsProtocol}//${host}/ws/registry`;
    this.restUrl = `${protocol}//${host}`;

    this.isConnected = writable(false);
    this.registryState = writable(null);
    this.events = writable([]);
  }

  /**
   * Get connection state as a readable store
   */
  getConnectionState(): Writable<boolean> {
    return this.isConnected;
  }

  /**
   * Get registry state store
   */
  getRegistryState(): Writable<RegistryState | null> {
    return this.registryState;
  }

  /**
   * Get registry events stream
   */
  getEvents(): Writable<RegistryEvent[]> {
    return this.events;
  }

  /**
   * Set filters for entries
   */
  setFilters(filters: typeof this.filters): void {
    this.filters = filters;
    this.resubscribe();
  }

  /**
   * Connect to registry WebSocket
   */
  async connect(): Promise<void> {
    return new Promise((resolve, reject) => {
      try {
        this.ws = new WebSocket(this.wsUrl);

        this.ws.onopen = () => {
          console.log('[RegistryClient] Connected to registry WebSocket');
          this.reconnectAttempts = 0;
          this.reconnectDelay = 1000;
          this.isConnected.set(true);

          // Start heartbeat
          this.startHeartbeat();

          // Subscribe with filters
          this.resubscribe();

          resolve();
        };

        this.ws.onmessage = (event) => {
          try {
            const data = JSON.parse(event.data);
            this.handleMessage(data);
          } catch (e) {
            console.error('[RegistryClient] Failed to parse message:', e);
          }
        };

        this.ws.onerror = (error) => {
          console.error('[RegistryClient] WebSocket error:', error);
          this.isConnected.set(false);
        };

        this.ws.onclose = () => {
          console.log('[RegistryClient] WebSocket closed');
          this.isConnected.set(false);
          this.stopHeartbeat();
          this.attemptReconnect(resolve, reject);
        };
      } catch (e) {
        reject(e);
      }
    });
  }

  private handleMessage(data: any): void {
    if (data.message_type === 'registry_state' && data.state) {
      const state: RegistryState = data.state;
      this.registryState.set(state);
    } else if (data.message_type === 'registry_event' && data.event) {
      const event: RegistryEvent = data.event;
      
      // Update events store
      this.events.update(events => {
        const updated = [event, ...events];
        return updated.slice(0, 1000); // Keep last 1000 events
      });
    } else if (data.message_type === 'pong') {
      // Heartbeat response
    }
  }

  private resubscribe(): void {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify({
        action: 'subscribe',
        filters: this.filters
      }));
    }
  }

  private startHeartbeat(): void {
    this.heartbeatInterval = setInterval(() => {
      if (this.ws && this.ws.readyState === WebSocket.OPEN) {
        this.ws.send(JSON.stringify({ action: 'ping' }));
      }
    }, 30000);
  }

  private stopHeartbeat(): void {
    if (this.heartbeatInterval) {
      clearInterval(this.heartbeatInterval);
    }
  }

  private attemptReconnect(resolve: any, reject: any): void {
    if (this.reconnectAttempts < this.maxReconnectAttempts) {
      this.reconnectAttempts++;
      const delay = Math.min(this.reconnectDelay * this.reconnectAttempts, this.maxReconnectDelay);
      console.log(`[RegistryClient] Reconnecting in ${delay}ms (attempt ${this.reconnectAttempts})`);
      setTimeout(() => this.connect().then(resolve).catch(reject), delay);
    } else {
      reject(new Error('Max reconnection attempts reached'));
    }
  }

  disconnect(): void {
    this.stopHeartbeat();
    if (this.ws) {
      this.ws.close();
      this.ws = null;
    }
    this.isConnected.set(false);
  }
}

// Singleton instance
let instance: RegistryLiveClient | null = null;

export function getRegistryLiveClient(baseUrl: string = ''): RegistryLiveClient {
  if (!instance) {
    instance = new RegistryLiveClient(baseUrl);
  }
  return instance;
}
