// Live data client with WebSocket + polling fallback abstraction
// Provides unified interface for real-time updates

import { writable, type Writable } from 'svelte/store';

export type ConnectionState = 'connecting' | 'connected' | 'polling' | 'disconnected';

export interface LiveEvent {
  type: string;
  data: Record<string, any>;
}

interface ConnectionStatus {
  state: ConnectionState;
  lastUpdate: number;
  reconnectAttempts: number;
}

class LiveClient {
  private ws: WebSocket | null = null;
  private wsUrl: string;
  private pollingUrl: string;
  private pollingIntervals: Map<string, number> = new Map();
  private subscriptions: Set<string> = new Set();
  private eventCallbacks: Map<string, Array<(event: LiveEvent) => void>> = new Map();
  private status: Writable<ConnectionStatus>;
  private statusValue: ConnectionStatus;
  private reconnectDelay = 1000; // Start with 1 second
  private maxReconnectDelay = 30000; // Max 30 seconds
  private heartbeatTimeout: number | null = null;
  private isAttemptingWs = true;

  constructor() {
    // Determine WebSocket URL
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const host = window.location.host;
    this.wsUrl = `${protocol}//${host}/ws/live`;
    this.pollingUrl = '/api/live';

    // Initialize status store
    this.statusValue = {
      state: 'disconnected',
      lastUpdate: Date.now(),
      reconnectAttempts: 0
    };
    this.status = writable(this.statusValue);
  }

  /**
   * Get connection status as a readable store
   */
  public getStatus(): Writable<ConnectionStatus> {
    return this.status;
  }

  /**
   * Subscribe to a channel (runtime_summary, artifacts, etc.)
   */
  public async subscribe(
    channel: string,
    callback: (event: LiveEvent) => void
  ): Promise<void> {
    // Register callback
    if (!this.eventCallbacks.has(channel)) {
      this.eventCallbacks.set(channel, []);
    }
    this.eventCallbacks.get(channel)!.push(callback);

    // Add subscription
    if (!this.subscriptions.has(channel)) {
      this.subscriptions.add(channel);

      // Send subscription message via WebSocket (if connected)
      if (this.ws && this.ws.readyState === WebSocket.OPEN) {
        this.ws.send(
          JSON.stringify({
            action: 'subscribe',
            channel
          })
        );
      }

      // Start polling (if not using WebSocket)
      if (!this.ws || this.ws.readyState !== WebSocket.OPEN) {
        this.startPolling(channel);
      }
    }
  }

  /**
   * Unsubscribe from a channel
   */
  public async unsubscribe(
    channel: string,
    callback?: (event: LiveEvent) => void
  ): Promise<void> {
    if (callback) {
      const callbacks = this.eventCallbacks.get(channel) || [];
      const index = callbacks.indexOf(callback);
      if (index > -1) {
        callbacks.splice(index, 1);
      }
    } else {
      this.eventCallbacks.delete(channel);
    }

    // Remove subscription if no more callbacks
    if (!this.eventCallbacks.has(channel) || this.eventCallbacks.get(channel)!.length === 0) {
      this.subscriptions.delete(channel);

      // Send unsubscribe message via WebSocket (if connected)
      if (this.ws && this.ws.readyState === WebSocket.OPEN) {
        this.ws.send(
          JSON.stringify({
            action: 'unsubscribe',
            channel
          })
        );
      }

      // Stop polling
      this.stopPolling(channel);
    }
  }

  /**
   * Connect to live data feed (tries WebSocket, falls back to polling)
   */
  public async connect(): Promise<void> {
    if (this.statusValue.state === 'connected' || this.statusValue.state === 'polling') {
      return; // Already connected
    }

    this.updateStatus('connecting', 0);

    if (this.isAttemptingWs) {
      await this.connectWebSocket();
    } else {
      // Skip WebSocket, go straight to polling
      this.startAllPolling();
    }
  }

  /**
   * Disconnect from live data feed
   */
  public async disconnect(): Promise<void> {
    if (this.ws) {
      this.ws.close();
      this.ws = null;
    }

    // Stop all polling
    for (const channel of this.subscriptions) {
      this.stopPolling(channel);
    }

    this.updateStatus('disconnected', 0);
  }

