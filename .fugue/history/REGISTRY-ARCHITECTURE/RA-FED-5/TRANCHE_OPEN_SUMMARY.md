# RA-FED:5 — Registry Federation — Tranche Open Summary

> Informational and non-authoritative (FM-M1). The authoritative records of
> this tranche remain the session log, DECOR, ADRs, and authority records.

## Purpose

RA-CORE:1 established what participates; RA-TAX:2 established how
participation is organised; RA-REL:3 established how participation
connects; RA-API:4 established how participation is exercised. RA-FED:5 —
the final tranche of REGISTRY-ARCHITECTURE — determines how authoritative
declared state becomes discoverable, resolvable, understandable and usable
across authority boundaries: what propagates, what federates, whether
federation is transfer or visibility, and what convergence means — without
losing authority. Its governing question: "How does authoritative declared
state become federated without losing authority?"

## Success Criteria

Per the commission's acceptance framework (AC-FED-1..AC-FED-8): federation
unit, federation payload, discovery model, cross-estate resolution model,
convergence model, and federation failure framework all determined; all
findings compatible with the mandatory gates FED-Q1, CL-1..CL-8, MESH-1
and CRI-LT-1; outputs consistent with the four established architectural
layers; and a Registry implementation able to discover, validate, resolve
and exercise a capability across authority boundaries using only adopted
architecture.

## In Scope

Advertisement propagation; federation discovery; cross-estate resolution;
convergence; visibility models; authority boundaries; federation
resolution models; federation failure semantics; federation participation
models; mesh participation — where evidence supports them. Primary
questions: FQ-1 (what propagates?), FQ-2 (what federates?), FQ-AU-1..4 and
FQ-AV-1..4 (authority-domain unit, declared-state payload,
transfer-vs-visibility, convergence semantics).

## Out of Scope

Reopening adopted doctrine (TM-1, FM-7, TY-8, RL-M, AP-M); defining
programming languages, runtimes, storage technologies, network transports,
or specific protocols; dispositioning CRI-1 (Registry Locality &
Resolution) or CRI-2 (Lattice Validation) — both remain RECORDED, DEFERRED;
federation may analyse locality consequences but may not settle them
(FR-CRI-1).

## Expected Deliverables

- D-14 `registry-federation-model-v1.md` — federation unit, participants,
  authority boundaries, propagation model
- D-15 `registry-discovery-model-v1.md` — advertisement, discovery,
  visibility, resolution relationships
- D-16 `registry-convergence-model-v1.md` — convergence, failure models,
  cross-estate interpretation, federation outcomes

## Potential Follow-On Work

RA-FED:5 is the final tranche of the programme topology; its closure
completes the five-layer architectural model (Core / Taxonomy /
Relationships / API Architecture / Federation). Standing future
evaluations carried beyond the tranche: CRI-1 Reconciliation (routed
locality implications), CRI-2 (Lattice Validation), CRI-LT-1
(Chorais/Lattice litmus test), and implementation-estate matters (concrete
encodings, discovery-expression syntax, compatibility policy schemas).

## Executive Summary

The fifth and final tranche of REGISTRY-ARCHITECTURE opens with an
unusually rich pre-commission foundation: binding opening constraints
(language/runtime/framework/transport neutrality, canonical-representation
principles, typed fail-closed failure semantics), three framing papers,
and a locality ruling all issued by the Authority before commission. The
tranche must answer two first-order questions — what actually propagates
between ownership boundaries, and what the unit of federation is — without
assuming any candidate model, then build discovery, resolution and
convergence architecture on those answers. All candidate models face
mandatory cross-language conformance gates before adoption. The tranche
opens under a direct commission with TIER-2 charter provenance (its
predecessor left no successor charter — a recorded lifecycle gap), and its
successful closure completes the programme's architectural framework:
participation, classification, connection, exercise and federation.
