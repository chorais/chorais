// Additive presentation-layer extraction for the /demo result tabs
// (WS-9 Presence visual polish cycle — work-area ledger
// .fugue/work/WS9-PRESENCE-VISUAL-POLISH-CYCLE-01/CYCLE-LEDGER.md).
//
// Truthfulness contract (AP-1 / I01 unchanged): every field rendered by the
// result tabs is extracted from the REAL RuntimeResult payload
// (accumulated_outputs + trace). Nothing is invented, defaulted or
// simulated. Where a view needs data the payload does not carry (for
// example a persona answer that reports no confidence), the UI says so
// instead of fabricating a value.

import type { ChordRuntimeOutput, TraceEvent } from './demo';

export function asRecord(value: unknown): Record<string, unknown> | null {
  return value !== null && typeof value === 'object' && !Array.isArray(value)
    ? (value as Record<string, unknown>)
    : null;
}

function stringOrUndefined(value: unknown): string | undefined {
  return typeof value === 'string' ? value : undefined;
}

function numberOrUndefined(value: unknown): number | undefined {
  return typeof value === 'number' ? value : undefined;
}

// ---------------------------------------------------------------------------
// Tab 1 — trace map
// ---------------------------------------------------------------------------

export interface TraceMapNode {
  id: string;
  label: string;
  stageType?: string;
  isEntry: boolean;
  isFinal: boolean;
  nodeType: 'stage' | 'member' | 'adjudicator';
  status?: string;
}

export interface TraceMapEdge {
  from: string;
  to: string;
  label?: string;
}

export interface TraceMap {
  nodes: TraceMapNode[];
  edges: TraceMapEdge[];
  entryStageId: string | null;
  finalStageId: string | null;
  terminationReason: string | null;
}

