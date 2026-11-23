<script lang="ts">
  // AD2-WP3 / D4 (ALPHA-DEMO:2) — the minimum end-user demonstration surface.
  //
  // One screen. One prompt. One congregation. One result. One explanation.
  //
  // AP-1: the answer block renders only on status === 'completed'; failures
  // are shown as failures, never as model output. Governance outcomes are
  // rendered only when the run actually carries them (the plain provider path
  // carries {} per the ratified delegation contract); the trace hash is the
  // always-present determinism evidence.
  import { executeCongregation, type CongregationResult } from '$lib/api/congregation';

  // AD2 rehearsal finding (2026-11-23): the analyst persona returns a JSON
  // container (provider metadata container_type "json") carrying the argument,
  // a persona-reported confidence and recorded dissent. Presentation-only
  // extraction — the displayed values are the real output's own fields, never
  // invented (AP-1); the raw container stays visible under "Raw output".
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

  let prompt = '';
  let asking = false;
  let elapsed = 0;
  let result: CongregationResult | null = null;
  let errorMessage: string | null = null;
  let timer: number | null = null;

  $: container = result?.output ? parsePersonaContainer(result.output) : null;
  $: answerText = container?.argument ?? result?.output ?? '';

  async function ask() {
    if (!prompt.trim() || asking) return;
    asking = true;
    elapsed = 0;
    result = null;
    errorMessage = null;
    timer = window.setInterval(() => (elapsed += 1), 1000);
    try {
      result = await executeCongregation({
        query: prompt.trim(),
        actor_reference: 'analyst@1.0.0',
        actor_type: 'persona',
        provider: 'ollama',
        model: 'gemma4:12b'
      });
    } catch (err) {
      errorMessage = err instanceof Error ? err.message : 'Execution failed';
    } finally {
      if (timer !== null) clearInterval(timer);
      timer = null;
      asking = false;
    }
  }
</script>

<div class="congregation-page">
  <div class="page-header">
    <h1>Ask the Congregation</h1>
    <p class="tagline">
      Your question is executed by a governed Chorais congregation — every
      answer carries its governance evidence and trace hash.
    </p>
  </div>

  <div class="prompt-panel">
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
      <button class="ask-button" on:click={ask} disabled={asking || !prompt.trim()}>
        {#if asking}Executing…{:else}Ask{/if}
      </button>
      {#if asking}
        <span class="elapsed">{elapsed}s — governed congregation executing</span>
      {/if}
    </div>
  </div>

  {#if errorMessage}
    <div class="failure-panel">
      <strong>Execution failed.</strong>
      <span>{errorMessage}</span>
    </div>
  {/if}

  {#if result && result.status === 'completed'}
    <div class="result-panel">
      <div class="answer">
        <h2>Answer</h2>
        <p class="answer-text">{answerText}</p>
      </div>

      <div class="explanation">
        <h2>Why you can trust this answer</h2>
        <dl>
          <dt>Executed by</dt>
          <dd>
            {result.selected_persona_id ?? result.actor_reference}
            {#if result.provider}
              <span class="muted">
                via {result.provider.provider} ({result.provider.model})
              </span>
            {/if}
          </dd>

          {#if result.consensus_ranking && result.consensus_ranking.length}
            <dt>Consensus ranking</dt>
            <dd>
              <ol class="ranking">
                {#each result.consensus_ranking as persona}
                  <li>{persona}</li>
                {/each}
              </ol>
            </dd>
          {/if}

          {#if result.governance_outcomes && Object.keys(result.governance_outcomes).length}
            <dt>Governance outcomes</dt>
            <dd>
              {#if result.governance_outcomes.evaluated && result.governance_outcomes.evaluated.length}
                <ul class="governance">
                  {#each result.governance_outcomes.evaluated as entry}
                    <li><code>{JSON.stringify(entry)}</code></li>
                  {/each}
                </ul>
              {:else}
                <span class="muted">{JSON.stringify(result.governance_outcomes)}</span>
              {/if}
            </dd>
          {/if}

          {#if container?.confidence !== undefined}
            <dt>Persona-reported confidence</dt>
            <dd>{container.confidence}</dd>
          {/if}

          {#if container?.dissent && container.dissent.length}
            <dt>Recorded dissent</dt>
            <dd>
              <ul class="dissent">
                {#each container.dissent as entry}
                  <li>{entry}</li>
                {/each}
              </ul>
            </dd>
          {/if}

          {#if result.trace_hash}
            <dt>Trace hash</dt>
            <dd><code class="trace-hash">{result.trace_hash}</code></dd>
          {/if}

          <dt>Execution identity</dt>
          <dd>
            <span class="muted">
              {result.exec_id} on {result.node_id}
            </span>
          </dd>
        </dl>

        {#if container}
          <details class="raw-output">
            <summary>Raw output</summary>
            <pre>{result.output}</pre>
          </details>
        {/if}
      </div>
    </div>
  {/if}
</div>

<style lang="scss">
  .congregation-page {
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

    .prompt-panel {
      background: $color-white;
      border: 1px solid $color-border;
      border-radius: 8px;
      padding: $spacing-md;

      textarea {
        width: 100%;
        box-sizing: border-box;
        border: 1px solid $color-border;
        border-radius: 6px;
        padding: $spacing-sm $spacing-md;
        font: inherit;
        resize: vertical;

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
          background: $color-info;
          color: $color-white;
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

        .elapsed {
          color: $color-text-muted;
          font-size: 0.9rem;
        }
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
        background: $color-white;
        border: 1px solid $color-border;
        border-radius: 8px;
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
    }
  }
</style>
