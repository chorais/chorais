<script lang="ts">
  // AD2-WP3 / D4 (ALPHA-DEMO:2) — the end-user persona delegation surface.
  //
  // One screen. One prompt. Governed persona materialisation. One or many
  // results, each with its explanation.
  //
  // Two modes:
  // - Personas: multi-select stdlib personas; each selection is one governed
  //   persona delegation, executed sequentially, shown per persona.
  // - Cluster: one declared multi-persona cluster manifest; the backend runs
  //   the certified provider-backed cluster route (fan-out, consensus) and
  //   the result carries consensus ranking + governance outcomes.
  //
  // AP-1: each answer block renders only on status === 'completed'; failures
  // are shown as failures, never as model output. Governance outcomes are
  // rendered only when the run actually carries them (the plain persona path
  // carries {} per the ratified delegation contract); the trace hash is the
  // always-present determinism evidence.
  import { onMount } from 'svelte';
  import {
    executeActor,
    listClusters,
    listPersonas,
    type ActorResult,
    type ClusterOption,
    type PersonaOption
  } from '$lib/api/personas';

  // AD2 rehearsal finding (2026-11-23): persona outputs may be JSON
  // containers (provider metadata container_type "json") carrying the
  // argument, a confidence value and a dissent list.
  //
  // ALPHA-DEMO:3 finding F-1 (ratified disposition: relabel, disclose,
  // preserve): these values are PIPELINE DEFAULTS written by the
  // orchestration layer — hardcoded at cognition/engine/orchestrator.py
  // `_execute_personas` (:500, confidence=0.5) and
  // `execute_personas_via_provider` (:623, confidence=0.5), and
  // cognition/engine/runtime.py `execute_persona_only` (:150,
  // confidence=1.0) — NOT persona self-reports and NOT model-calibrated
  // confidence. The labels and disclosure below present them as pipeline
  // defaults, never as live governance signals or live measurement.
  //
  // Presentation-only extraction — the displayed values are the real
  // output's own fields, never invented (AP-1); the raw container stays
  // visible under "Raw output". Data and behaviour unchanged; only the
  // presentation is relabelled.
  interface PersonaContainer {
    argument?: string;
    confidence?: number;
    dissent?: string[];
    [key: string]: unknown;
  }

  function parsePersonaContainer(output: string): PersonaContainer | null {
    if (!output || !output.trim().startsWith('{')) return null;
    try {
      const parsed = JSON.parse(output);
      if (parsed && typeof parsed === 'object' && typeof parsed.argument === 'string') {
        return parsed as PersonaContainer;
      }
    } catch {
      /* not a container — render raw */
    }
    return null;
  }

  // One delegation within a run: label for display plus the eventual result
  // or failure. AP-1: a failed run renders its error, never an answer.
  interface ActorRun {
    label: string;
    reference: string;
    actorType: 'persona' | 'cluster';
    result?: ActorResult;
    error?: string;
    state: 'pending' | 'running' | 'done';
  }

  type Mode = 'personas' | 'cluster';

  let mode: Mode = 'personas';
  let prompt = '';
  let asking = false;
  let elapsed = 0;
  let progressLabel = '';
  let runs: ActorRun[] = [];
  let errorMessage: string | null = null;
  let timer: number | null = null;

  let personas: PersonaOption[] = [];
  let clusters: ClusterOption[] = [];
  let catalogError: string | null = null;
  let selectedPersonas: string[] = [];
  let selectedCluster: string | null = null;

  onMount(async () => {
    try {
      const [personaList, clusterList] = await Promise.all([listPersonas(), listClusters()]);
      personas = personaList;
      clusters = clusterList;
      if (clusterList.length > 0) {
        selectedCluster = clusterList[0].reference;
      }
    } catch (err) {
      catalogError = err instanceof Error ? err.message : 'Failed to load actor catalog';
    }
  });

  $: personaGroups = groupByNamespace(personas);
  $: selectedCount = mode === 'personas' ? selectedPersonas.length : selectedCluster ? 1 : 0;

  function groupByNamespace(list: PersonaOption[]): Array<[string, PersonaOption[]]> {
    const groups = new Map<string, PersonaOption[]>();
    for (const persona of list) {
      const key = persona.namespace || 'core';
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key)!.push(persona);
    }
    return [...groups.entries()].sort(([a], [b]) => a.localeCompare(b));
  }

  function togglePersona(reference: string): void {
    selectedPersonas = selectedPersonas.includes(reference)
      ? selectedPersonas.filter((r) => r !== reference)
      : [...selectedPersonas, reference];
  }

  async function ask() {
    if (!prompt.trim() || asking || selectedCount === 0) return;
    asking = true;
    elapsed = 0;
    runs = [];
    errorMessage = null;
    progressLabel = '';
    timer = window.setInterval(() => (elapsed += 1), 1000);

    const query = prompt.trim();
    const delegations: Array<{ label: string; reference: string; actorType: 'persona' | 'cluster' }> =
      mode === 'personas'
        ? selectedPersonas.map((reference) => {
            const option = personas.find((p) => p.reference === reference);
            return {
              label: option?.name ?? reference,
              reference,
              actorType: 'persona' as const
            };
          })
        : clusters
            .filter((c) => c.reference === selectedCluster)
            .map((c) => ({
              label: c.name,
              reference: c.reference,
              actorType: 'cluster' as const
            }));

    try {
      for (let i = 0; i < delegations.length; i++) {
        const delegation = delegations[i];
        progressLabel =
          delegations.length > 1
            ? `executing ${delegation.label} (${i + 1} of ${delegations.length})`
            : `executing ${delegation.label}`;
        const run: ActorRun = {
          label: delegation.label,
          reference: delegation.reference,
          actorType: delegation.actorType,
          state: 'running'
        };
        runs = [...runs, run];
        try {
          const result = await executeActor({
            query,
            actor_reference: delegation.reference,
            actor_type: delegation.actorType,
            provider: 'ollama',
            model: 'gemma4:12b'
          });
          run.result = result;
          run.error = result.status === 'failed' ? result.error ?? 'Execution failed' : undefined;
        } catch (err) {
          run.error = err instanceof Error ? err.message : 'Execution failed';
        }
        run.state = 'done';
        runs = runs;
      }
    } finally {
      if (timer !== null) clearInterval(timer);
      timer = null;
      progressLabel = '';
      asking = false;
    }
  }

  function switchMode(next: Mode): void {
    if (asking || mode === next) return;
    mode = next;
  }
