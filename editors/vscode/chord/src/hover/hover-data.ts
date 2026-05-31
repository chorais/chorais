export interface HoverDocEntry {
  summary: string;
  docsPath: string;
}

export const HOVER_DOCS: Record<string, HoverDocEntry> = {
  scena: {
    summary: "Scena declares deterministic execution flow with stages, invocations, and transitions.",
    docsPath: "/spec/chord/chord-scena-semantic-contract-frozen-xm3"
  },
  persona: {
    summary: "Persona captures identity, lifecycle, and capability bindings for execution.",
    docsPath: "/spec/chord/chord-persona-registry"
  },
  capability: {
    summary: "Capability describes allowed operations and policy constraints for a persona or lane.",
    docsPath: "/spec/chord/chord-provider-capabilities"
  },
  provider: {
    summary: "Provider defines execution lane bindings and operational transport surfaces.",
    docsPath: "/spec/chord/chord-provider-registry"
  },
  assembly: {
    summary: "Assembly composes language-level structures into a named unit.",
    docsPath: "/spec/chord/chord-ensemble-structure"
  },
  chorus: {
    summary: "Chorus identifies orchestrated behavior and runtime activation targets.",
    docsPath: "/spec/chord/chord-ensemble-overview"
  },
  "entry_stage": {
    summary: "entry_stage identifies where deterministic execution starts in scena/IR flows.",
    docsPath: "/spec/runtime/scena-creation-ingestion-materialization-spec"
  },
  invocations: {
    summary: "invocations enumerate deterministic operation calls emitted by the staged pipeline.",
    docsPath: "/spec/chord/chord-ir-semantic-contract-frozen-xm3"
  },
  transitions: {
    summary: "transitions define control movement between stages, including error routing.",
    docsPath: "/spec/chord/chord-ir-semantic-contract-frozen-xm3"
  },
  metadata: {
    summary: "metadata carries governance and trace context used by runtime and policy gates.",
    docsPath: "/governance/overview"
  },
  run: {
    summary: "run identifies runtime execution intent and associated orchestration target.",
    docsPath: "/spec/runtime/runtime-overview-xm4"
  },
  "effective-ir": {
    summary: "EffectiveIR is the normalized form used for deterministic runtime planning.",
    docsPath: "/spec/chord/chord-effective-ir"
  }
};