/**
 * Cluster Live WebSocket Client
 * 
 * Real-time mesh cluster state updates:
 * - Node join/leave events
 * - Cluster membership changes
 * - Topology changes
 * - Network partition detection
 */

import { writable, type Writable } from 'svelte/store';

export interface ClusterNode {
  node_id: string;
  endpoint: string;
  health_status: 'healthy' | 'degraded' | 'unhealthy' | 'disconnected';
  last_heartbeat: string;
  uptime_seconds: number;
  version: string;
}

export interface ClusterTopology {
  cluster_id: string;
  cluster_size: number;
  nodes: ClusterNode[];
  timestamp: string;
  view_vector?: Record<string, number>;
}

export interface ClusterEvent {
  event_id: string;
  event_type: 'node_joined' | 'node_left' | 'node_failed' | 'partition_detected' | 'topology_changed';
  timestamp: string;
  node_id?: string;
  affected_nodes?: string[];
  partition_id?: string;
}

export class ClusterLiveClient {
  private ws: WebSocket | null = null;
  private wsUrl: string;
  private restUrl: string;
  private isConnected: Writable<boolean>;
  private topology: Writable<ClusterTopology | null>;
  private events: Writable<ClusterEvent[]>;
  private reconnectAttempts = 0;
  private maxReconnectAttempts = 10;
  private reconnectDelay = 1000;
  private maxReconnectDelay = 30000;
  private heartbeatInterval: any;

  constructor(baseUrl: string = '') {
    const protocol = baseUrl ? new URL(baseUrl).protocol : window.location.protocol;
    const host = baseUrl ? new URL(baseUrl).host : window.location.host;
    
    const wsProtocol = protocol === 'https:' ? 'wss:' : 'ws:';
    
    this.wsUrl = `${wsProtocol}//${host}/ws/cluster`;
    this.restUrl = `${protocol}//${host}`;

    this.isConnected = writable(false);
    this.topology = writable(null);
    this.events = writable([]);
  }

  /**
   * Get connection state as a readable store
   */
  getConnectionState(): Writable<boolean> {
    return this.isConnected;
  }

  /**
   * Get cluster topology store
   */
  getTopology(): Writable<ClusterTopology | null> {
    return this.topology;
  }

  /**
   * Get cluster events stream
   */
  getEvents(): Writable<ClusterEvent[]> {
    return this.events;
  }

  /**
   * Connect to cluster WebSocket
   */
  async connect(): Promise<void> {
    return new Promise((resolve, reject) => {
      try {
        this.ws = new WebSocket(this.wsUrl);

        this.ws.onopen = () => {
          console.log('[ClusterClient] Connected to cluster WebSocket');
          this.reconnectAttempts = 0;
          this.reconnectDelay = 1000;
          this.isConnected.set(true);

          // Start heartbeat
          this.startHeartbeat();

          // Subscribe to cluster updates
          this.subscribe();

          resolve();
        };

        this.ws.onmessage = (event) => {
          try {
            const data = JSON.parse(event.data);
            this.handleMessage(data);
          } catch (e) {
            console.error('[ClusterClient] Failed to parse message:', e);
          }
        };

        this.ws.onerror = (error) => {
          console.error('[ClusterClient] WebSocket error:', error);
          this.isConnected.set(false);
        };

        this.ws.onclose = () => {
          console.log('[ClusterClient] WebSocket closed');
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
    if (data.message_type === 'topology' && data.topology) {
      const topology: ClusterTopology = data.topology;
      this.topology.set(topology);
    } else if (data.message_type === 'cluster_event' && data.event) {
      const event: ClusterEvent = data.event;
      
      // Update events store
      this.events.update(events => {
        const updated = [event, ...events];
        return updated.slice(0, 1000); // Keep last 1000 events
      });
    } else if (data.message_type === 'pong') {
      // Heartbeat response
    }
  }

  private subscribe(): void {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify({
        action: 'subscribe',
        channels: ['topology', 'membership', 'health']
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
      console.log(`[ClusterClient] Reconnecting in ${delay}ms (attempt ${this.reconnectAttempts})`);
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
let instance: ClusterLiveClient | null = null;

export function getClusterLiveClient(baseUrl: string = ''): ClusterLiveClient {
  if (!instance) {
    instance = new ClusterLiveClient(baseUrl);
  }
  return instance;
}