</script>

<div class="personas-page">
  <div class="page-header">
    <h1>Ask the Personas</h1>
    <p class="tagline">
      Your question is executed by governed Chorais personas — every answer
      carries its trace hash; governance evidence is shown when the run
      carries it.
    </p>
  </div>

  <div class="mode-toggle" role="tablist" aria-label="Execution mode">
    <button
      class="mode-option"
      class:active={mode === 'personas'}
      role="tab"
      aria-selected={mode === 'personas'}
      on:click={() => switchMode('personas')}
      disabled={asking}
    >
      Personas
      <span class="mode-hint">Run selected personas individually</span>
    </button>
    <button
      class="mode-option"
      class:active={mode === 'cluster'}
      role="tab"
      aria-selected={mode === 'cluster'}
      on:click={() => switchMode('cluster')}
      disabled={asking}
    >
      Cluster
      <span class="mode-hint">Full multi-persona cluster with consensus</span>
    </button>
  </div>

  <div class="prompt-panel">
    {#if catalogError}
      <div class="catalog-error">{catalogError}</div>
    {:else}
      {#if mode === 'personas'}
        <div class="actor-picker" role="group" aria-label="Select personas">
          {#each personaGroups as [namespace, group] (namespace)}
            <div class="actor-group">
              <h3>{namespace}</h3>
              {#each group as persona (persona.reference)}
                <label class="actor-option">
                  <input
                    type="checkbox"
                    checked={selectedPersonas.includes(persona.reference)}
                    on:change={() => togglePersona(persona.reference)}
                    disabled={asking}
                  />
                  <span class="actor-name">{persona.name}</span>
                  <span class="actor-ref">{persona.reference}</span>
                </label>
              {/each}
            </div>
          {/each}
        </div>
      {:else}
        <div class="actor-picker" role="group" aria-label="Select cluster">
          {#if clusters.length === 0}
            <div class="catalog-empty">
              No declared cluster manifests found. Place a manifest declaring
              <code>persona_ids</code> in <code>clusters/*.json</code>.
            </div>
          {:else}
            {#each clusters as cluster (cluster.reference)}
              <label class="actor-option">
                <input
                  type="radio"
                  name="cluster"
                  value={cluster.reference}
                  checked={selectedCluster === cluster.reference}
                  on:change={() => (selectedCluster = cluster.reference)}
                  disabled={asking}
                />
                <span class="actor-name">{cluster.name}</span>
                <span class="actor-ref">v{cluster.version} — {cluster.members.join(', ')}</span>
              </label>
            {/each}
          {/if}
        </div>
      {/if}
    {/if}

    <textarea
      bind:value={prompt}
      placeholder="Ask a question…"
      rows={3}
      disabled={asking}
      onkeydown={(e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
          e.preventDefault();
          ask();
        }
      }}
    ></textarea>
    <div class="prompt-actions">
      <button
        class="ask-button"
        on:click={ask}
        disabled={asking || !prompt.trim() || selectedCount === 0}
      >
        {#if asking}Executing…{:else}Ask{/if}
      </button>
      {#if asking}
        <span class="elapsed">{elapsed}s — governed {mode === 'cluster' ? 'cluster' : 'persona'} executing{progressLabel ? `: ${progressLabel}` : ''}</span>
      {/if}
      {#if !asking}
        <span class="selection-hint">
          {mode === 'personas'
            ? `${selectedCount} persona${selectedCount === 1 ? '' : 's'} selected`
            : selectedCluster ? 'cluster selected' : 'no cluster selected'}
        </span>
      {/if}
    </div>
  </div>

  {#if errorMessage}
    <div class="failure-panel">
      <strong>Execution failed.</strong>
      <span>{errorMessage}</span>
    </div>
  {/if}

  {#each runs as run (run.reference + run.label)}
    <div class="run-panel">
      <h2 class="run-title">{run.label}</h2>
      {#if run.state === 'running'}
        <div class="run-pending">Executing…</div>
      {:else if run.error || run.result?.status === 'failed'}
        <div class="failure-panel run-failure">
          <strong>Execution failed.</strong>
          <span>{run.error ?? run.result?.error}</span>
        </div>
      {:else if run.result}
        <div class="result-panel">
          <div class="answer">
            <h2>Answer</h2>
            <p class="answer-text">
              {parsePersonaContainer(run.result.output ?? '')?.argument ?? run.result.output}
            </p>
          </div>

          <div class="explanation">
            <h2>Why you can trust this answer</h2>
            {#if parsePersonaContainer(run.result.output ?? '')?.confidence !== undefined || parsePersonaContainer(run.result.output ?? '')?.dissent?.length}
              <p class="pipeline-disclosure">
                Confidence and dissent shown are pipeline defaults — not live
                governance signals or persona self-reports.
              </p>
            {/if}
            <dl>
              <dt>Executed by</dt>
              <dd>
                {run.result.selected_persona_id ?? run.result.actor_reference}
                {#if run.result.provider}
                  <span class="muted">
                    via {run.result.provider.provider} ({run.result.provider.model})
                  </span>
                {/if}
              </dd>

              {#if run.result.consensus_ranking && run.result.consensus_ranking.length}
                <dt>Consensus ranking</dt>
                <dd>
                  <ol class="ranking">
                    {#each run.result.consensus_ranking as persona}
                      <li>{persona}</li>
                    {/each}
                  </ol>
                </dd>
              {/if}

              {#if run.result.governance_outcomes && Object.keys(run.result.governance_outcomes).length}
                <dt>Governance outcomes</dt>
                <dd>
                  {#if run.result.governance_outcomes.evaluated && run.result.governance_outcomes.evaluated.length}
                    <ul class="governance">
                      {#each run.result.governance_outcomes.evaluated as entry}
                        <li><code>{JSON.stringify(entry)}</code></li>
                      {/each}
                    </ul>
                  {:else}
                    <span class="muted">{JSON.stringify(run.result.governance_outcomes)}</span>
                  {/if}
                </dd>
              {/if}

              {#if parsePersonaContainer(run.result.output ?? '')?.confidence !== undefined}
                <dt>Confidence (pipeline default)</dt>
                <dd>{parsePersonaContainer(run.result.output ?? '')?.confidence}</dd>
              {/if}

              {#if parsePersonaContainer(run.result.output ?? '')?.dissent?.length}
                <dt>Dissent (pipeline default)</dt>
                <dd>
                  <ul class="dissent">
                    {#each parsePersonaContainer(run.result.output ?? '')?.dissent ?? [] as entry}
                      <li>{entry}</li>
                    {/each}
                  </ul>
                </dd>
              {/if}

              {#if run.result.trace_hash}
                <dt>Trace hash</dt>
                <dd><code class="trace-hash">{run.result.trace_hash}</code></dd>
              {/if}

              <dt>Execution identity</dt>
              <dd>
                <span class="muted">
                  {run.result.exec_id} on {run.result.node_id}
                </span>
              </dd>
            </dl>

            {#if parsePersonaContainer(run.result.output ?? '')}
              <details class="raw-output">
                <summary>Raw output</summary>
                <pre>{run.result.output}</pre>
              </details>
            {/if}
          </div>
        </div>
      {/if}
    </div>
  {/each}
</div>

<style lang="scss">
  .personas-page {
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

    .mode-toggle {
      display: flex;
      gap: $spacing-sm;
      margin-bottom: $spacing-md;

      .mode-option {
        flex: 1;
        display: flex;
        flex-direction: column;
        gap: $spacing-xs;
        padding: $spacing-sm $spacing-md;
        background: rgba($color-background, 0.6);
        border: 1px solid $color-border;
        border-radius: $radius-md;
        color: $color-text;
        font: inherit;
        cursor: pointer;
        transition: $transition-base;

        .mode-hint {
          font-size: 0.75rem;
          color: $color-text-muted;
        }

        &.active {
          border-color: $color-interactive;
          box-shadow: $glow-cyan;
        }

        &:focus-visible {
          outline: 2px solid $color-primary;
          outline-offset: 1px;
        }

        &:disabled {
          opacity: 0.5;
          cursor: not-allowed;
        }
      }
    }

    .prompt-panel {
      background: $color-surface;
      backdrop-filter: blur(20px);
      border: 1px solid $color-border;
      border-radius: $radius-xl;
      padding: $spacing-md;

      .catalog-error {
        padding: $spacing-sm $spacing-md;
        margin-bottom: $spacing-sm;
        border: 1px solid rgba($color-danger, 0.4);
        background: rgba($color-danger, 0.06);
        border-radius: $radius-md;
        color: $color-danger;
        font-size: 0.875rem;
      }

      .actor-picker {
        max-height: 260px;
        overflow-y: auto;
        margin-bottom: $spacing-md;
        padding: $spacing-sm;
        border: 1px solid $color-border;
        border-radius: $radius-md;
        background: rgba($color-background, 0.5);

        .actor-group {
          h3 {
            margin: $spacing-sm 0 $spacing-xs 0;
            font-family: $font-family-mono;
            font-size: 0.6875rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: $color-text-muted;
          }
        }

        .actor-option {
          display: flex;
          align-items: center;
          gap: $spacing-sm;
          padding: $spacing-xs $spacing-sm;
          border-radius: $radius-sm;
          cursor: pointer;
          transition: $transition-base;

          &:hover {
            background: rgba($color-interactive, 0.06);
          }

          input {
            accent-color: $color-interactive;
          }

          .actor-name {
            font-size: 0.875rem;
            font-weight: 500;
          }

          .actor-ref {
            font-family: $font-family-mono;
            font-size: 0.6875rem;
            color: $color-text-muted;
          }
        }

        .catalog-empty {
          padding: $spacing-sm;
          color: $color-text-muted;
          font-size: 0.875rem;

          code {
            font-family: $font-family-mono;
          }
        }
      }

      textarea {
        width: 100%;
        box-sizing: border-box;
        border: 1px solid $color-border;
        border-radius: 6px;
        padding: $spacing-sm $spacing-md;
        font: inherit;
        resize: vertical;
        background: rgba($color-background, 0.6);
        color: $color-text;

        &:focus {
          outline: 2px solid $color-info;
          outline-offset: -1px;
        }
      }

      .prompt-actions {
        display: flex;
        align-items: center;
        gap: $spacing-md;
        margin-top: $spacing-sm;

        .ask-button {
          background: var(--lattice-blue);
          color: var(--lattice-silver);
          border: none;
          border-radius: 6px;
          padding: $spacing-sm $spacing-xl;
          font-weight: 500;
          cursor: pointer;

          &:disabled {
            opacity: 0.5;
            cursor: not-allowed;
          }
        }

        .elapsed,
        .selection-hint {
          color: $color-text-muted;
          font-size: 0.9rem;
        }
      }
    }

    .run-panel {
      margin-top: $spacing-lg;

      .run-title {
        margin: 0 0 $spacing-sm 0;
        font-family: $font-family-mono;
        font-size: 0.875rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: $color-text-muted;
      }

      .run-pending {
        padding: $spacing-md;
        color: $color-text-muted;
        border: 1px solid $color-border;
        border-radius: $radius-md;
      }

      .run-failure {
        margin-top: 0;
      }
    }

    .failure-panel {
      margin-top: $spacing-lg;
      border: 1px solid $color-error;
      background: rgba($color-error, 0.06);
      border-radius: 8px;
      padding: $spacing-md;
      color: $color-error;

      strong {
        display: block;
        margin-bottom: $spacing-xs;
      }
    }

    .result-panel {
      margin-top: $spacing-lg;
      display: grid;
      gap: $spacing-lg;

      .answer,
      .explanation {
        background: $color-surface;
        backdrop-filter: blur(20px);
        border: 1px solid $color-border;
        border-radius: $radius-xl;
        padding: $spacing-lg;

        h2 {
          margin: 0 0 $spacing-md 0;
          font-size: 1rem;
          text-transform: uppercase;
          letter-spacing: 0.05em;
          color: $color-text-muted;
        }
      }

      .answer-text {
        margin: 0;
        font-size: 1.05rem;
        line-height: 1.6;
        white-space: pre-wrap;
      }

      dl {
        margin: 0;

        dt {
          font-size: 0.8rem;
          text-transform: uppercase;
          letter-spacing: 0.05em;
          color: $color-text-muted;
          margin-top: $spacing-md;

          &:first-child {
            margin-top: 0;
          }
        }

        dd {
          margin: $spacing-xs 0 0 0;
        }
      }

      .ranking {
        margin: 0;
        padding-left: $spacing-lg;
      }

      .governance {
        margin: 0;
        padding-left: $spacing-lg;

        code {
          font-family: $font-family-mono;
          font-size: 0.8rem;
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

      .dissent {
        margin: 0;
        padding-left: $spacing-lg;
      }

      .raw-output {
        margin-top: $spacing-lg;

        summary {
          cursor: pointer;
          color: $color-text-muted;
          font-size: 0.85rem;
        }

        pre {
          font-family: $font-family-mono;
          font-size: 0.8rem;
          background: $color-background-alt;
          border: 1px solid $color-border;
          border-radius: 6px;
          padding: $spacing-md;
          white-space: pre-wrap;
          word-break: break-word;
        }
      }

      .muted {
        color: $color-text-muted;
        font-size: 0.9rem;
      }

      .pipeline-disclosure {
        margin: 0 0 $spacing-md 0;
        padding: $spacing-xs $spacing-sm;
        font-size: 0.8rem;
        line-height: 1.4;
        color: $color-text-muted;
        background: $color-background-alt;
        border: 1px solid $color-border;
        border-radius: 4px;
      }
    }
  }
</style>
