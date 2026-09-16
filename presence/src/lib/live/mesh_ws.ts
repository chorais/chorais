/**
 * Mesh live telemetry WebSocket client (CEIT-2.8.5.3)
 * 
 * Handles real-time telemetry streaming with auto-reconnection,
 * subscription management, and reactive updates.
 */

import { writable, type Writable } from 'svelte/store';

export interface TelemetryEvent {
  event_id: string;
  event_type: string;
  timestamp_utc: string;
  node_id: string;
  severity: 'info' | 'warning' | 'critical';
  subsystem: string;
  change_sequence: number;
  correlation_id?: string;
  metadata?: Record<string, any>;
  [key: string]: any;
}

export interface TelemetryMessage {
  message_type: 'event' | 'subscription_ack' | 'error' | 'pong';
  event?: TelemetryEvent;
  error_reason?: string;
  timestamp_utc: string;
}

export interface SubscriptionRequest {
  action: 'subscribe' | 'unsubscribe' | 'ping';
  subscription_id?: string;
  subscription_type?: string;
  node_ids?: string[];
  subsystems?: string[];
  metric_types?: string[];
  min_severity?: string;
}

export class MeshLiveTelemetryClient {
  private ws: WebSocket | null = null;
  private url: string;
  private isConnected: WritableWrapped<boolean>;
  private isReconnecting: WritableWrapped<boolean>;
  private events: Writable<TelemetryEvent[]>;
  private reconnectAttempts = 0;
  private maxReconnectAttempts = 10;
  private reconnectDelay = 1000; // ms
  private maxReconnectDelay = 30000; // ms
  private heartbeatInterval: any;
  private subscriptions: Map<string, SubscriptionRequest> = new Map();

  constructor(url: string = '/api/mesh/telemetry/ws') {
    this.url = url;
    this.isConnected = writable(false);
    this.isReconnecting = writable(false);
    this.events = writable([]);
  }

  /**
   * Connect to telemetry WebSocket.
   */
  connect(): Promise<void> {
    return new Promise((resolve, reject) => {
      try {
        this.ws = new WebSocket(this.url);

        this.ws.onopen = () => {
          console.log('[MeshLiveTelemetry] Connected');
          this.reconnectAttempts = 0;
          this.reconnectDelay = 1000;
          this.isConnected.set(true);
          this.isReconnecting.set(false);

          // Start heartbeat
          this.startHeartbeat();

          // Re-subscribe to all subscriptions
          this.resubscribeAll();

          resolve();
        };

        this.ws.onmessage = (event) => {
          try {
            const message: TelemetryMessage = JSON.parse(event.data);

            if (message.message_type === 'event' && message.event) {
              // Add event to store
              this.events.update((events) => {
                const updated = [message.event!, ...events];
                // Keep only last 1000 events
                return updated.slice(0, 1000);
              });
            } else if (message.message_type === 'subscription_ack') {
              console.log('[MeshLiveTelemetry] Subscription acknowledged');
            } else if (message.message_type === 'error') {
              console.error('[MeshLiveTelemetry] Error:', message.error_reason);
            } else if (message.message_type === 'pong') {
              // Heartbeat response - no action needed
            }
          } catch (e) {
            console.error('[MeshLiveTelemetry] Failed to parse message:', e);
          }
        };

        this.ws.onerror = (event) => {
          console.error('[MeshLiveTelemetry] WebSocket error:', event);
          reject(new Error('WebSocket error'));
        };

        this.ws.onclose = () => {
          console.log('[MeshLiveTelemetry] Connection closed');
          this.isConnected.set(false);
          this.stopHeartbeat();

          // Attempt reconnect
          this.reconnect();
        };
      } catch (e) {
        reject(e);
      }
    });
  }

  /**
   * Reconnect with exponential backoff.
   */
  private reconnect(): void {
    if (this.reconnectAttempts >= this.maxReconnectAttempts) {
      console.error('[MeshLiveTelemetry] Max reconnect attempts reached');
      this.isReconnecting.set(false);
      return;
    }

    this.isReconnecting.set(true);
    this.reconnectAttempts++;

    // Exponential backoff
    const delay = Math.min(
      this.reconnectDelay * Math.pow(2, this.reconnectAttempts - 1),
      this.maxReconnectDelay
    );

    console.log(`[MeshLiveTelemetry] Reconnecting in ${delay}ms (attempt ${this.reconnectAttempts})`);

    setTimeout(() => {
      this.connect().catch((e) => {
        console.error('[MeshLiveTelemetry] Reconnect failed:', e);
      });
    }, delay);
  }

  /**
   * Re-subscribe to all stored subscriptions.
   */
  private resubscribeAll(): void {
    for (const req of this.subscriptions.values()) {
      this.sendMessage(req);
    }
  }

  /**
   * Start periodic heartbeat.
   */
  private startHeartbeat(): void {
    this.heartbeatInterval = setInterval(() => {
      this.ping();
    }, 30000); // Every 30 seconds
  }

  /**
   * Stop heartbeat.
   */
  private stopHeartbeat(): void {
    if (this.heartbeatInterval) {
      clearInterval(this.heartbeatInterval);
      this.heartbeatInterval = null;
    }
  }

  /**
   * Send ping to keep connection alive.
   */
  private ping(): void {
    if (this.ws?.readyState === WebSocket.OPEN) {
      this.sendMessage({ action: 'ping' });
    }
  }

  /**
   * Subscribe to events.
   */
  subscribe(req: SubscriptionRequest): void {
    const subId = req.subscription_id || `sub_${Date.now()}`;
    req.subscription_id = subId;
    this.subscriptions.set(subId, req);

    if (this.ws?.readyState === WebSocket.OPEN) {
      this.sendMessage(req);
    }
  }

  /**
   * Send message to server.
   */
  private sendMessage(msg: any): void {
    if (this.ws?.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify(msg));
    }
  }

  /**
   * Disconnect from telemetry WebSocket.
   */
  disconnect(): void {
    this.stopHeartbeat();
    this.subscriptions.clear();
    if (this.ws) {
      this.ws.close();
      this.ws = null;
    }
    this.isConnected.set(false);
  }

  /**
   * Get connection status store.
   */
  getConnectedStore(): Writable<boolean> {
    return this.isConnected;
  }

  /**
   * Get reconnecting status store.
   */
  getReconnectingStore(): Writable<boolean> {
    return this.isReconnecting;
  }

  /**
   * Get events store.
   */
  getEventsStore(): Writable<TelemetryEvent[]> {
    return this.events;
  }

  /**
   * Clear all events.
   */
  clearEvents(): void {
    this.events.set([]);
  }

  /**
   * Filter events by criteria.
   */
  filterEvents(
    predicate: (event: TelemetryEvent) => boolean
  ): TelemetryEvent[] {
    let result: TelemetryEvent[] = [];
    this.events.subscribe((events) => {
      result = events.filter(predicate);
    });
    return result;
  }
}

/**
 * Writable wrapper with type safety.
 */
interface WritableWrapped<T> {
  subscribe(this: void, subscription: (value: T) => void | (() => void)): () => void;
  set(this: void, value: T): void;
  update(this: void, updater: (value: T) => T): void;
}

// Create global client singleton
let globalClient: MeshLiveTelemetryClient | null = null;

export function getMeshLiveTelemetryClient(): MeshLiveTelemetryClient {
  if (!globalClient) {
    globalClient = new MeshLiveTelemetryClient();
  }
  return globalClient;
}

export function createMeshLiveTelemetryClient(
  url: string = '/api/mesh/telemetry/ws'
): MeshLiveTelemetryClient {
  return new MeshLiveTelemetryClient(url);
}
