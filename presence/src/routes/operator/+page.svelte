<script lang="ts">
  // AD2-WP3.4 (ALPHA-DEMO:2) — operator execution traceability surface.
  //
  // Every displayed value arrives from the real `executions` live channel or
  // the real `/api/runtime/summary` endpoint (served by the sutarti runtime
  // process). AP-1 rules:
  //  - governance outcomes render ONLY when the real execution carried them
  //    (the plain provider path carries {} — surfaced as absent, never
  //    fabricated);
  //  - failures render as failures, never as model output;
  //  - the empty state says no events exist — nothing is invented.
  import { onDestroy } from 'svelte';
  import { getLiveClient, type LiveEvent } from '$lib/api/live';
  import { getRuntimeSummary, type RuntimeSummary } from '$lib/api/runtime';

  interface ExecutionEventData {
    exec_id: string;
    phase: string;
    node_id: string;
    actor_reference?: string | null;
    actor_type?: string | null;
    provider?: string | null;
    model?: string | null;
    status?: string | null;
    trace_hash?: string | null;
    governance_outcomes?: Record<string, any> | null;
    output?: string | null;
    error?: string | null;
    timestamp: string;
  }

  interface ConnectionStatus {
    state: string;
    lastUpdate: number;
    reconnectAttempts: number;
  }

  let events: ExecutionEventData[] = [];
  let summary: RuntimeSummary | null = null;
  let summaryError: string | null = null;
  let connectionState: string = 'disconnected';

  const liveClient = getLiveClient();
  const unsubscribeStatus = liveClient.getStatus().subscribe((status: ConnectionStatus) => {
    connectionState = status.state;
  });

  async function handleEvent(event: LiveEvent) {
    if (event.type !== 'executions') return;
    events = [event.data as ExecutionEventData, ...events].slice(0, 50);
  }

  async function load() {
    try {
      summary = await getRuntimeSummary();
      summaryError = null;
    } catch (err) {
      summaryError = err instanceof Error ? err.message : 'Runtime summary unavailable';
      summary = null;
    }
    await liveClient.subscribe('executions', handleEvent);
    await liveClient.connect();
  }

  load();

  onDestroy(() => {
    unsubscribeStatus();
    liveClient.unsubscribe('executions', handleEvent);
  });

  function shortHash(hash: string | null | undefined): string {
    return hash ? `${hash.slice(0, 12)}…` : '';
  }

  // Presentation-only extraction mirroring the personas surface (AP-1):
  // when the real output is a persona JSON container, display its argument;
  // otherwise render the raw output unchanged. Nothing is invented.
  function displayOutput(output: string | null | undefined): string {
    if (!output || !output.trim().startsWith('{')) return output ?? '';
    try {
      const parsed = JSON.parse(output);
      if (parsed && typeof parsed === 'object' && typeof parsed.argument === 'string') {
        return parsed.argument;
      }
    } catch {
      /* not a container — render raw */
    }
    return output;
  }
</script>

