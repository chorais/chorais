<script lang="ts">
  // WS-9 Presence visual polish cycle (work-area ledger
  // .fugue/work/WS9-PRESENCE-VISUAL-POLISH-CYCLE-01/CYCLE-LEDGER.md):
  // the execution result is presented as three tabs derived exclusively
  // from the real RuntimeResult payload —
  //   Tab 1 "Trace map": mermaid diagram of the plan stages, real routing
  //     transitions, the persona-call member nodes and the adjudicator
  //     node per cluster stage (buildTraceMap), with the raw mermaid
  //     definition shown on render failure (truthful fallback).
  //   Tab 2 "Persona answers": per-persona answers with only the
  //     answer-reporting metadata the payload actually carries
  //     (extractPersonaAnswers) — confidence is shown only when the
  //     persona's own answer reports it.
  //   Tab 3 "Decision": decider / arbitration / selection reasoning
  //     (extractDecision) with the payload locations it was derived from.
  // The raw accepted output stays available in a collapsed details block —
  // the tabs never substitute the accepted result.
  import type { ChordRuntimeOutput } from '$lib/api/demo';
  import {
    buildMermaidDefinition,
    buildTraceMap,
    extractDecision,
    extractPersonaAnswers,
    type CollectiveOutcomeReport,
    type DecisionReport,
    type EvaluationReport,
    type PersonaAnswer
  } from '$lib/api/demo-analysis';

  export let output: ChordRuntimeOutput;

  type Tab = 'map' | 'answers' | 'decision';

  let activeTab: Tab = 'map';
  let mermaidSvg: string | null = null;
  let mermaidError: string | null = null;
  let rendering = false;

  $: traceMap = buildTraceMap(output);
  $: mermaidDef = buildMermaidDefinition(traceMap);
  $: personas = extractPersonaAnswers(output);
  $: decision = extractDecision(output);
  $: rawJson = JSON.stringify(output.accumulated_outputs ?? {}, null, 2);
  // Render the diagram whenever the map tab is shown (the ensureMermaid
  // guard makes this idempotent).
  $: if (activeTab === 'map') void ensureMermaid();

  function evaluationSections(
    outcome: CollectiveOutcomeReport
  ): Array<{ name: string; evaluation: EvaluationReport }> {
    const sections: Array<{ name: string; evaluation: EvaluationReport }> = [];
    if (outcome.cce) sections.push({ name: 'CCE ranking', evaluation: outcome.cce });
    if (outcome.equalVoice) sections.push({ name: 'Equal-Voice', evaluation: outcome.equalVoice });
    return sections;
  }

  function selectTab(tab: Tab): void {
    activeTab = tab;
    if (tab === 'map') void ensureMermaid();
  }

  async function ensureMermaid(): Promise<void> {
    if (mermaidSvg || mermaidError || rendering) return;
    rendering = true;
    try {
      const mermaid = (await import('mermaid')).default;
      mermaid.initialize({
        startOnLoad: false,
        theme: 'dark',
        securityLevel: 'strict'
      });
      const { svg } = await mermaid.render(`trace-map-${Date.now()}`, mermaidDef);
      mermaidSvg = svg;
    } catch (err) {
      mermaidError =
        err instanceof Error ? err.message : 'The trace map could not be rendered';
    } finally {
      rendering = false;
    }
  }

  function metadataValue(record: Record<string, unknown>, key: string): string | null {
    const value = record[key];
    if (value === undefined || value === null || value === false) return null;
    if (typeof value === 'string') return value;
    if (typeof value === 'number') return String(value);
    if (typeof value === 'boolean') return String(value);
    return null;
  }

  const PROVIDER_FIELDS: Array<[string, string]> = [
    ['provider', 'provider'],
    ['model', 'model'],
    ['completion_tokens', 'completion tokens'],
    ['prompt_eval_count', 'prompt eval'],
    ['eval_count', 'eval'],
    ['completion_budget', 'budget'],
    ['done_reason', 'done reason'],
    ['truncated', 'truncated']
  ];

  function providerFacts(answer: PersonaAnswer): Array<[string, string]> {
    const facts: Array<[string, string]> = [];
    for (const [key, label] of PROVIDER_FIELDS) {
      const value = metadataValue(answer.provider, key);
      if (value !== null) facts.push([label, value]);
    }
    return facts;
  }

  function answerHasContent(answer: PersonaAnswer): boolean {
    return answer.outputText.trim().length > 0;
  }