  /**
   * Try to connect via WebSocket
   */
  private async connectWebSocket(): Promise<void> {
    try {
      this.ws = new WebSocket(this.wsUrl);

      this.ws.onopen = () => {
        this.reconnectDelay = 1000; // Reset backoff
        this.statusValue.reconnectAttempts = 0;
        this.updateStatus('connected', 0);

        // Resubscribe to all channels
        for (const channel of this.subscriptions) {
          this.ws!.send(
            JSON.stringify({
              action: 'subscribe',
              channel
            })
          );
        }

        // Set up heartbeat timeout
        this.setupHeartbeatTimeout();
      };

      this.ws.onmessage = (event) => {
        this.clearHeartbeatTimeout();
        this.setupHeartbeatTimeout();

        try {
          const message = JSON.parse(event.data);

          if (message.type === 'ping') {
            // Heartbeat, no action needed
            return;
          }

          if (message.type === 'error') {
            console.error('WebSocket error:', message.message);
            return;
          }

          // Emit event to subscribers
          this.emitEvent(message);
        } catch (err) {
          console.error('Failed to parse WebSocket message:', err);
        }
      };

      this.ws.onerror = (err) => {
        console.error('WebSocket error:', err);
        this.handleWebSocketFailure();
      };

      this.ws.onclose = () => {
        console.log('WebSocket closed');
        this.handleWebSocketFailure();
      };
    } catch (err) {
      console.error('Failed to create WebSocket:', err);
      this.handleWebSocketFailure();
    }
  }

  /**
   * Handle WebSocket connection failure (fallback to polling)
   */
  private handleWebSocketFailure(): void {
    this.ws = null;

    // If we haven't exhausted retry attempts, try again
    if (this.statusValue.reconnectAttempts < 5) {
      this.statusValue.reconnectAttempts++;
      this.updateStatus('polling', this.statusValue.reconnectAttempts);

      const delay = Math.min(
        this.reconnectDelay * Math.pow(2, this.statusValue.reconnectAttempts - 1),
        this.maxReconnectDelay
      );

      setTimeout(() => {
        if (!this.ws) {
          this.connectWebSocket();
        }
      }, delay);
    } else {
      // Exhausted retries, use polling
      console.log('WebSocket connection failed, falling back to polling');
      this.isAttemptingWs = false;
      this.startAllPolling();
    }
  }

  /**
   * Start polling for a channel
   */
  private startPolling(channel: string): void {
    if (this.pollingIntervals.has(channel)) {
      return; // Already polling
    }

    // Poll every 2 seconds
    const interval = window.setInterval(async () => {
      try {
        const response = await fetch(`${this.pollingUrl}/${channel}`, {
          credentials: 'include'
        });

        if (response.status === 204) {
          // No real event on the channel yet (AP-1: never fabricated) —
          // an empty 204 body is not JSON, so don't try to parse it.
          this.updateStatus(this.statusValue.state, this.statusValue.reconnectAttempts);
          return;
        }

        if (!response.ok) {
          console.error(`Polling failed for ${channel}: ${response.statusText}`);
          return;
        }

        const data = await response.json();

        // Emit event
        if (data) {
          this.emitEvent(data);
        }

        this.updateStatus(this.statusValue.state, this.statusValue.reconnectAttempts);
      } catch (err) {
        console.error(`Polling error for ${channel}:`, err);
      }
    }, 2000);

    this.pollingIntervals.set(channel, interval);
  }

  /**
   * Stop polling for a channel
   */
  private stopPolling(channel: string): void {
    const interval = this.pollingIntervals.get(channel);
    if (interval) {
      clearInterval(interval);
      this.pollingIntervals.delete(channel);
    }
  }

  /**
   * Start polling for all subscriptions
   */
  private startAllPolling(): void {
    for (const channel of this.subscriptions) {
      if (!this.pollingIntervals.has(channel)) {
        this.startPolling(channel);
      }
    }

    if (this.subscriptions.size > 0) {
      this.updateStatus('polling', 0);
    }
  }

  /**
   * Set up heartbeat timeout (disconnect if no heartbeat for 90 seconds)
   */
  private setupHeartbeatTimeout(): void {
    this.clearHeartbeatTimeout();
    this.heartbeatTimeout = window.setTimeout(() => {
      console.warn('Heartbeat timeout, reconnecting...');
      if (this.ws) {
        this.ws.close();
      }
    }, 90000);
  }

  /**
   * Clear heartbeat timeout
   */
  private clearHeartbeatTimeout(): void {
    if (this.heartbeatTimeout !== null) {
      clearTimeout(this.heartbeatTimeout);
      this.heartbeatTimeout = null;
    }
  }

  /**
   * Emit event to all subscribers of that channel
   */
  private emitEvent(event: LiveEvent): void {
    // Extract channel from event type
    const channel = event.type.replace(/_/g, '_');

    const callbacks = this.eventCallbacks.get(channel) || [];
    for (const callback of callbacks) {
      try {
        callback(event);
      } catch (err) {
        console.error('Event callback error:', err);
      }
    }
  }

  /**
   * Update connection status
   */
  private updateStatus(state: ConnectionState, reconnectAttempts: number): void {
    this.statusValue = {
      state,
      lastUpdate: Date.now(),
      reconnectAttempts
    };
    this.status.set(this.statusValue);
  }
}

// Global singleton
let client: LiveClient | null = null;

export function getLiveClient(): LiveClient {
  if (!client) {
    client = new LiveClient();
  }
  return client;
}

export function resetLiveClient(): void {
  if (client) {
    client.disconnect();
    client = null;
  }
}