// The plan skeleton is derived exclusively from real trace events:
//   - runtime_loop_start.metadata.canonical_runtime_step_ids — plan order
//   - runtime_loop_start.metadata.entry_stage_id — entry
//   - stage_start.metadata.stage_type — stage kind annotation
//   - routing_observability.metadata.next_stage_id / next_step_kind — edges
//   - runtime_loop_terminated.metadata.termination_reason — termination
//
// The trace carries no member-level persona-call events (stage-scoped
// events only), so cluster member-call and adjudicator nodes are derived
// from the REAL accumulated stage outputs: the stage's ``members`` record
// (one node per persona member with its terminal status) and the stage's
// ``collective_outcome`` (WS6-D decision mode/status) or ``arbitration``
// (WS6-A/B strategy) record as the adjudicator that brings the calls back.
export function buildTraceMap(output: ChordRuntimeOutput): TraceMap {
  const stageTypes = new Map<string, string>();
  let entryStageId: string | null = null;
  let terminationReason: string | null = null;
  const planOrder: string[] = [];
  const edges: TraceMapEdge[] = [];
  const seenEdge = new Set<string>();

  for (const event of output.trace ?? []) {
    const metadata = asRecord(event.metadata) ?? {};
    switch (event.event_kind) {
      case 'runtime_loop_start': {
        const entry = stringOrUndefined(metadata['entry_stage_id']);
        if (entry) entryStageId = entry;
        const steps = metadata['canonical_runtime_step_ids'];
        if (Array.isArray(steps)) {
          for (const step of steps) {
            if (typeof step !== 'string') continue;
            const stageId = step.startsWith('plan:') ? step.slice('plan:'.length) : step;
            if (!planOrder.includes(stageId)) planOrder.push(stageId);
          }
        }
        break;
      }
      case 'stage_start': {
        const stageId = stringOrUndefined(metadata['stage_id']);
        const stageType = stringOrUndefined(metadata['stage_type']);
        if (stageId && stageType) stageTypes.set(stageId, stageType);
        break;
      }
      case 'routing_observability': {
        const from = stringOrUndefined(metadata['stage_id']);
        const to = stringOrUndefined(metadata['next_stage_id']);
        if (from && to) {
          const edgeKey = `${from}->${to}`;
          if (!seenEdge.has(edgeKey)) {
            seenEdge.add(edgeKey);
            const kind = stringOrUndefined(metadata['next_step_kind']);
            edges.push({ from, to, label: kind && kind !== 'next_stage' ? kind : undefined });
          }
        }
        break;
      }
      case 'runtime_loop_terminated': {
        const reason = stringOrUndefined(metadata['termination_reason']);
        if (reason) terminationReason = reason;
        break;
      }
      default:
        break;
    }
  }

  const finalStageId = output.final_stage_id ?? null;
  const nodeIds = new Set<string>(planOrder);
  for (const edge of edges) {
    nodeIds.add(edge.from);
    nodeIds.add(edge.to);
  }
  if (entryStageId) nodeIds.add(entryStageId);
  if (finalStageId) nodeIds.add(finalStageId);

  // Preserve plan order first, then any routing-discovered stages.
  const orderedIds = [...planOrder];
  for (const id of nodeIds) {
    if (!orderedIds.includes(id)) orderedIds.push(id);
  }

  const nodes: TraceMapNode[] = orderedIds.map((id) => ({
    id,
    label: id,
    stageType: stageTypes.get(id),
    isEntry: id === entryStageId,
    isFinal: id === finalStageId,
    nodeType: 'stage' as const
  }));

  // Cluster sub-graphs: persona-call member nodes plus the adjudicator node,
  // sourced from the stage's accumulated output (see the derivation note above).
  const acc = asRecord(output.accumulated_outputs) ?? {};
  for (const stageId of orderedIds) {
    const stageOutput = asRecord(acc[stageId]);
    if (!stageOutput) continue;
    const membersRaw = asRecord(stageOutput['members']);
    if (!membersRaw) continue;
    const memberEntries = Object.entries(membersRaw);
    if (memberEntries.length === 0) continue;
    for (const [name, memberRaw] of memberEntries) {
      const member = asRecord(memberRaw);
      if (!member) continue;
      const memberId = derivedNodeId('M', stageId, name);
      nodes.push({
        id: memberId,
        label: name,
        isEntry: false,
        isFinal: false,
        nodeType: 'member',
        status: stringOrUndefined(member['status'])
      });
      edges.push({ from: stageId, to: memberId, label: 'call' });
    }
    const coRaw = asRecord(stageOutput['collective_outcome']);
    const arbRaw = asRecord(stageOutput['arbitration']);
    if (coRaw) {
      const mode = stringOrUndefined(coRaw['decision_mode']);
      nodes.push({
        id: derivedNodeId('A', stageId, ''),
        label: mode ? `Adjudicate — ${mode}` : 'Adjudicate',
        isEntry: false,
        isFinal: false,
        nodeType: 'adjudicator',
        status: stringOrUndefined(coRaw['decision_status'])
      });
    } else if (arbRaw) {
      const strategy = stringOrUndefined(arbRaw['strategy']);
      nodes.push({
        id: derivedNodeId('A', stageId, ''),
        label: strategy ? `Arbitrate — ${strategy}` : 'Arbitrate',
        isEntry: false,
        isFinal: false,
        nodeType: 'adjudicator'
      });
    }
    if (coRaw || arbRaw) {
      const adjudicatorId = derivedNodeId('A', stageId, '');
      for (const [name] of memberEntries) {
        edges.push({ from: derivedNodeId('M', stageId, name), to: adjudicatorId });
      }
    }
  }

  return { nodes, edges, entryStageId, finalStageId, terminationReason };
}

function derivedNodeId(prefix: string, stageId: string, name: string): string {
  return `${prefix}_${stageId}_${name}`.replace(/[^A-Za-z0-9_]/g, '_');
}

function mermaidNodeId(stageId: string): string {
  return `N_${stageId.replace(/[^A-Za-z0-9_]/g, '_')}`;
}