</script>

<div class="result-tabs" data-testid="result-tabs">
  <div class="tab-bar" role="tablist" aria-label="Execution result views">
    <button
      role="tab"
      aria-selected={activeTab === 'map'}
      class:active={activeTab === 'map'}
      data-testid="result-tab-map"
      on:click={() => selectTab('map')}
    >
      Trace map
    </button>
    <button
      role="tab"
      aria-selected={activeTab === 'answers'}
      class:active={activeTab === 'answers'}
      data-testid="result-tab-answers"
      on:click={() => selectTab('answers')}
    >
      Persona answers{personas.length > 0 ? ` (${personas.length})` : ''}
    </button>
    <button
      role="tab"
      aria-selected={activeTab === 'decision'}
      class:active={activeTab === 'decision'}
      data-testid="result-tab-decision"
      on:click={() => selectTab('decision')}
    >
      Decision
    </button>
  </div>

  {#if activeTab === 'map'}
    <div class="tab-body" data-testid="tab-trace-map" role="tabpanel">
      {#if rendering || (!mermaidSvg && !mermaidError)}
        <div class="map-loading" role="status">
          <span class="spinner" aria-hidden="true"></span>
          <p class="muted">Generating the trace-map diagram…</p>
        </div>
      {:else if mermaidError}
        <p class="muted">
          The trace map could not be rendered ({mermaidError}). The generated
          mermaid definition is shown verbatim:
        </p>
        <pre class="mermaid-fallback">{mermaidDef}</pre>
      {:else if mermaidSvg}
        <div class="mermaid-host" data-testid="trace-map-host">{@html mermaidSvg}</div>
      {/if}
      <dl class="map-facts">
        <div>
          <dt>Entry stage</dt>
          <dd>{traceMap.entryStageId ?? '—'}</dd>
        </div>
        <div>
          <dt>Final stage</dt>
          <dd>{traceMap.finalStageId ?? '—'}</dd>
        </div>
        <div>
          <dt>Termination</dt>
          <dd>{traceMap.terminationReason ?? output.termination_reason ?? '—'}</dd>
        </div>
      </dl>
    </div>
  {:else if activeTab === 'answers'}
    <div class="tab-body" data-testid="tab-persona-answers" role="tabpanel">
      {#if personas.length === 0}
        <p class="muted" data-testid="answers-unavailable">
          This execution does not carry per-persona answer reporting.
        </p>
      {:else}
        {#each personas as answer (answer.name)}
          <article class="persona-card" data-testid="persona-answer">
            <header>
              <h4>
                {answer.name}
                {#if answer.version}<span class="muted">v{answer.version}</span>{/if}
              </h4>
              <div class="badges">
                {#if answer.status}
                  <span class="badge" class:ok={answer.status === 'succeeded'}>{answer.status}</span>
                {/if}
                <span class="badge" class:reported={answer.confidenceReported}>
                  confidence:
                  {answer.confidenceReported ? answer.confidence : 'not reported'}
                </span>
                {#if answer.attributionCodes.length > 0}
                  <span class="badge attribution">{answer.attributionCodes.join(', ')}</span>
                {/if}
              </div>
            </header>
            {#if answerHasContent(answer)}
              <pre class="answer-text" class:json={answer.outputIsJson}>{answer.outputText}</pre>
            {:else}
              <p class="muted">The persona produced no answer output.</p>
            {/if}
            {#if providerFacts(answer).length > 0}
              <dl class="provider-facts">
                {#each providerFacts(answer) as [label, value]}
                  <div>
                    <dt>{label}</dt>
                    <dd>{value}</dd>
                  </div>
                {/each}
                {#if answer.participantKey}
                  <div>
                    <dt>participant</dt>
                    <dd>{answer.participantKey}</dd>
                  </div>
                {/if}
              </dl>
            {/if}
          </article>
        {/each}
      {/if}
    </div>
  {:else}
    <div class="tab-body" data-testid="tab-decision" role="tabpanel">
      {#if !decision}
        <p class="muted" data-testid="decision-unavailable">
          This execution does not carry join/decision evidence.
        </p>
      {:else}
        <dl class="decision-facts">
          {#if decision.joinId}
            <div>
              <dt>Join</dt>
              <dd>{decision.joinId}</dd>
            </div>
          {/if}
          {#if decision.joinStrategy}
            <div>
              <dt>Join strategy</dt>
              <dd>{decision.joinStrategy}</dd>
            </div>
          {/if}
          {#if decision.decisionKind}
            <div>
              <dt>Decision</dt>
              <dd data-testid="decision-kind">
                {decision.decisionKind}
                {#if decision.decisionCause}
                  <span class="muted">— cause: {decision.decisionCause}</span>
                {/if}
              </dd>
            </div>
          {/if}
          {#if decision.winner}
            <div>
              <dt>Winner</dt>
              <dd>{decision.winner}</dd>
            </div>
          {/if}
        </dl>

        {#if decision.collectiveOutcome}
          <h4>Collective outcome (WS6-D)</h4>
          <dl class="decision-facts" data-testid="decision-collective-outcome">
            {#if decision.collectiveOutcome.decisionStatus}
              <div>
                <dt>Decision status</dt>
                <dd>{decision.collectiveOutcome.decisionStatus}</dd>
              </div>
            {/if}
            {#if decision.collectiveOutcome.decisionMode}
              <div>
                <dt>Decision mode</dt>
                <dd>{decision.collectiveOutcome.decisionMode}</dd>
              </div>
            {/if}
            {#if decision.collectiveOutcome.decisionReached !== undefined}
              <div>
                <dt>Decision reached</dt>
                <dd>{decision.collectiveOutcome.decisionReached ? 'yes' : 'no'}</dd>
              </div>
            {/if}
            {#if decision.collectiveOutcome.decisionValue}
              <div>
                <dt>Decision value</dt>
                <dd>{decision.collectiveOutcome.decisionValue}</dd>
              </div>
            {/if}
            {#if decision.collectiveOutcome.resolutionResult}
              <div>
                <dt>Resolution</dt>
                <dd>{decision.collectiveOutcome.resolutionResult}</dd>
              </div>
            {/if}
          </dl>
          {#each evaluationSections(decision.collectiveOutcome) as section}
            <h5>{section.name}</h5>
            <dl class="decision-facts">
              {#if section.evaluation.policyStatus}
                <div>
                  <dt>Policy status</dt>
                  <dd>{section.evaluation.policyStatus}</dd>
                </div>
              {/if}
              {#if section.evaluation.rankingPolicy}
                <div>
                  <dt>Ranking policy</dt>
                  <dd>{section.evaluation.rankingPolicy}</dd>
                </div>
              {/if}
              {#if section.evaluation.procedure}
                <div>
                  <dt>Procedure</dt>
                  <dd>{section.evaluation.procedure}</dd>
                </div>
              {/if}
              {#if section.evaluation.selectedCandidate}
                <div>
                  <dt>Selected candidate</dt>
                  <dd>{section.evaluation.selectedCandidate}</dd>
                </div>
              {/if}
              {#if section.evaluation.tieDetected !== undefined}
                <div>
                  <dt>Tie detected</dt>
                  <dd>{section.evaluation.tieDetected ? 'yes' : 'no'}</dd>
                </div>
              {/if}
              {#if section.evaluation.engineVetoTriggered !== undefined}
                <div>
                  <dt>Engine veto triggered</dt>
                  <dd>{section.evaluation.engineVetoTriggered ? 'yes' : 'no'}</dd>
                </div>
              {/if}
              {#if section.evaluation.engineDissentRatio !== undefined}
                <div>
                  <dt>Engine dissent ratio</dt>
                  <dd>{section.evaluation.engineDissentRatio}</dd>
                </div>
              {/if}
              {#if section.evaluation.rankedCandidates}
                <div>
                  <dt>Ranked candidates</dt>
                  <dd>
                    <ul class="ranked-candidates">
                      {#each section.evaluation.rankedCandidates as candidate}
                        <li>
                          {candidate.memberReference ?? candidate.participantKey ?? 'unknown'}
                          {#if candidate.scoreSource}
                            <span class="muted">— score source: {candidate.scoreSource}</span>
                          {/if}
                        </li>
                      {/each}
                    </ul>
                  </dd>
                </div>
              {/if}
            </dl>
          {/each}
        {/if}

        {#if decision.arbitration}
          <h4>Arbitration / selection policy</h4>
          <dl class="decision-facts">
            {#if decision.arbitration.classification}
              <div>
                <dt>Classification</dt>
                <dd>{decision.arbitration.classification}</dd>
              </div>
            {/if}
            {#if decision.arbitration.strategy}
              <div>
                <dt>Strategy</dt>
                <dd>{decision.arbitration.strategy}</dd>
              </div>
            {/if}
            {#if decision.arbitration.selectedOutputKey}
              <div>
                <dt>Selected output key</dt>
                <dd>{decision.arbitration.selectedOutputKey}</dd>
              </div>
            {/if}
            {#if decision.arbitration.selectedParticipant}
              <div>
                <dt>Selected participant</dt>
                <dd>{decision.arbitration.selectedParticipant}</dd>
              </div>
            {/if}
            {#if decision.arbitration.membersConsidered}
              <div>
                <dt>Members considered</dt>
                <dd>{decision.arbitration.membersConsidered.join(', ')}</dd>
              </div>
            {/if}
            {#if decision.arbitration.failedMembers && decision.arbitration.failedMembers.length > 0}
              <div>
                <dt>Failed members</dt>
                <dd>{decision.arbitration.failedMembers.join(', ')}</dd>
              </div>
            {/if}
            {#if decision.arbitration.refusedMembers && decision.arbitration.refusedMembers.length > 0}
              <div>
                <dt>Refused members</dt>
                <dd>{decision.arbitration.refusedMembers.join(', ')}</dd>
              </div>
            {/if}
          </dl>
        {/if}

        {#if decision.selectedOutput || decision.selectedPersona}
          <h4>Selected contribution</h4>
          <dl class="decision-facts">
            {#if decision.selectedOutput?.outputKey}
              <div>
                <dt>Output key</dt>
                <dd>{decision.selectedOutput.outputKey}</dd>
              </div>
            {/if}
            {#if decision.selectedOutput?.participantKey}
              <div>
                <dt>Participant</dt>
                <dd>{decision.selectedOutput.participantKey}</dd>
              </div>
            {/if}
            {#if decision.selectedPersona?.name}
              <div>
                <dt>Persona</dt>
                <dd>
                  {decision.selectedPersona.name}
                  {#if decision.selectedPersona.version}
                    <span class="muted">v{decision.selectedPersona.version}</span>
                  {/if}
                </dd>
              </div>
            {/if}
            {#if decision.selectedOutput?.nonSelected && decision.selectedOutput.nonSelected.length > 0}
              <div>
                <dt>Non-selected</dt>
                <dd>{decision.selectedOutput.nonSelected.join(', ')}</dd>
              </div>
            {/if}
          </dl>
        {/if}

        {#if decision.eligibleParticipants || decision.completionOrderObserved}
          <h4>Join evidence</h4>
          <dl class="decision-facts">
            {#if decision.eligibleParticipants}
              <div>
                <dt>Eligible participants</dt>
                <dd>{decision.eligibleParticipants.join(', ')}</dd>
              </div>
            {/if}
            {#if decision.completionOrderObserved}
              <div>
                <dt>Completion order</dt>
                <dd>{decision.completionOrderObserved.join(' → ')}</dd>
              </div>
            {/if}
            {#if decision.mergeOrder}
              <div>
                <dt>Merge order</dt>
                <dd>{decision.mergeOrder.join(' → ')}</dd>
              </div>
            {/if}
            {#if decision.timeoutMode}
              <div>
                <dt>Timeout mode</dt>
                <dd>{decision.timeoutMode}</dd>
              </div>
            {/if}
          </dl>
        {/if}

        {#if decision.dissent}
          <h4>Dissent</h4>
          <p class="muted">
            mechanism: {decision.dissent.mechanism ?? 'none'} ·
            evidence: {decision.dissent.evidenceCount ?? 0}
            {#if decision.dissent.note}
              — {decision.dissent.note}
            {/if}
          </p>
        {/if}

        {#if decision.multiplicityNote}
          <p class="muted">{decision.multiplicityNote}</p>
        {/if}

        <p class="sources muted" data-testid="decision-sources">
          Derived from: {decision.sources.join(', ')}
        </p>
      {/if}
    </div>
  {/if}

  <details class="raw-output">
    <summary>Raw accepted output</summary>
    <pre>{rawJson}</pre>
  </details>
</div>

<style>
  .tab-bar {
    display: flex;
    gap: 0.4rem;
    margin-bottom: 0.8rem;
    flex-wrap: wrap;
  }

  .tab-bar button {
    background: transparent;
    border: 1px solid rgba(85, 216, 255, 0.25);
    border-radius: 6px 6px 0 0;
    color: var(--chorais-muted, #8fa7c4);
    padding: 0.4rem 0.9rem;
    font: inherit;
    font-size: 0.85rem;
    cursor: pointer;
  }

  .tab-bar button.active {
    color: inherit;
    border-color: rgba(85, 216, 255, 0.6);
    background: rgba(85, 216, 255, 0.08);
  }

  .tab-body {
    border: 1px solid rgba(85, 216, 255, 0.18);
    border-radius: 6px;
    padding: 0.9rem 1rem;
    background: rgba(6, 19, 38, 0.35);
  }

  .mermaid-host {
    display: flex;
    justify-content: center;
    overflow-x: auto;
  }

  .mermaid-fallback {
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.8rem;
    white-space: pre-wrap;
    word-break: break-word;
    color: var(--chorais-cyan, #55d8ff);
  }

  .map-facts,
  .decision-facts,
  .provider-facts {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 0.7rem;
    margin: 0.9rem 0 0;
  }

  .decision-facts {
    margin-top: 0.4rem;
  }

  .map-facts dt,
  .decision-facts dt,
  .provider-facts dt {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--chorais-muted, #8fa7c4);
  }

  .map-facts dd,
  .decision-facts dd,
  .provider-facts dd {
    margin: 0.15rem 0 0;
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.82rem;
    word-break: break-word;
  }

  .tab-body h4 {
    margin: 1rem 0 0.2rem;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--chorais-cyan, #55d8ff);
  }

  .tab-body h5 {
    margin: 0.8rem 0 0.2rem;
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--chorais-muted, #8fa7c4);
  }

  .map-loading {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.4rem 0;
  }

  .spinner {
    flex: none;
    width: 1.1rem;
    height: 1.1rem;
    border: 2px solid rgba(85, 216, 255, 0.25);
    border-top-color: var(--chorais-cyan, #55d8ff);
    border-radius: 50%;
    animation: trace-map-spin 0.9s linear infinite;
  }

  @keyframes trace-map-spin {
    to {
      transform: rotate(360deg);
    }
  }

  .ranked-candidates {
    margin: 0.2rem 0 0;
    padding-left: 1.1rem;
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.82rem;
  }

  .ranked-candidates li {
    margin: 0.15rem 0;
    word-break: break-word;
  }

  .persona-card {
    border: 1px solid rgba(85, 216, 255, 0.18);
    border-radius: 6px;
    padding: 0.8rem 0.9rem;
    margin-bottom: 0.9rem;
    background: rgba(6, 19, 38, 0.45);
  }

  .persona-card header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 0.8rem;
    flex-wrap: wrap;
    margin-bottom: 0.5rem;
  }

  .persona-card h4 {
    margin: 0;
    font-size: 1rem;
  }

  .badges {
    display: flex;
    gap: 0.4rem;
    flex-wrap: wrap;
  }

  .badge {
    border: 1px solid rgba(85, 216, 255, 0.3);
    border-radius: 999px;
    font-size: 0.72rem;
    padding: 0.1rem 0.55rem;
    color: var(--chorais-muted, #8fa7c4);
  }

  .badge.ok {
    color: var(--success, #4ade80);
    border-color: rgba(74, 222, 128, 0.4);
  }

  .badge.reported {
    color: var(--chorais-cyan, #55d8ff);
    border-color: rgba(85, 216, 255, 0.45);
  }

  .badge.attribution {
    color: var(--warning, #fbbf24);
    border-color: rgba(251, 191, 36, 0.45);
  }

  .answer-text {
    margin: 0;
    font-family: inherit;
    font-size: 0.9rem;
    white-space: pre-wrap;
    word-break: break-word;
    line-height: 1.5;
  }

  .answer-text.json {
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.8rem;
  }

  .raw-output {
    margin-top: 0.9rem;
  }

  .raw-output summary {
    cursor: pointer;
    color: var(--chorais-muted, #8fa7c4);
    font-size: 0.8rem;
  }

  .raw-output pre {
    margin: 0.5rem 0 0;
    max-height: 20rem;
    overflow: auto;
    font-family: 'JetBrains Mono Variable', monospace;
    font-size: 0.75rem;
    white-space: pre-wrap;
    word-break: break-word;
    border: 1px solid rgba(85, 216, 255, 0.15);
    border-radius: 6px;
    padding: 0.7rem;
    background: rgba(6, 19, 38, 0.55);
  }

  .muted {
    color: var(--chorais-muted, #8fa7c4);
    font-size: 0.85rem;
  }

  .sources {
    margin-top: 1rem;
    font-size: 0.75rem;
  }
</style>
