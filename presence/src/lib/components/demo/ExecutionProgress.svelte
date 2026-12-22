<script lang="ts">
  // WS-9 AC-WS9-4: execution-level live progress over the EXISTING
  // 'executions' live channel (existing transport — no new event
  // mechanisms, P01/P03/P04). Events are the real ExecutionEvent
  // publication of the serving runtime; nothing is synthesised here.
  //
  // The exec_id becomes known only when the HTTP response arrives, so
  // while a run is in flight and the identity is still unknown, real
  // live events for the in-flight run are consumed unfiltered; once the
  // identity is known, only the matching execution's events apply. The
  // final state is pinned by the REAL execution result, never by event
  // absence.
  import { onMount } from 'svelte';
  import { getLiveClient, type LiveEvent } from '$lib/api/live';

  export let running = false;
  export let execId: string | null = null;
  export let finalStatus: 'completed' | 'failed' | null = null;

  type Phase = 'idle' | 'submitted' | 'started' | 'completed' | 'failed';

  let phase: Phase = 'idle';
  let elapsed = 0;
  let timer: ReturnType<typeof setInterval> | null = null;
  let liveEventDetail: string | null = null;

  $: if (finalStatus) {
    phase = finalStatus === 'completed' ? 'completed' : 'failed';
    stopTimer();
  } else if (running) {
    if (phase === 'idle') phase = 'submitted';
    startTimer();
  } else {
    phase = 'idle';
    liveEventDetail = null;
    stopTimer();
  }

  function handleLiveUpdate(event: LiveEvent): void {
    if (event.type !== 'executions' || !running) return;
    if (execId && event.data?.exec_id !== execId) return;
    const incoming = event.data?.phase;
    if (incoming === 'started' && phase === 'submitted') {
      phase = 'started';
    } else if (incoming === 'failed') {
      liveEventDetail = event.data?.error ?? null;
    }
  }

  function startTimer(): void {
    if (timer !== null) return;
    elapsed = 0;
    timer = setInterval(() => (elapsed += 1), 1000);
  }

  function stopTimer(): void {
    if (timer !== null) clearInterval(timer);
    timer = null;
  }

  onMount(() => {
    const client = getLiveClient();
    client.subscribe('executions', handleLiveUpdate);
    return () => {
      client.unsubscribe('executions', handleLiveUpdate);
      stopTimer();
    };
  });
</script>

<div class="execution-progress" data-testid="execution-progress" data-phase={phase}>
  <div class="progress-track">
    <span
      class="phase-dot"
      class:active={phase === 'submitted' || phase === 'started'}
      class:done={phase === 'completed'}
      class:failed={phase === 'failed'}
      data-testid="progress-phase"
    ></span>
    <span class="phase-label">
      {#if phase === 'idle'}
        idle
      {:else if phase === 'submitted'}
        execution submitted{execId ? ` (exec ${execId})` : '…'}
      {:else if phase === 'started'}
        execution running{execId ? ` (exec ${execId})` : ''}
      {:else if phase === 'completed'}
        execution completed{execId ? ` (exec ${execId})` : ''}
      {:else}
        execution failed{execId ? ` (exec ${execId})` : ''}
      {/if}
    </span>
    {#if phase === 'submitted' || phase === 'started'}
      <span class="elapsed" data-testid="progress-elapsed">{elapsed}s</span>
    {/if}
  </div>
  {#if liveEventDetail}
    <p class="event-detail" data-testid="progress-event-detail">{liveEventDetail}</p>
  {/if}
</div>

<style>
  .execution-progress {
    margin: 0.75rem 0;
  }

  .progress-track {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    font-size: 0.9rem;
  }

  .phase-dot {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: rgba(143, 167, 196, 0.4);
    flex-shrink: 0;
    transition: background 0.2s ease;
  }

  .phase-dot.active {
    background: var(--chorais-cyan, #55d8ff);
    box-shadow: 0 0 8px rgba(85, 216, 255, 0.7);
  }

  .phase-dot.done {
    background: var(--success, #4ade80);
  }

  .phase-dot.failed {
    background: var(--danger, #ff5b6e);
  }

  .elapsed {
    margin-left: auto;
    font-variant-numeric: tabular-nums;
    color: var(--chorais-muted, #8fa7c4);
  }

  .event-detail {
    margin: 0.5rem 0 0;
    font-size: 0.85rem;
    color: var(--danger, #ff5b6e);
    word-break: break-word;
  }
</style>