<div class="operator-page">
  <div class="page-header">
    <h1>Operator — Execution Traceability</h1>
    <p class="tagline">
      Governed determinism you can watch: every event below originates from a
      real execution. Trace hashes are the determinism evidence; governance
      outcomes are shown only when the run carried them.
    </p>
  </div>

  <div class="status-strip">
    {#if summaryError}
      <span class="state-chip disconnected" title={summaryError}>runtime summary unavailable</span>
    {:else if summary}
      <span class="state-chip {summary.status}">runtime: {summary.status}</span>
      <span class="muted">{summary.mode} · v{summary.version} · up {summary.uptime}s</span>
    {/if}
    <span class="state-chip {connectionState}">feed: {connectionState}</span>
  </div>

  {#if events.length === 0}
    <div class="empty-panel">
      <p>No execution events observed yet.</p>
      <p class="muted">
        Execute a governed persona request (Ask the Personas) and the
        execution lifecycle will appear here as it happens.
      </p>
    </div>
  {:else}
    <div class="event-list">
      {#each events as event (event.exec_id + event.phase + event.timestamp)}
        <div class="event-card" class:failed={event.phase === 'failed'}>
          <div class="event-head">
            <span class="phase-chip {event.phase}">{event.phase}</span>
            <code class="exec-id">{event.exec_id}</code>
            <span class="muted">{event.timestamp}</span>
          </div>

          <dl>
            {#if event.actor_reference}
              <dt>Actor</dt>
              <dd>
                {event.actor_reference}
                {#if event.provider}
                  <span class="muted">via {event.provider}{#if event.model}&nbsp;({event.model}){/if}</span>
                {/if}
              </dd>
            {/if}

            {#if event.trace_hash}
              <dt>Trace hash</dt>
              <dd><code class="trace-hash" title={event.trace_hash}>{shortHash(event.trace_hash)}</code></dd>
            {/if}

            {#if event.governance_outcomes && Object.keys(event.governance_outcomes).length}
              <dt>Governance outcomes</dt>
              <dd><code>{JSON.stringify(event.governance_outcomes)}</code></dd>
            {/if}

            {#if event.output}
              <dt>Output</dt>
              <dd class="output">{displayOutput(event.output)}</dd>
            {/if}

            {#if event.error}
              <dt>Failure</dt>
              <dd class="failure-text">{event.error}</dd>
            {/if}
          </dl>
        </div>
      {/each}
    </div>
  {/if}
</div>

<style lang="scss">
  .operator-page {
    max-width: 860px;
    margin: 0 auto;
    padding: $spacing-lg;

    .page-header {
      h1 {
        margin: 0 0 $spacing-xs 0;
      }

      .tagline {
        color: $color-text-muted;
        margin: 0 0 $spacing-lg 0;
      }
    }

    .status-strip {
      display: flex;
      align-items: center;
      gap: $spacing-md;
      margin-bottom: $spacing-lg;

      .muted {
        color: $color-text-muted;
        font-size: 0.85rem;
      }
    }

    .state-chip {
      border: 1px solid $color-border;
      border-radius: 999px;
      padding: $spacing-xs $spacing-md;
      font-size: 0.8rem;
      background: rgba(15, 39, 71, 0.65);

      &.healthy,
      &.connected {
        border-color: $color-success;
        color: $color-success;
      }

      &.polling {
        border-color: $color-info;
        color: $color-info;
      }

      &.failed,
      &.unhealthy,
      &.disconnected {
        border-color: $color-error;
        color: $color-error;
      }
    }

    .empty-panel {
      background: rgba(15, 39, 71, 0.65);
      border: 1px dashed $color-border;
      border-radius: 8px;
      padding: $spacing-xl;
      text-align: center;

      p {
        margin: 0 0 $spacing-xs 0;
      }

      .muted {
        color: $color-text-muted;
        font-size: 0.9rem;
      }
    }

    .event-list {
      display: grid;
      gap: $spacing-md;
    }

    .event-card {
      background: rgba(15, 39, 71, 0.65);
      border: 1px solid $color-border;
      border-radius: 8px;
      padding: $spacing-md $spacing-lg;

      &.failed {
        border-color: rgba($color-error, 0.4);
      }

      .event-head {
        display: flex;
        align-items: center;
        gap: $spacing-md;

        .exec-id {
          font-family: $font-family-mono;
          font-size: 0.85rem;
        }

        .muted {
          color: $color-text-muted;
          font-size: 0.8rem;
          margin-left: auto;
        }
      }

      .phase-chip {
        text-transform: uppercase;
        font-size: 0.7rem;
        letter-spacing: 0.05em;
        border-radius: 4px;
        padding: 2px $spacing-sm;
        background: rgba($color-info, 0.12);
        color: $color-info;

        &.completed {
          background: rgba($color-success, 0.12);
          color: $color-success;
        }

        &.failed {
          background: rgba($color-error, 0.12);
          color: $color-error;
        }
      }

      dl {
        margin: $spacing-sm 0 0 0;

        dt {
          font-size: 0.75rem;
          text-transform: uppercase;
          letter-spacing: 0.05em;
          color: $color-text-muted;
          margin-top: $spacing-sm;

          &:first-child {
            margin-top: 0;
          }
        }

        dd {
          margin: 2px 0 0 0;
        }
      }

      .trace-hash {
        font-family: $font-family-mono;
        font-size: 0.85rem;
        background: $color-background-alt;
        border: 1px solid $color-border;
        border-radius: 4px;
        padding: $spacing-xs $spacing-sm;
        word-break: break-all;
      }

      .output {
        font-size: 0.95rem;
        white-space: pre-wrap;
      }

      .failure-text {
        color: $color-error;
        font-size: 0.9rem;
        white-space: pre-wrap;
      }
    }
  }
</style>
