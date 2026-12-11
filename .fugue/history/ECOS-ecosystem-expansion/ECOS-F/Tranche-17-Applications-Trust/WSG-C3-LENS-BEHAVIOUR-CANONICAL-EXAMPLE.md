# WSG-C3 — Lens Behaviour Canonical Example (EX-LENS-101)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§6 EX-LENS-101; §11 WSG-C3)
> Carry-forward of record: CF-WSG-3 EX-LENS-101 (R-17-6) — now EXECUTED
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G canonical example (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — WALKTHROUGHS VERIFIED BY RUNTIME EXECUTION · ACCEPTED — CANONICAL LENS BEHAVIOUR EXAMPLE OF RECORD (CANONICAL-01-DISPOSITION-01 §3, 2026-12-10)
> Uses the accepted operational lens corpus (LEN-R1..R5) of record.
> Validation: every command in §5–§7 was executed in `/tmp/conf-lens-demo`; quoted outputs are real.

## 0. How to read this document

No RTM, CEM, verification packs or programme-history knowledge required
(AC-WSG-C10). Runtime distinction (R-17-5; commission §8):

| Runtime | Tool | Role in this example |
|---|---|---|
| Reference Runtime | `cmd/lrv` | Where the accepted corpus runs live (descriptor-driven, multi-perspective arms) |
| Operational Runtime | `cmd/lattice understand` | Where you can feel lens behaviour yourself, deterministically |
| Application Runtime | *(none yet)* | Future (WSG-D5 P5, deferred) |

## 1. Purpose and question (commission §6)

**Purpose:** explain lenses to normal humans.
**Question:** *Why does the understanding change when the lens changes?*

## 2. Canonical explanation — "What is a lens, and why does it change the answer?"

Ask five professionals to describe a river. The engineer talks about flow
control and flood management; the ecologist talks about habitat and
biodiversity; the economist talks about water rights and hydropower. Same
river. Same facts. Different *understanding*.

A **lens** is how Lattice makes that phenomenon explicit, governed and
replayable. A Lens is a governed interpretation artefact which defines
how Understanding should derive significance from available Knowledge. A
Lens is not Knowledge. A Lens is not Understanding. A Lens defines how
Understanding occurs
(`ECOS-F/shared-understanding/perspective-model.md L1601–1638`).

Concretely, a lens may declare: goals, filters, vocabulary, relationship
preferences, fact thresholds, confidence thresholds, composition rules,
conflict rules (`perspective-model.md L1607–1638`). The decisive sentence
of the whole construct: **"A Lens does not create Knowledge. A Lens
influences Understanding"** (`perspective-model.md L133–135`).

The accepted operational lens corpus of record demonstrates this on five
real-world subjects — City (London), Forest, River, Hospital, Climate —
each examined under several named lenses, e.g. Forest under
Scientific/Commercial/Conservation/Indigenous/Recreation, Climate under
Scientific/Policy/Economic/Infrastructure/Insurance
(`ECOS-F/AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02.md L48–126`). The
accepted disposition records that in **all five** examples: same subject,
same evidence, same perspective, different lens → different understanding
(`ECOS-F/AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-DISPOSITION-01.md L158–169`),
and — the central result — *"Changing a Lens changes Meaning. not merely
wording"* (`…LENS-VALIDATION-02-DISPOSITION-01.md L298–332`).

## 3. Coverage disposition (commission §6 coverage list)

| Coverage item | Where realised | Status |
|---|---|---|
| Lens Vocabulary | Lens-declared term vocabularies carried visibly on execution (`LV-1 lens vocabulary carriage`) | REALISED — demonstrated §5 |
| Lens Conditioning | Purpose→ReasoningEmphasis, Scope→DomainSalience, GovernanceRules→ExplanationEmphasis — canonical projection, fail-closed | REALISED — demonstrated §5 (`LV-2` carriages) |
| Lens Composition | Composition defines the order in which significance/vocabulary/thresholds apply; modes Additive/Override/Merge/Protected | REALISED at model level (`perspective-model.md L195–264`); multi-lens chains demonstrated §6 |
| Lens Ordering | Sequential significance: `Family Lens ↓ Travel Lens` ≠ `Travel Lens ↓ Family Lens` | REALISED — demonstrated §6 (digests differ) |
| Lens Conflict | Lens conflict is interpretation conflict, not knowledge conflict; never silently reconciled | REALISED — demonstrated §7 (`-conflict-strategy visibility`) |
| Lens Influence | Changing the lens changes understanding — the central result | REALISED — demonstrated §5–§6 |

Say-so on corpus provenance: the five accepted subjects are evidenced by
the LV-02 live-run arms (model-generated LLM captures; 684/684 checks
PASS — live-run evidence, not deterministic output). The **deterministic**
re-demonstration below uses the estate's four Active lenses
(`lens-governance`, `lens-operational`, `lens-discovery`,
`lens-preservation`) and the `lens-observer` perspective. The real-world
lens vocabulary (e.g. `lens-scientific`, `lens-clinical`) exists as
declared harness vocabulary on the Reference Runtime
(`lattice:cmd/lrv/main.go L1650–1690`) and in the run records — it is not
persisted as standalone FA-LENS records. Both facts are of record; neither
is upgraded.

## 4. The accepted corpus at a glance (LEN-R1..R5)

| Subject | Lenses of record | Accepted finding |
|---|---|---|
| LEN-R1 City (London) | Governance, Economic, Historical, Cultural | Ordering gov↔cult yields distinct understanding digests; composition reveals "administrative capital and economic engine" while non-salient records are disclosed as outside lens salience |
| LEN-R2 Forest | Scientific, Commercial, Conservation, Indigenous, Recreation | Scientific-first vs Conservation-first runs prioritise different frameworks; divergent records "noted but prioritized lower" or left "non-reconciled" |
| LEN-R3 River | Engineering, Ecological, Economic, Risk, Cultural | Engineering-first vs Ecological-first runs disagree on which record "holds higher interpretive priority" |
| LEN-R4 Hospital | Clinical, Financial, Governance, Patient | Patient-lens composition defines the hospital by "safety and dignity" while financial lens sees "a resource-constrained entity" |
| LEN-R5 Climate | Scientific, Policy, Economic, Infrastructure, Insurance | Policy/insurance composition "reprices liability and premiums"; scientific/policy coexistence "without reconciliation" |

All 15 real-world arms carry distinct understanding/proposal/candidate/
governance digests (`lattice:tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-LV02/run-01/verify/lv02-digest-table.tsv L12–26`).
Conflict worked example of record: governance-vs-operational priorities
diverge with "No reconciliations between governance and operational
priorities were performed" (`…LV02/run-01/conflict-govop/con-govop/…/document.json` reasoning trace).

## 5. Operator walkthrough — vocabulary and conditioning (VERIFIED)

Prerequisites: the `lattice` repository; a store containing Active
perspective and lens records (the LV-02 estate works as-is).

```sh
cd /path/to/lattice
go build -o /tmp/lattice ./cmd/lattice

# copy an estate that contains Active lens + perspective records
cp -R tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-LV02/run-01/surface/estate /tmp/ex-lens-estate

# 1. Look through the GOVERNANCE lens
/tmp/lattice understand -location /tmp/ex-lens-estate -perspective lens-observer \
  -question "How should the estate be governed through the lens chain?" \
  -evidence EX-CONF-001,EX-CONF-002 -confidence 0.86 -lenses lens-governance
# trace shows: LV-1 lens vocabulary carriage: lens-governance
#   (authority, stewardship, approval, challenge, review, lineage)
# result digest: b3456bdddb62…

# 2. Same store, same question, same evidence — OPERATIONAL lens:
/tmp/lattice understand … -lenses lens-operational
# trace shows: LV-1 lens vocabulary carriage: lens-operational
#   (recovery, availability, restart, failure, observability)
# result digest: 2547fec23399…   ← different understanding
```

**What the operator just learned:** the vocabulary and the conditioning
(reasoning emphasis, domain salience, explanation emphasis) change with
the lens; the digests change because the *understanding* changed. No LLM
is required — `understand` runs a deterministic echo provider by default,
so this is exactly reproducible on any machine.

Note: `understand` is a **read-side surface** — verified to write nothing
to the estate (file census before/after). Governance-gated writing
(proposals → candidates) is the lifecycle surfaces' domain.

## 6. Developer walkthrough — ordering is significant (VERIFIED)

The model of record says lens ordering "forms part of the deterministic
definition of understanding" (`perspective-model.md L254–255`); the
runtime proves it:

```sh
# chain order A: governance → operational
/tmp/lattice understand -location /tmp/ex-lens-estate -perspective lens-observer \
  -question "How should the estate be governed through the lens chain?" \
  -evidence EX-CONF-001,EX-CONF-002 -confidence 0.86 \
  -lenses lens-governance,lens-operational
# result digest f2a9234efc6d… · document digest b247c87e5a47… ·
# lens conditioning digest fad4fa64ce34…

# chain order B: operational → governance  (everything else identical)
/tmp/lattice understand … -lenses lens-operational,lens-governance
# result digest 410df8b7945f… · document digest 4d5a0b3b6e81… ·
# lens conditioning digest 1d0ade06af47…   ← ALL differ
```

Developer facts:

1. **Conditioning is a canonical, fail-closed projection**: `ReasoningEmphasis`
   = declared Purpose verbatim; `DomainSalience` = declared Scope keys,
   canonically sorted; `ExplanationEmphasis` = declared GovernanceRules
   keys; Concepts = declared Vocabulary in declared order — "never
   repaired, defaulted or silently dropped"
   (`lattice:internal/lens/conditioning.go L1–38`).
2. **Composition modes**: Additive, Override, Merge, Protected
   (`perspective-model.md L257–264`); conflict resolution is field-level
   within a lens's declared modes and composition-level precedence across
   lenses, with chain-order determinism (`lattice:internal/lens/conflict.go L1–7`).
3. **Replay drift is refused**: a replayed lens execution that does not
   reproduce the pinned execution is an error, not a shrug
   (`lattice:internal/lens/execute.go L252–262`).
4. **Invocation guidance (CF-WSG-5) — keep the two paths distinct**: lens
   conditioning acts within ONE formation (`-lenses` on `understand`);
   multi-perspective execution runs N independent runs per declared
   perspective (`-multi-perspective` on `cmd/lrv`; LRV-2 PERSPECTIVE-
   EXECUTION-01 §3). These are deliberately not combinable
   (`lattice:cmd/lrv/main.go L190–204`): "the multiplexer executes N
   independent runs… while the perspective set conditions ONE formation".

## 7. Lens conflict — visibility, never silent collapse (VERIFIED, commission AC-WSG-C5)

Lens conflict is not knowledge conflict: the underlying Knowledge Fabric
remains unchanged; conflict lives in interpretation, significance,
classification, thresholds, understanding behaviour
(`perspective-model.md L957–980`). The runtime makes it observable:

```sh
/tmp/lattice understand -location /tmp/ex-lens-estate -perspective lens-observer \
  -question "How should the estate be governed through the lens chain?" \
  -evidence EX-CONF-001,EX-CONF-002 -confidence 0.86 \
  -lenses lens-governance \
  -perspective-set governance,operational -conflict-strategy visibility
# → MPV-1 perspective set carriage (2 members, declared order)
#    MPV-2 conflict strategy: visibility (all matches attributed,
#        no winner selected …)
#    MPV-3 attribution: each finding and proposal discloses which
#        declared perspective(s) it matches … nothing is silently collapsed
```

Cross-check with `-conflict-strategy priority` ("first declared-order
match wins; overridden matches disclosed") produces a different result
digest — strategy choice is visible in the output, not buried. Accepted
validation of record: "Conflict remains visible, traceable and
unreconciled unless explicitly explained. Silent collapse was not
observed" (`ECOS-F/AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02-DISPOSITION-01.md L164–172`).

## 8. Replay walkthrough (commission AC-WSG-C4)

- **Determinism on the Operational Runtime:** identical commands produce
  identical digests every run (§5–§7 digests are stable across reruns;
  `understand` is read-only).
- **Replay twin on the Reference Runtime:** the accepted corpus ran
  through `cmd/lrv -descriptor <descriptor> -multi-perspective`, whose
  journal is the replayable record of record; a lens execution that
  cannot be re-derived identically is refused (§6.3). The corpus arms'
  journals and digest table (§4) are the pinned evidence of record.
- **Ordering + conflict behaviour survive replay** because the lens chain,
  vocabularies and conditionings are carried verbatim in the execution
  carriage (`LV-1`/`LV-2`/`PI-2` trace lines) — the replay input, not a
  reconstruction.

## 9. Governance explanation (commission AC-WSG-C5)

- **Lenses are governed artefacts**: they carry Governance Rules,
  Lineage, Scope and Status fields (`perspective-model.md L1620–1638`).
- **Only Active lenses/perspectives execute.** Verified fail-closed
  refusal: a lifecycle `Draft` perspective invoked by `understand` →
  `ET-1 invoke [E-ENUM-MEMBERSHIP] … only an Active (governance-released)
  perspective is executable`. Interpretation instruments go through
  governance before they can influence understanding — the same
  governance-first principle as exchange (WSG-C2 §6).
- **Protected-lens conflicts resolve only by declared governance values**
  (Abort/Escalate) — "protection is enforced by execution, never
  negotiated by it" (`lattice:internal/lens/conflict.go L1–7`).
- **Conflict is disclosed, not decided**: visibility strategy attributes
  every match; nothing is silently collapsed (§7).

## 10. Stewardship mapping (commission §7)

| Stewardship domain | Role in this example |
|---|---|
| **Synthesis** | Owns understanding generation, perspective execution and lens execution — the surfaces demonstrated here are Synthesis stewardship exercised |
| **Governance Framework** | Owns lens/perspective lifecycle (Draft → Active release), conflict governance values, and review/challenge of interpretation instruments |
| **Lattice** | Owns knowledge artefact inspection — the evidence corpus the lenses act upon |
| **RegistryHub** | Owns lens-record registry and change history (the FA-LENS records and their lifecycle positions are registry-reviewable) |
| **Synaptic** | Present in the model: lenses may declare relationship preferences; this demonstration exercised vocabulary/conditioning, not relationship traversal — recorded as not-exercised |
| Pathfinder / Iceberg | Not exercised by this demonstration — recorded as not-applicable rather than forced |

## 11. Traceability register (TD-WSG-C5)

| Claim | Evidence |
|---|---|
| Lens construct + data model | `ECOS-F/shared-understanding/perspective-model.md L116–153, L1601–1638` |
| Composition + ordering significance | same file L195–264 |
| Conflict doctrine | same file L957–980; `lattice:internal/lens/conflict.go L1–7` |
| Conditioning projection | `lattice:internal/lens/conditioning.go L1–38`; `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02.md §3 L69–95, §6 L143–158` |
| Accepted corpus (five subjects) | `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-LENS-VALIDATION-02.md L48–126`; acceptance `…LENS-REALISATION-02-DISPOSITION-01.md L158–169`; central result `…LENS-VALIDATION-02-DISPOSITION-01.md L298–332` |
| Digest differential (all arms distinct) | `lattice:tests/results/…/LRV2-LV02/run-01/verify/lv02-digest-table.tsv L12–26` |
| Verified runtime behaviour | /tmp/conf-lens-demo executions recorded verbatim in §5–§7 (`lens-order-A-gov-ops.txt`, `lens-order-B-ops-gov.txt`, `lens-single-gov.txt`, `lens-single-ops.txt`, `conflict-visibility.txt`) |
| Prior scheduling | `ECOS-F/Tranche-17-Applications-Trust/WSG-D4-DEVELOPER-SURFACE-INVENTORY.md L68–73` (CF-WSG-3 ADOPTED — SCHEDULED) |

**Confidence Score: 87 · Level: HIGH** — the central result ("changing a
lens changes meaning") is demonstrated deterministically on the
operational runtime AND by the accepted corpus evidence; corpus-provenance
caveats (LLM-capture arms; harness-declared vocabulary) are disclosed, not
hidden.
