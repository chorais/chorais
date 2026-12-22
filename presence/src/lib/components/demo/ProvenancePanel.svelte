<script lang="ts">
  // WS-9 AC-WS9-5: execution identity and provenance presented truthfully.
  // Values shown are exactly those returned by the real execution result;
  // the evidence link targets the existing DPI provenance trace endpoint.
  // Nothing is fabricated when a value is absent (AP-1).
  import type { ChordExecutionResult } from '$lib/api/demo';

  export let result: ChordExecutionResult;

  function traceId(artefact: string): string | null {
    const name = artefact.split('/').pop() ?? '';
    return name.endsWith('.json') ? name.slice(0, -5) : name || null;
  }

  $: evidenceHref =
    result.trace_artefact ? `/api/provenance/traces/${traceId(result.trace_artefact)}` : null;
</script>

<div class="panel" data-testid="provenance-panel">
  <div class="panel-header">
    <h3>Provenance</h3>
  </div>
  <div class="panel-body">
    <dl class="provenance-facts">
      <div>
        <dt>Execution identity</dt>
        <dd data-testid="provenance-exec-id">{result.exec_id}</dd>
      </div>
      <div>
        <dt>Node</dt>
        <dd data-testid="provenance-node">{result.node_id}</dd>
      </div>
      {#if result.query}
        <div>
          <dt>Query</dt>
          <dd data-testid="provenance-query">{result.query}</dd>
        </div>
      {/if}
      {#if result.trace_artefact}
        <div>
          <dt>Trace artefact</dt>
          <dd>
            <code data-testid="provenance-artefact">{result.trace_artefact}</code>
            {#if evidenceHref}
              <a href={evidenceHref} target="_blank" rel="noopener" data-testid="provenance-link">
                recorded evidence
              </a>
            {/if}
          </dd>
        </div>
      {:else}
        <div>
          <dt>Trace artefact</dt>
          <dd data-testid="provenance-artefact-absent">not persisted for this execution</dd>
        </div>
      {/if}
    </dl>
  </div>
</div>

<style>
  .provenance-facts {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 1rem;
    margin: 0;
  }

  .provenance-facts dt {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--chorais-muted, #8fa7c4);
  }

  .provenance-facts dd {
    margin: 0.25rem 0 0;
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.85rem;
    word-break: break-all;
  }

  .provenance-facts dd a {
    margin-left: 0.5rem;
  }

  code {
    font-family: 'JetBrains Mono Variable', monospace;
  }
</style>
