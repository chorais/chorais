# D04-D6 — Design Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D6)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Design-only commission: nothing implemented, nothing run, no estate touched, no commit (G-11/G-12).

## 1. Determination

The design review determines that the Evidence-Dereference Gap (CF-SYN-1) is closeable **without new doctrine, without forking the formation chain, and without weakening any ratified boundary** — because the doctrine already ratifies what the implementation omitted: the provider was always meant to receive Selected Knowledge (IA-05 §7–8; understanding-model §13 lists Knowledge State among replay inputs). Design-04 supplies the missing **projection contract**: what is dereferenced, what is projected, in what form, under what conditions, and with what replay guarantees.

## 2. The ratified-answer-of-record (act §18 — What/Why/Form/Replay)

| Question | Answer of record |
|---|---|
| **What enters understanding formation?** | The Minimum Useful Context (D04-D2 §3, D04-D3 §6): declared corpus as content-pinned AssertionBlocks (statement, posture, revision pin, visibility, lineage/contradiction presence); corpus-scoped RelationshipBlocks (typed triples); declared conditioning (existing channels); the instruction envelope (existing). Accepted Engrams enter only as declared inputs, content and metadata (D04-D1 §5). |
| **Why?** | Doctrine (Provider Input Package / Selected Knowledge — IA-05 §7–8), evidence (Fixture B: identity-only formation is content-blind — CF-SYN-1), and ratified determination (RELATIONSHIP INFLUENCE = DEMONSTRATED makes corpus-scoped relationship awareness evidence-backed). |
| **In what form?** | Knowledge content Raw; typed structures Summarised; identity/lineage/governance-adjacent state Metadata; governance surfaces, chain values, cross-corpus relationships and Engram Candidates Not Included (D04-D2 field tables). Every projected item stamped (RevisionPin + ContentDigest) or refused. |
| **With what replay guarantees?** | The Two-Tier Replay Model (D04-D4): R1 re-derived byte-identity on deterministic surfaces (unchanged, identity extended to content digests); R2 witnessed-request replay for non-deterministic providers — the request-with-content-pins is the replay object, the response is witnessed evidence. Fail-closed on phantom refs, stale pins, content drift, unwitnessed responses. |

## 3. Acceptance criteria assessment (act §14)

| AC | Assessment |
|---|---|
| AC-D04-1 Every artefact class reviewed | **Satisfied** — KF-1..KF-11 each carry a class-level row and field-level disposition (D04-D2 §§1–2); KF-9/10/11 handled as distributed contexts with the doctrine-status negative disclosed |
| AC-D04-2 Content projection model defined | **Satisfied** — Dereference Model (D04-D1 §3), DereferencedEvidenceBlock schemas (D04-D1 §4), projection forms and field classes (D04-D2) |
| AC-D04-3 Replay implications defined | **Satisfied** — Two-Tier Model, replay object, transition table, fail-closed semantics (D04-D4) |
| AC-D04-4 Noise-budget posture defined | **Satisfied** — NB-1..NB-5 answered; noise rules default-on, no per-run dials (D04-D3) |
| AC-D04-5 Fixture outcomes re-evaluated | **Satisfied** — FX-A..D reinterpreted with the Canonical Before State preserved and the FX-C evidence absence disclosed (D04-D5) |
| AC-D04-6 Independent reviewer can explain inclusion/exclusion | **Satisfied** — every Include/Exclude/Forbidden cell carries its Why, grounded in doctrine, ratified determination, or GAP1 evidence (D04-D2 §4) |
| AC-D04-7 No implicit dereference remains | **Satisfied by design** — three enumerated postures (DP-1/DP-2/DP-3), every class assigned exactly one; the current implicit identifier-only posture is superseded by explicit verdicts; enforcement semantics specified (D04-D1 §8) |
| AC-D04-8 Compatible with governance, provenance, replay doctrine | **Satisfied** — ownership model, SP-1..SP-6, no-widening, provider-provenance extension (Dereference Manifest), TD-SYN-7 split, `lrv`/SDK/chain non-fork all preserved (D04-D1 §9, D04-D4 §3) |

## 4. PCG adjudication (WSG-SYN-GAP1 §3 — the executor-proposed set)

PCG-1..13 are **adopted as the requirement baseline of record**, with two qualifications: PCG-5's evidence chain is one-hop-Required/deeper-Optional (as proposed); PCG-9 is adopted verbatim as a hard boundary. No PCG is rejected. The "must NOT be provided" list (GAP1 §3 end) is adopted into the boundary of record (D04-D1 §7).

## 5. Authority decision points recorded for disposition

These are flagged for Authority determination at disposition; none blocks the design:

1. **Engram-as-declared-input surface** — whether IMPLEMENTATION-04 may commission CLI surface for declaring accepted Engrams as formation inputs, or whether that waits for a later act (design is ready either way; the current `understand`/`synthesis run` flag set is unchanged by this design).
2. **Dereference depth** — one-hop evidence by default confirmed; deeper chains remain Option-only until a future act scopes them (recommended to remain unscoped now).
3. **TD-SYN-7 split ratification** — the TD-7a/7b formulation in D04-D4 §3 requires Authority ratification as a threshold amendment of record.
4. **Provider determinism declaration** — providers must declare deterministic or non-deterministic posture to select R1/R2; the declaration mechanism is Implementation-04's to realise.

## 6. Implementation preconditions for IMPLEMENTATION-04 (act §18 gate)

If this design is ratified, Implementation-04's commission should require, at minimum:

- The content-resolving provider with DP-1 dereference, the DereferencedEvidenceBlock carriages, and the fail-closed validation table (D04-D1 §8) — phantom/stale-pin/drift/visibility/supersession typed refusals.
- The Two-Tier replay model with the request-with-content-pins as replay object and witnessed-response evidence carriage (D04-D4).
- Acceptance evidence on the preserved fixtures: FX-B After-state divergence (U1 ≠ U2 with attributable source mutation), FX-C content-channel divergence, FX-A equivalence preservation — no fixture regeneration (Disposition-01 §11).
- The echo surface retained verbatim as the R1 structural reference; no fork of `internal/synthesis`, `understand`, `lrv`, or the SDK.
- Makefile/scripts evidence-battery extension following the `scripts-syn` pattern.

## 7. Posture

**EXECUTED — COMPLETE RECOMMENDED.** All six deliverables filed (D04-D1..D6); the aggregate `WSG-D04-ALL_DELIVERABLES.md` is the byte-faithful concatenation. No implementation was performed (act §2); IMPLEMENTATION-04 is not commissioned until this design is complete, accepted and ratified.
