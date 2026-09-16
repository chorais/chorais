/**
 * Presence Live WebSocket Client
 * 
 * Real-time presence data streaming from Sutarti runtime:
 * - Node presence and health status
 * - Node observability metrics
 * - Mesh membership changes
 * - Live cluster state updates
 */

import { writable, type Writable } from 'svelte/store';

export interface NodePresence {
  node_id: string;
  node_health: 'healthy' | 'degraded' | 'unhealthy';
  node_runtime_state: string;
  node_registry_state: Record<string, any>;
  node_observability_state: Record<string, any>;
  last_heartbeat: string;
  timestamp: string;
}

export interface ClusterMembership {
  mesh_id: string;
  cluster_size: number;
  nodes: NodePresence[];
  timestamp: string;
}

export interface PresenceEvent {
  event_id: string;
  event_type: 'node_joined' | 'node_left' | 'health_change' | 'registry_update' | 'observability_update';
  node_id: string;
  timestamp: string;
  data: Record<string, any>;
}

export class PresenceLiveClient {
  private ws: WebSocket | null = null;
  private wsUrl: string;
  private restUrl: string;
  private isConnected: Writable<boolean>;
  private nodePresence: Writable<Map<string, NodePresence>>;
  private clusterMembership: Writable<ClusterMembership | null>;
  private events: Writable<PresenceEvent[]>;
  private reconnectAttempts = 0;
  private maxReconnectAttempts = 10;
  private reconnectDelay = 1000;
  private maxReconnectDelay = 30000;
  private heartbeatInterval: any;
  private subscriptions: Set<string> = new Set();

  constructor(baseUrl: string = '') {
    const protocol = baseUrl ? new URL(baseUrl).protocol : window.location.protocol;
    const host = baseUrl ? new URL(baseUrl).host : window.location.host;
    
    const wsProtocol = protocol === 'https:' ? 'wss:' : 'ws:';
    const wsHost = baseUrl ? host : window.location.host;
    
    this.wsUrl = `${wsProtocol}//${wsHost}/ws/presence`;
    this.restUrl = `${protocol}//${host}`;

    this.isConnected = writable(false);
    this.nodePresence = writable(new Map());
    this.clusterMembership = writable(null);
    this.events = writable([]);
  }

  /**
   * Get connection state as a readable store
   */
  getConnectionState(): Writable<boolean> {
    return this.isConnected;
  }

  /**
   * Get node presence map store (node_id -> NodePresence)
   */
  getNodePresence(): Writable<Map<string, NodePresence>> {
    return this.nodePresence;
  }

  /**
   * Get cluster membership store
   */
  getClusterMembership(): Writable<ClusterMembership | null> {
    return this.clusterMembership;
  }

  /**
   * Get presence events stream
   */
  getEvents(): Writable<PresenceEvent[]> {
    return this.events;
  }

  /**
   * Connect to presence WebSocket
   */
  async connect(): Promise<void> {
    return new Promise((resolve, reject) => {
      try {
        this.ws = new WebSocket(this.wsUrl);

        this.ws.onopen = () => {
          console.log('[PresenceClient] Connected to presence WebSocket');
          this.reconnectAttempts = 0;
          this.reconnectDelay = 1000;
          this.isConnected.set(true);

          // Start heartbeat
          this.startHeartbeat();

          // Subscribe to default channels
          this.subscribeToAll();

          resolve();
        };

        this.ws.onmessage = (event) => {
          try {
            const data = JSON.parse(event.data);
            this.handleMessage(data);
          } catch (e) {
            console.error('[PresenceClient] Failed to parse message:', e);
          }
        };

        this.ws.onerror = (error) => {
          console.error('[PresenceClient] WebSocket error:', error);
          this.isConnected.set(false);
        };

        this.ws.onclose = () => {
          console.log('[PresenceClient] WebSocket closed');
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
    if (data.message_type === 'presence_event' && data.event) {
      const event: PresenceEvent = data.event;
      
      // Update events store
      this.events.update(events => {
        const updated = [event, ...events];
        return updated.slice(0, 1000); // Keep last 1000 events
      });

      // Update node presence based on event type
      if (event.event_type === 'node_joined' || event.event_type === 'health_change' || event.event_type === 'observability_update') {
        const presence = data.node_presence as NodePresence;
        if (presence) {
          this.nodePresence.update(map => {
            map.set(event.node_id, presence);
            return map;
          });
        }
      } else if (event.event_type === 'node_left') {
        this.nodePresence.update(map => {
          map.delete(event.node_id);
          return map;
        });
      }
    } else if (data.message_type === 'cluster_membership') {
      const membership: ClusterMembership = data.membership;
      this.clusterMembership.set(membership);
    } else if (data.message_type === 'pong') {
      // Heartbeat response
    }
  }

  private subscribeToAll(): void {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify({
        action: 'subscribe',
        channels: ['presence', 'cluster', 'health']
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
      console.log(`[PresenceClient] Reconnecting in ${delay}ms (attempt ${this.reconnectAttempts})`);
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
let instance: PresenceLiveClient | null = null;

export function getPresenceLiveClient(baseUrl: string = ''): PresenceLiveClient {
  if (!instance) {
    instance = new PresenceLiveClient(baseUrl);
  }
  return instance;
}