function mermaidLabel(text: string): string {
  return text.replace(/"/g, '#quot;');
}

// Dark-theme palette, keyed by what the payload actually declares (node
// type / real stage_type vocabulary): persona-call members (blue), the
// adjudicator (amber), cluster stages (teal), scena stages (violet),
// persona stages (indigo) and the runtime loop (neutral).
export function buildMermaidDefinition(map: TraceMap): string {
  const lines: string[] = ['flowchart TD'];
  const finalNodes: string[] = [];
  const entryNodes: string[] = [];
  const memberNodes: string[] = [];
  const arbiterNodes: string[] = [];
  const stageTypeNodes: Record<string, string[]> = {};

  if (entryStageHasNoIncoming(map) && map.entryStageId) {
    lines.push(`  LOOP(["runtime loop"]) --> ${mermaidNodeId(map.entryStageId)}`);
  }

  for (const node of map.nodes) {
    const id = mermaidNodeId(node.id);
    if (node.nodeType === 'member') {
      const label = node.status
        ? `${mermaidLabel(node.label)}<br/>${mermaidLabel(node.status)}`
        : mermaidLabel(node.label);
      lines.push(`  ${id}(["${label}"])`);
      memberNodes.push(id);
      continue;
    }
    if (node.nodeType === 'adjudicator') {
      const label = node.status
        ? `${mermaidLabel(node.label)}<br/>${mermaidLabel(node.status)}`
        : mermaidLabel(node.label);
      lines.push(`  ${id}("${label}")`);
      arbiterNodes.push(id);
      continue;
    }
    const label = node.stageType
      ? `${mermaidLabel(node.label)}<br/>${mermaidLabel(node.stageType)}`
      : mermaidLabel(node.label);
    lines.push(`  ${id}["${label}"]`);
    if (node.isFinal) finalNodes.push(id);
    if (node.isEntry) entryNodes.push(id);
    if (node.stageType === 'cluster' || node.stageType === 'scena' || node.stageType === 'persona') {
      (stageTypeNodes[node.stageType] ??= []).push(id);
    }
  }

  for (const edge of map.edges) {
    const label = edge.label ? `|"${mermaidLabel(edge.label)}"|` : '';
    lines.push(`  ${mermaidNodeId(edge.from)} -->${label} ${mermaidNodeId(edge.to)}`);
  }

  lines.push('  classDef clsLoop fill:#1a1d21,stroke:#adb5bd,color:#e9ecef');
  lines.push('  class LOOP clsLoop');
  if (memberNodes.length > 0) {
    lines.push(`  class ${memberNodes.join(',')} clsMember`);
    lines.push('  classDef clsMember fill:#08283f,stroke:#339af0,color:#d0ebff');
  }
  if (arbiterNodes.length > 0) {
    lines.push(`  class ${arbiterNodes.join(',')} clsArbiter`);
    lines.push('  classDef clsArbiter fill:#4a3708,stroke:#ffd43b,color:#ffec99');
  }
  const stageClassDefs: Record<string, string> = {
    cluster: 'fill:#0b3d33,stroke:#38d9a9,color:#c3fae8',
    scena: 'fill:#312b52,stroke:#b197fc,color:#e5dbff',
    persona: 'fill:#0b2f4b,stroke:#4dabf7,color:#d0ebff'
  };
  for (const [stageType, ids] of Object.entries(stageTypeNodes)) {
    if (ids.length === 0) continue;
    lines.push(`  class ${ids.join(',')} clsStage${stageType}`);
    lines.push(`  classDef clsStage${stageType} ${stageClassDefs[stageType]}`);
  }
  if (finalNodes.length > 0) {
    lines.push(`  class ${finalNodes.join(',')} finalStage`);
    lines.push('  classDef finalStage stroke-width:3px,font-weight:bold');
  }
  if (entryNodes.length > 0) {
    lines.push(`  class ${entryNodes.join(',')} entryStage`);
    lines.push('  classDef entryStage font-style:italic');
  }

  return lines.join('\n');
}

function entryStageHasNoIncoming(map: TraceMap): boolean {
  if (!map.entryStageId) return false;
  return !map.edges.some((edge) => edge.to === map.entryStageId);
}

// ---------------------------------------------------------------------------
// Tab 2 — persona answers
// ---------------------------------------------------------------------------

export interface PersonaAnswer {
  name: string;
  version?: string;
  participantKey?: string;
  status?: string;
  outputText: string;
  outputIsJson: boolean;
  // Confidence is surfaced ONLY when the persona's own answer reports it.
  confidence: string | number | null;
  confidenceReported: boolean;
  provider: Record<string, unknown>;
  attributionCodes: string[];
  authoredOrder?: number;
  completionOrder?: number;
  joinId?: string;
  sources: string[];
}

function unwrapAnswer(wrapper: unknown): Record<string, unknown> | null {
  const outer = asRecord(wrapper);
  if (!outer) return null;
  if ('output' in outer) return outer;
  if (Object.keys(outer).length === 1) {
    const inner = asRecord(Object.values(outer)[0]);
    if (inner && 'output' in inner) return inner;
  }
  return null;
}

interface RenderedOutput {
  text: string;
  isJson: boolean;
  parsed: Record<string, unknown> | null;
}

function renderAnswerOutput(answer: Record<string, unknown>): RenderedOutput {
  const out = answer['output'];
  if (typeof out === 'string') {
    const trimmed = out.trim();
    if (trimmed.startsWith('{') && trimmed.endsWith('}')) {
      try {
        const parsed = JSON.parse(trimmed);
        const record = asRecord(parsed);
        if (record) return { text: trimmed, isJson: true, parsed: record };
      } catch {
        // Not a JSON document — render the prose verbatim.
      }
    }
    return { text: out, isJson: false, parsed: null };
  }
  const record = asRecord(out);
  if (record) return { text: JSON.stringify(record, null, 2), isJson: true, parsed: record };
  if (out === undefined || out === null) return { text: '', isJson: false, parsed: null };
  return { text: String(out), isJson: false, parsed: null };
}

function extractConfidence(
  answer: Record<string, unknown>,
  parsed: RenderedOutput
): { value: string | number | null; reported: boolean } {
  // Only a value the answer itself carries is surfaced. Checked in the
  // answer object first, then inside a typed JSON document answer.
  const direct = answer['confidence'];
  if (typeof direct === 'string' || typeof direct === 'number') {
    return { value: direct, reported: true };
  }
  if (parsed.parsed) {
    const inner = parsed.parsed['confidence'];
    if (typeof inner === 'string' || typeof inner === 'number') {
      return { value: inner, reported: true };
    }
  }
  return { value: null, reported: false };
}

function mergePersonaAnswer(
  byName: Map<string, PersonaAnswer>,
  next: PersonaAnswer
): void {
  const existing = byName.get(next.name);
  if (!existing) {
    byName.set(next.name, next);
    return;
  }
  byName.set(next.name, {
    ...existing,
    ...Object.fromEntries(
      Object.entries(next).filter(([, v]) => v !== undefined && v !== null)
    ),
    // Keep the richer (reported) confidence and never lose the earlier one.
    confidence: next.confidenceReported ? next.confidence : existing.confidence,
    confidenceReported: next.confidenceReported || existing.confidenceReported,
    provider: Object.keys(next.provider).length > 0 ? next.provider : existing.provider,
    outputText: next.outputText || existing.outputText,
    sources: [...new Set([...existing.sources, ...next.sources])]
  }) as PersonaAnswer;
}

export function extractPersonaAnswers(output: ChordRuntimeOutput): PersonaAnswer[] {
  const byName = new Map<string, PersonaAnswer>();
  const acc = asRecord(output.accumulated_outputs) ?? {};

  const joinResults = asRecord(acc['__ws3b_join_results__']);
  if (joinResults) {
    for (const [joinId, entryRaw] of Object.entries(joinResults)) {
      const entry = asRecord(entryRaw);
      if (!entry) continue;
      const selected = asRecord(entry['selected']);
      if (!selected) continue;

      const evidence = asRecord(entry['evidence']);
      const participantsRaw = evidence && Array.isArray(evidence['participants'])
        ? evidence['participants']
        : [];
      const participantByKey = new Map<string, Record<string, unknown>>();
      for (const p of participantsRaw) {
        const po = asRecord(p);
        if (po && typeof po['key'] === 'string') participantByKey.set(po['key'], po);
      }

      for (const [personaName, wrapperRaw] of Object.entries(selected)) {
        const answer = unwrapAnswer(wrapperRaw);
        if (!answer) continue;
        const rendered = renderAnswerOutput(answer);
        const personaMeta = asRecord(answer['persona']);
        const participantEntry = [...participantByKey.entries()].find(
          ([key]) => key === `persona:${personaName}` || key.startsWith(`persona:${personaName}#`)
        );
        const participant = participantEntry?.[1] ?? null;
        const confidence = extractConfidence(answer, rendered);

        mergePersonaAnswer(byName, {
          name: personaName,
          version: personaMeta ? stringOrUndefined(personaMeta['version']) : undefined,
          participantKey: participantEntry?.[0],
          status: stringOrUndefined(answer['status']),
          outputText: rendered.text,
          outputIsJson: rendered.isJson,
          confidence: confidence.value,
          confidenceReported: confidence.reported,
          provider: asRecord(answer['provider_metadata']) ?? {},
          attributionCodes:
            participant && Array.isArray(participant['attribution_codes'])
              ? (participant['attribution_codes'] as string[])
              : [],
          authoredOrder: participant ? numberOrUndefined(participant['authored_order']) : undefined,
          completionOrder: participant
            ? numberOrUndefined(participant['completion_order'])
            : undefined,
          joinId,
          sources: [`__ws3b_join_results__.${joinId}.selected.${personaName}`]
        });
      }
    }
  }

  for (const [key, valRaw] of Object.entries(acc)) {
    if (!key.startsWith('stage_')) continue;
    const stageOutput = asRecord(valRaw);
    if (!stageOutput) continue;
    const members = asRecord(stageOutput['members']);
    if (!members) continue;

    for (const [name, memberRaw] of Object.entries(members)) {
      const member = asRecord(memberRaw);
      if (!member) continue;
      const outputs = member['outputs'];
      const answer = asRecord(outputs) && 'output' in (outputs as object)
        ? (outputs as Record<string, unknown>)
        : null;

      let rendered: RenderedOutput;
      if (answer) {
        rendered = renderAnswerOutput(answer);
      } else {
        rendered = {
          text: typeof outputs === 'string' ? outputs : JSON.stringify(outputs ?? '', null, 2),
          isJson: asRecord(outputs) !== null,
          parsed: null
        };
      }
      const personaMeta = answer ? asRecord(answer['persona']) : null;
      const confidence = extractConfidence(answer ?? {}, rendered);

      mergePersonaAnswer(byName, {
        name,
        version: personaMeta ? stringOrUndefined(personaMeta['version']) : undefined,
        participantKey: stringOrUndefined(member['participant_key']),
        status: stringOrUndefined(member['status']),
        outputText: rendered.text,
        outputIsJson: rendered.isJson,
        confidence: confidence.value,
        confidenceReported: confidence.reported,
        provider: answer ? (asRecord(answer['provider_metadata']) ?? {}) : {},
        attributionCodes: [],
        sources: [`${key}.members.${name}`]
      });
    }
  }

  return [...byName.values()].sort(
    (a, b) =>
      (a.authoredOrder ?? Number.MAX_SAFE_INTEGER) - (b.authoredOrder ?? Number.MAX_SAFE_INTEGER) ||
      a.name.localeCompare(b.name)
  );
}

// ---------------------------------------------------------------------------
// Tab 3 — decision reasoning
// ---------------------------------------------------------------------------

export interface ArbitrationReport {
  classification?: string;
  strategy?: string;
  selectedOutputKey?: string;
  selectedParticipant?: string;
  membersConsidered?: string[];
  failedMembers?: string[];
  refusedMembers?: string[];
}

export interface DissentReport {
  available?: boolean;
  mechanism?: string | null;
  note?: string;
  evidenceCount?: number;
}

export interface RankedCandidateReport {
  memberReference?: string;
  participantKey?: string;
  outputIndex?: number;
  scoreSource?: string;
  documentDigest?: string;
}

export interface EvaluationReport {
  evaluated?: boolean;
  policyStatus?: string;
  rankingPolicy?: string;
  procedure?: string;
  selectedCandidate?: string | null;
  tieDetected?: boolean;
  engineDissentRatio?: number;
  engineVetoTriggered?: boolean;
  rankedCandidates?: RankedCandidateReport[];
}

export interface CollectiveOutcomeReport {
  decisionStatus?: string;
  decisionMode?: string;
  decisionReached?: boolean;
  decisionValue?: string;
  resolutionResult?: string;
  cce?: EvaluationReport;
  equalVoice?: EvaluationReport;
}

// Reads one ``evaluations.<engine>`` record. Only fields the payload
// actually carries are extracted — absent fields stay undefined and are
// not rendered (AP-1: no invented evaluation facts).
function readEvaluation(raw: Record<string, unknown>): EvaluationReport {
  const tie = asRecord(raw['tie']);
  const rankedCandidates: RankedCandidateReport[] = [];
  if (Array.isArray(raw['ranked_candidates'])) {
    for (const candidateRaw of raw['ranked_candidates']) {
      const candidate = asRecord(candidateRaw);
      if (!candidate) continue;
      rankedCandidates.push({
        memberReference: stringOrUndefined(candidate['member_reference']),
        participantKey: stringOrUndefined(candidate['participant_key']),
        outputIndex: numberOrUndefined(candidate['output_index']),
        scoreSource: stringOrUndefined(candidate['score_source']),
        documentDigest: stringOrUndefined(candidate['document_digest'])
      });
    }
  }
  return {
    evaluated: typeof raw['evaluated'] === 'boolean' ? raw['evaluated'] : undefined,
    policyStatus: stringOrUndefined(raw['policy_status']),
    rankingPolicy: stringOrUndefined(raw['ranking_policy']),
    procedure: stringOrUndefined(raw['procedure']),
    selectedCandidate:
      stringOrUndefined(raw['selected_candidate']) ??
      (raw['selected_candidate'] === null ? null : undefined),
    tieDetected:
      tie && typeof tie['detected'] === 'boolean' ? tie['detected'] : undefined,
    engineDissentRatio: numberOrUndefined(raw['engine_dissent_ratio']),
    engineVetoTriggered:
      typeof raw['engine_veto_triggered'] === 'boolean' ? raw['engine_veto_triggered'] : undefined,
    rankedCandidates: rankedCandidates.length > 0 ? rankedCandidates : undefined
  };
}

function readCollectiveOutcome(coRaw: Record<string, unknown>): CollectiveOutcomeReport {
  const decision = asRecord(coRaw['decision']);
  const resolution = asRecord(coRaw['resolution']);
  const evaluations = asRecord(coRaw['evaluations']);
  const report: CollectiveOutcomeReport = {
    decisionStatus: stringOrUndefined(coRaw['decision_status']),
    decisionMode: stringOrUndefined(coRaw['decision_mode'])
  };
  if (decision) {
    if (typeof decision['reached'] === 'boolean') report.decisionReached = decision['reached'];
    const value = decision['value'];
    if (value !== undefined && value !== null) report.decisionValue = String(value);
  }
  const result = resolution?.['result'];
  if (result !== undefined && result !== null) report.resolutionResult = String(result);
  if (evaluations) {
    const cceRaw = asRecord(evaluations['cce']);
    const equalVoiceRaw = asRecord(evaluations['equal_voice']);
    if (cceRaw) report.cce = readEvaluation(cceRaw);
    if (equalVoiceRaw) report.equalVoice = readEvaluation(equalVoiceRaw);
  }
  return report;
}

export interface DecisionReport {
  joinId?: string;
  joinStrategy?: string;
  decisionKind?: string;
  decisionCause?: string | null;
  winner?: string | null;
  eligibleParticipants?: string[];
  completionOrderObserved?: string[];
  mergeOrder?: string[];
  timeoutMode?: string | null;
  timeoutPartial?: boolean;
  arbitration?: ArbitrationReport;
  selectedPersona?: { name?: string; version?: string };
  selectedOutput?: { outputKey?: string; participantKey?: string; nonSelected?: string[] };
  multiplicityNote?: string;
  dissent?: DissentReport;
  collectiveOutcome?: CollectiveOutcomeReport;
  // Truthful provenance: which payload locations the report was derived from.
  sources: string[];
}

function readDecisionFromJoinEntry(joinId: string, entry: Record<string, unknown>): DecisionReport {
  const report: DecisionReport = { joinId, sources: [`__ws3b_join_results__.${joinId}`] };
  report.joinStrategy =
    stringOrUndefined(entry['strategy']) ?? stringOrUndefined(entry['join_strategy']);
  report.decisionKind = stringOrUndefined(entry['decision_kind']);
  const evidence = asRecord(entry['evidence']);
  const decision = asRecord(entry['decision']) ?? (evidence ? asRecord(evidence['decision']) : null);
  if (decision) {
    report.decisionKind = stringOrUndefined(decision['kind']) ?? report.decisionKind;
    report.decisionCause = stringOrUndefined(decision['cause']) ?? null;
    report.winner = decision['winner'] === null ? null : String(decision['winner']);
  }
  if (evidence) {
    const stringList = (key: string): string[] | undefined => {
      const raw = evidence[key];
      return Array.isArray(raw) ? raw.filter((v): v is string => typeof v === 'string') : undefined;
    };
    report.eligibleParticipants = stringList('eligible_participants');
    report.completionOrderObserved = stringList('completion_order_observed');
    report.mergeOrder = stringList('merge_order');
    report.timeoutMode = stringOrUndefined(evidence['timeout_mode']) ?? null;
    report.timeoutPartial = typeof evidence['timeout_partial'] === 'boolean'
      ? evidence['timeout_partial']
      : undefined;
  }
  return report;
}

export function extractDecision(output: ChordRuntimeOutput): DecisionReport | null {
  const acc = asRecord(output.accumulated_outputs) ?? {};
  let report: DecisionReport | null = null;

  const joinResults = asRecord(acc['__ws3b_join_results__']);
  if (joinResults) {
    for (const [joinId, entryRaw] of Object.entries(joinResults)) {
      const entry = asRecord(entryRaw);
      if (!entry) continue;
      const joinReport = readDecisionFromJoinEntry(joinId, entry);
      report = report ? { ...report, ...joinReport, sources: [...report.sources, ...joinReport.sources] } : joinReport;
      break; // the demo fixtures carry a single join; extra joins stay available in the raw output
    }
  }

  for (const [key, valRaw] of Object.entries(acc)) {
    if (!key.startsWith('stage_')) continue;
    const stageOutput = asRecord(valRaw);
    if (!stageOutput) continue;

    const arbitrationRaw = asRecord(stageOutput['arbitration']);
    if (arbitrationRaw) {
      const arbitration: ArbitrationReport = {
        classification: stringOrUndefined(arbitrationRaw['classification']),
        strategy: stringOrUndefined(arbitrationRaw['strategy']),
        selectedOutputKey: stringOrUndefined(arbitrationRaw['selected_output_key']),
        selectedParticipant: stringOrUndefined(arbitrationRaw['selected_participant']),
        membersConsidered: Array.isArray(arbitrationRaw['members_considered'])
          ? (arbitrationRaw['members_considered'] as string[])
          : undefined,
        failedMembers: Array.isArray(arbitrationRaw['failed_members'])
          ? (arbitrationRaw['failed_members'] as string[])
          : undefined,
        refusedMembers: Array.isArray(arbitrationRaw['refused_members'])
          ? (arbitrationRaw['refused_members'] as string[])
          : undefined
      };
      report = {
        ...(report ?? { sources: [] }),
        arbitration,
        sources: [...(report?.sources ?? []), `${key}.arbitration`]
      };
    }

    const dissentRaw = asRecord(stageOutput['dissent']);
    if (dissentRaw) {
      const evidenceList = dissentRaw['evidence'];
      const dissent: DissentReport = {
        available: typeof dissentRaw['available'] === 'boolean' ? dissentRaw['available'] : undefined,
        mechanism: dissentRaw['mechanism'] === null ? null : stringOrUndefined(dissentRaw['mechanism']),
        note: stringOrUndefined(dissentRaw['note']),
        evidenceCount: Array.isArray(evidenceList) ? evidenceList.length : undefined
      };
      report = {
        ...(report ?? { sources: [] }),
        dissent,
        sources: [...(report?.sources ?? []), `${key}.dissent`]
      };
    }

    const coRaw = asRecord(stageOutput['collective_outcome']);
    if (coRaw) {
      const collectiveOutcome = readCollectiveOutcome(coRaw);
      report = {
        ...(report ?? { sources: [] }),
        collectiveOutcome,
        sources: [...(report?.sources ?? []), `${key}.collective_outcome`]
      };
    }

    const multiplicity = asRecord(stageOutput['multiplicity']);
    if (multiplicity && typeof multiplicity['note'] === 'string') {
      report = {
        ...(report ?? { sources: [] }),
        multiplicityNote: multiplicity['note'],
        sources: [...(report?.sources ?? []), `${key}.multiplicity`]
      };
    }

    const selectedRaw = asRecord(stageOutput['selected']);
    if (selectedRaw) {
      const selectedPersona = asRecord(stageOutput['selected_persona']);
      report = {
        ...(report ?? { sources: [] }),
        selectedOutput: {
          outputKey: stringOrUndefined(selectedRaw['output_key']),
          participantKey: stringOrUndefined(selectedRaw['participant_key']),
          nonSelected: Array.isArray(selectedRaw['non_selected'])
            ? (selectedRaw['non_selected'] as string[])
            : undefined
        },
        selectedPersona: selectedPersona
          ? {
              name: stringOrUndefined(selectedPersona['name']),
              version: stringOrUndefined(selectedPersona['version'])
            }
          : undefined,
        sources: [...(report?.sources ?? []), `${key}.selected`]
      };
    }
  }

  // Fallback: cluster provenance carried on real stage_end trace events.
  if (!report?.arbitration) {
    for (const event of output.trace ?? []) {
      if (event.event_kind !== 'stage_end') continue;
      const metadata = asRecord(event.metadata) ?? {};
      const provenance = asRecord(metadata['cluster_provenance']);
      const arbitrationRaw = provenance ? asRecord(provenance['arbitration']) : null;
      if (arbitrationRaw) {
        report = {
          ...(report ?? { sources: [] }),
          arbitration: {
            classification: stringOrUndefined(arbitrationRaw['classification']),
            strategy: stringOrUndefined(arbitrationRaw['strategy']),
            selectedOutputKey: stringOrUndefined(arbitrationRaw['selected_output_key']),
            selectedParticipant: stringOrUndefined(arbitrationRaw['selected_participant']),
            membersConsidered: Array.isArray(arbitrationRaw['members_considered'])
              ? (arbitrationRaw['members_considered'] as string[])
              : undefined,
            failedMembers: Array.isArray(arbitrationRaw['failed_members'])
              ? (arbitrationRaw['failed_members'] as string[])
              : undefined,
            refusedMembers: Array.isArray(arbitrationRaw['refused_members'])
              ? (arbitrationRaw['refused_members'] as string[])
              : undefined
          },
          sources: [...(report?.sources ?? []), `trace.stage_end.cluster_provenance.arbitration`]
        };
        break;
      }
    }
  }

  return report;
}

export type { TraceEvent };
