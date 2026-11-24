/**
 * Observability Live WebSocket Client
 * 
 * Real-time observability and telemetry streaming:
 * - Runtime execution events
 * - Performance metrics
 * - Error and warning logs
 * - Trace data streaming
 */

import { writable, type Writable } from 'svelte/store';

export interface ObservabilityEvent {
  event_id: string;
  timestamp: string;
  severity: 'info' | 'debug' | 'warning' | 'error' | 'critical';
  category: 'execution' | 'performance' | 'error' | 'trace' | 'telemetry';
  message: string;
  metadata?: Record<string, any>;
  source_node?: string;
  source_component?: string;
}

export class ObservabilityLiveClient {
  private ws: WebSocket | null = null;
  private wsUrl: string;
  private restUrl: string;
  private isConnected: Writable<boolean>;
  private events: Writable<ObservabilityEvent[]>;
  private reconnectAttempts = 0;
  private maxReconnectAttempts = 10;
  private reconnectDelay = 1000;
  private maxReconnectDelay = 30000;
  private heartbeatInterval: any;
  private filters: {
    severity?: string[];
    category?: string[];
    source_node?: string;
  } = {};

  constructor(baseUrl: string = '') {
    const protocol = baseUrl ? new URL(baseUrl).protocol : window.location.protocol;
    const host = baseUrl ? new URL(baseUrl).host : window.location.host;
    
    const wsProtocol = protocol === 'https:' ? 'wss:' : 'ws:';
    
    this.wsUrl = `${wsProtocol}//${host}/ws/observability`;
    this.restUrl = `${protocol}//${host}`;

    this.isConnected = writable(false);
    this.events = writable([]);
  }

  /**
   * Get connection state as a readable store
   */
  getConnectionState(): Writable<boolean> {
    return this.isConnected;
  }

  /**
   * Get observability events stream store
   */
  getEvents(): Writable<ObservabilityEvent[]> {
    return this.events;
  }

  /**
   * Set filters for events
   */
  setFilters(filters: typeof this.filters): void {
    this.filters = filters;
    this.resubscribe();
  }

  /**
   * Connect to observability WebSocket
   */
  async connect(): Promise<void> {
    return new Promise((resolve, reject) => {
      try {
        this.ws = new WebSocket(this.wsUrl);

        this.ws.onopen = () => {
          console.log('[ObservabilityClient] Connected to observability WebSocket');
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
            console.error('[ObservabilityClient] Failed to parse message:', e);
          }
        };

        this.ws.onerror = (error) => {
          console.error('[ObservabilityClient] WebSocket error:', error);
          this.isConnected.set(false);
        };

        this.ws.onclose = () => {
          console.log('[ObservabilityClient] WebSocket closed');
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
    if (data.message_type === 'observability_event' && data.event) {
      const event: ObservabilityEvent = data.event;
      
      // Update events store
      this.events.update(events => {
        const updated = [event, ...events];
        return updated.slice(0, 5000); // Keep last 5000 events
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
      console.log(`[ObservabilityClient] Reconnecting in ${delay}ms (attempt ${this.reconnectAttempts})`);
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
let instance: ObservabilityLiveClient | null = null;

export function getObservabilityLiveClient(baseUrl: string = ''): ObservabilityLiveClient {
  if (!instance) {
    instance = new ObservabilityLiveClient(baseUrl);
  }
  return instance;
}
