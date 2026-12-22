<script lang="ts">
  // WS-9 AC-WS9-1/3: truthful presentation of the real chord execution
  // outcome. AP-1: accepted output renders only when
  // `result.status === 'completed'`; failures render the existing error
  // string plus the additive A-2 canonical_error projection. The
  // post-hoc stage timeline derives exclusively from the real
  // RuntimeResult trace (BT-06).
  import type { ChordExecutionResult } from '$lib/api/demo';
  import { buildStageTimeline, looksLikeGovernanceRefusal } from '$lib/api/demo';

  export let result: ChordExecutionResult;

  $: output = result.status === 'completed' ? result.output ?? null : null;
  $: canonical = result.status === 'failed' ? result.canonical_error ?? null : null;
  $: refusalLike = canonical ? looksLikeGovernanceRefusal(canonical) : false;
  $: timeline = output ? buildStageTimeline(output.trace ?? []) : [];

  function formatOutputs(outputs: Record<string, unknown>): string[] {
    return Object.entries(outputs).map(([key, value]) => {
      const rendered =
        typeof value === 'string' ? value : JSON.stringify(value, null, 2);
      return `${key}: ${rendered}`;
    });
  }
</script>

<div class="chord-result">
  {#if result.status === 'completed' && output}
    <div class="panel outcome-panel" data-testid="chord-result-success">
      <div class="panel-header">
        <h3>Execution result</h3>
        <span class="badge ok" data-testid="result-status">{output.status}</span>
      </div>
      <div class="panel-body">
        <dl class="facts">
          <div>
            <dt>Final stage</dt>
            <dd data-testid="result-final-stage">{output.final_stage_id ?? '—'}</dd>
          </div>
          <div>
            <dt>Termination</dt>
            <dd data-testid="result-termination">{output.termination_reason ?? '—'}</dd>
          </div>
        </dl>

        {#if Object.keys(output.accumulated_outputs ?? {}).length > 0}
          <h4>Accepted output</h4>
          <ul class="outputs" data-testid="result-outputs">
            {#each formatOutputs(output.accumulated_outputs) as line}
              <li>{line}</li>
            {/each}
          </ul>
        {:else}
          <p class="muted" data-testid="result-no-outputs">
            The execution terminated without accumulated outputs.
          </p>
        {/if}
      </div>
    </div>

    <div class="panel" data-testid="stage-timeline-panel">
      <div class="panel-header">
        <h3>Post-hoc stage timeline</h3>
        <span class="badge" data-testid="timeline-event-count">
          {output.trace?.length ?? 0} trace events
        </span>
      </div>
      <div class="panel-body">
        {#if timeline.length === 0}
          <p class="muted">The real trace carries no stage-scoped events.</p>
        {:else}
          <ol class="timeline" data-testid="stage-timeline">
            {#each timeline as stage}
              <li>
                <span class="stage-id" data-testid="timeline-stage">{stage.stageId}</span>
                <ul class="stage-events">
                  {#each stage.events as event}
                    <li>
                      <code>{event.event_kind}</code>
                      <span class="muted">t{event.logical_time} · {event.source}</span>
                    </li>
                  {/each}
                </ul>
              </li>
            {/each}
          </ol>
        {/if}
      </div>
    </div>
  {:else if result.status === 'failed'}
    <div
      class="panel outcome-panel failure"
      data-testid="chord-result-failure"
      data-refusal={refusalLike}
    >
      <div class="panel-header">
        <h3>Execution failed</h3>
        {#if refusalLike}
          <span class="badge refusal" data-testid="refusal-badge">fail-closed refusal</span>
        {/if}
      </div>
      <div class="panel-body">
        <p class="error-string" data-testid="failure-error">{result.error}</p>
        {#if canonical}
          <dl class="canonical" data-testid="canonical-error">
            {#if canonical.error_code}
              <div>
                <dt>Canonical code</dt>
                <dd data-testid="canonical-error-code">{canonical.error_code}</dd>
              </div>
            {/if}
            {#if canonical.error_type}
              <div>
                <dt>Canonical type</dt>
                <dd data-testid="canonical-error-type">{canonical.error_type}</dd>
              </div>
            {/if}
            {#if canonical.message}
              <div>
                <dt>Canonical message</dt>
                <dd data-testid="canonical-error-message">{canonical.message}</dd>
              </div>
            {/if}
            {#if canonical.filename}
              <div>
                <dt>Source</dt>
                <dd data-testid="canonical-error-filename">{canonical.filename}</dd>
              </div>
            {/if}
          </dl>
        {/if}
      </div>
    </div>
  {/if}
</div>

<style>
  .facts {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 1rem;
    margin: 0 0 1rem;
  }

  .facts dt {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--chorais-muted, #8fa7c4);
  }

  .facts dd {
    margin: 0.25rem 0 0;
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.9rem;
  }

  .badge {
    border: 1px solid rgba(85, 216, 255, 0.3);
    border-radius: 999px;
    font-size: 0.75rem;
    padding: 0.15rem 0.6rem;
  }

  .badge.ok {
    color: var(--success, #4ade80);
    border-color: rgba(74, 222, 128, 0.4);
  }

  .badge.refusal {
    color: var(--danger, #ff5b6e);
    border-color: rgba(255, 91, 110, 0.5);
  }

  .outputs {
    margin: 0;
    padding-left: 1.2rem;
  }

  .outputs li {
    margin-bottom: 0.4rem;
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.85rem;
    white-space: pre-wrap;
    word-break: break-word;
  }

  .muted {
    color: var(--chorais-muted, #8fa7c4);
    font-size: 0.85rem;
  }

  .outcome-panel.failure {
    border-color: rgba(255, 91, 110, 0.45);
  }

  .error-string {
    color: var(--danger, #ff5b6e);
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.9rem;
    word-break: break-word;
  }

  .canonical {
    margin: 1rem 0 0;
    display: grid;
    gap: 0.5rem;
  }

  .canonical dt {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--chorais-muted, #8fa7c4);
  }

  .canonical dd {
    margin: 0.15rem 0 0;
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.85rem;
    word-break: break-word;
  }

  .timeline {
    margin: 0;
    padding-left: 1.2rem;
  }

  .timeline > li {
    margin-bottom: 0.75rem;
  }

  .stage-id {
    font-family: 'JetBrains Mono Variable', monospace;
    color: var(--chorais-cyan, #55d8ff);
  }

  .stage-events {
    list-style: none;
    margin: 0.35rem 0 0;
    padding: 0;
    font-size: 0.8rem;
  }

  .stage-events li {
    display: flex;
    gap: 0.6rem;
    align-items: baseline;
  }

  .stage-events code {
    font-family: 'JetBrains Mono Variable', monospace;
  }
</style>
