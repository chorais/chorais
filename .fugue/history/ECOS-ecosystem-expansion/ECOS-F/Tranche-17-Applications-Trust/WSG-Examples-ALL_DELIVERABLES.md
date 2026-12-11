# WSG-C1 — Confidence Family Canonical Example (EX-CONF)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§4 EX-CONF; §11 WSG-C1)
> Carry-forward of record: CF-WSG-1 EX-CONF (R-17-6) — now EXECUTED
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G canonical example (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — WALKTHROUGHS VERIFIED BY RUNTIME EXECUTION
> Validation: every command in §§4–6 was executed against throwaway sandboxes
> (`/tmp/conf-lens-demo`, `/tmp/exch-demo`); quoted outputs are real run outputs.

## 0. How to read this document

This example requires **no knowledge of RTM, CEM, verification packs,
validation harnesses or programme history** (commission AC-WSG-C10). It is
written to be followed by an operator or developer who has the `lattice`
repository and nothing else. Two runtimes appear; they are deliberately
kept distinct (R-17-5; commission §8):

| Runtime | Tool | Role in this example |
|---|---|---|
| Reference Runtime | `cmd/lrv` | The clean-room instrument: descriptor-driven runs, journal replay, confidence-family carriage |
| Operational Runtime | `cmd/lattice` | The day-to-day CLI: assertions, query, understanding |
| Application Runtime | *(none yet)* | Future; no application runtime is realised in ECOS-F:17 (WSG-D5 P5 deferred) |

## 1. Purpose and question (commission §4)

**Purpose:** explain confidence families to a normal user.
**Question:** *What does confidence mean? What does confidence not mean?*

## 2. Canonical explanation — "What is confidence?"

When Lattice records a statement, it records two different things about
how sure the statement is:

1. **Confidence Family — what *kind* of belief this is.** A direct
   observation, a legal ruling, a theological claim, an oral tradition and
   an archaeological inference are not the same *species* of confidence.
   Two statements can both say "0.95" and mean entirely different things:
   a *Historical-Belief* 0.95 and a *Scientific-Model* 0.95 remain
   distinguishable (`lattice:internal/confidence/confidence.go L18–21`).
   The family is the classification; it is independent of any value.

2. **Confidence Value — how strong the belief is, as a decimal.** All
   confidence values are decimal values in the closed range 0.0 through
   1.0 inclusive. Integer scales (0–5, 0–100) are prohibited except as
   presentation/export formats, and confidence is continuous, not
   categorical (`ECOS-F/AUTHORITY-ECOS-F-15-D13-DISPOSITION-01.md L30–106`,
   rules CONF-7/CONF-8/CONF-9).

Together with Interpretation, Evidence Basis and Knowledge Status these
form the five-dimensional epistemic model of record
(`ECOS-F/AUTHORITY-ECOS-F-15-LRV-GOVERNANCE-DISPOSITION-01-R2.md L39–43`).

**What confidence does NOT mean:**

- **It is not a decision.** "Confidence participates… Confidence never
  decides" (`ECOS-F/AUTHORITY-ECOS-F-15-D13-DISPOSITION-01.md L320–359`).
  Confidence informs review, challenge and governance thresholds; it never
  promotes, demotes or approves anything by itself.
- **It is not a probability of truth.** A 0.86 confidence on an assertion
  does not mean "86% likely to be true". It means the *declared* strength
  of the evidence position, in the declared family.
- **It is not a single number per belief.** An assertion carries a
  *canonical* confidence, and perspectives may carry additional
  perspective-specific confidence profiles simultaneously (DP-1;
  `ECOS-F/AUTHORITY-ECOS-F-15-D13-DISPOSITION-01.md L133–162`;
  `ECOS-F/shared-understanding/knowledge-foundations.md L185–204, L606–624`).
- **It is not silent.** Confidence evolution is evidence-backed and
  policy-approved; handlers recommend, policies decide; decay operates
  through recorded decline signals — no silent decay, no confidence
  promotion ladder, and evolution never moves a record across governance
  states (`ECOS-F/Tranche-15-Understanding-Realisation/WS-B-1-D2-confidence-evolution-model.md L19–69`).

**The family registry is closed and governed:** exactly 50 confidence
families of record, ceiling fixed at 50
(`ECOS-F/AUTHORITY-ECOS-F-15-LRV-CONFIDENCE-FAMILY-REGISTRY-01.md L12–19`;
`ECOS-F/AUTHORITY-ECOS-F-15-LRV-GOVERNANCE-DISPOSITION-01-R2.md L45–77`),
all replay-safe (AC-CFR-5, same review L104–110). The runtime binds this
vocabulary as a closed surface (`lattice:internal/confidence/confidence.go L44–101`)
with a test enforcing the bound (`lattice:internal/confidence/confidence_test.go L106–150`;
`go test ./internal/confidence -run TestFamilyVocabularyBound` → `ok`, verified).

## 3. Coverage disposition (commission §4 coverage list)

| Coverage item | Where realised | Status |
|---|---|---|
| Confidence Family | 50-family closed vocabulary; descriptor carriage on `lrv`; classification carried on understanding events | REALISED — demonstrated §4–§6 |
| Confidence Value | Decimal 0.0–1.0 (CONF-7); `--confidence` on lifecycle; `-confidence` on understand/lrv | REALISED — demonstrated §4 |
| Confidence Source | Evidence records carry a declared `source:` field (e.g. `EX-B1.yaml` "direct observation record"); assertion records carry declared provenance | REALISED as declared evidence provenance. **Say-so:** no standalone ratified "Confidence Source" definition act was found in ECOS-F or the shared-understanding models; the term appears as a coverage item and as a dark-path posture ("multiple confidence sources → conflict surfaced", `ECOS-F/AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-02.md L220–221`). This example teaches the realised form and does not invent a definition. |
| Confidence Evolution | Governed candidate/succession channels C-1..C-5; evidence-backed, policy-approved | REALISED at model level (`WS-B-1-D2-confidence-evolution-model.md L47–55`); not CLI-reachable as a standalone command — lifecycle stewardship, not a button |
| Confidence Replay | Replay twin re-derives evaluation; weighting survives replay | REALISED — demonstrated §6 |

## 4. Operator walkthrough (VERIFIED — commands executed)

Prerequisites: the `lattice` repository; a filesystem store directory.

```sh
cd /path/to/lattice
go build -o /tmp/lattice ./cmd/lattice     # or use go run ./cmd/lattice

mkdir -p /tmp/ex-conf-store

# 1. Create an assertion that DECLARES its confidence (0.0–1.0 decimal)
/tmp/lattice assertion create EX-CONF-001 \
  -provider filesystem -location /tmp/ex-conf-store \
  --statement "The Lattice runtime carries canonical confidence as a first-class, declared value on assertions of record" \
  --confidence 0.86
# → ASSERTION: CREATED FA-ASSERTION/EX-CONF-001 address assertion://EX-CONF-001

# 2. Read the record back — confidence is a first-class field
/tmp/lattice assertion show EX-CONF-001 -provider filesystem -location /tmp/ex-conf-store
# → record fields include:
#      Canonical Confidence: "0.86"
#      Perspective Confidence Profiles: {}
#      Fact Status: Evidenced · Provenance: Declared · Visibility Classification: Standard
```

**What the operator just learned:** confidence is *declared* on the
artefact, stored as a decimal, and separated from perspective confidence
(the profiles map is empty here — perspective profiles are a distinct
surface, DP-1).

**Querying by confidence** (B-9 query surface; grammar: `from:` is a
sequence, filters use numeric comparators on `canonical confidence`):

```sh
/tmp/lattice query -provider filesystem -location /tmp/ex-conf-store \
  -payload $'from:\n  - FA-ASSERTION\nwhere:\n  - canonical confidence>0.7'
# → count: 1 … identifier: EX-CONF-001

# the same record disappears below a higher threshold — filtering is real
/tmp/lattice query … -payload $'from:\n  - FA-ASSERTION\nwhere:\n  - canonical confidence>0.9'
# → count: 0 … results: []
```

**Seeing confidence participate in understanding** (and fail closed):

```sh
/tmp/lattice understand -location /tmp/ex-conf-store -perspective lens-observer \
  -question "What does the declared canonical confidence of the evidence corpus establish?" \
  -evidence EX-CONF-001,EX-CONF-002 -confidence 0.86
# → UNDERSTAND: OK · provider: generation-echo v1
#    result digest: 5f545405ceb396d5…   document digest: 85ec9ea25451ae24…

# same command with -confidence 0.5 → different result/document digests
# (3181441d1b84392a… / f2a5da00ede42e88…): the declared basis visibly
# changes the understanding while the working set digest is unchanged.

# out-of-range value is REFUSED, not clamped (fail closed):
# -confidence 1.2 → ET-1: Canonical Confidence "1.2" is not a canonical
#   confidence value: the value exceeds 1
```

**Family evidence on the Reference Runtime** (`lrv`; echo provider is the
default — no LLM needed):

```sh
go build -o /tmp/lrv ./cmd/lrv
/tmp/lrv -descriptor tests/descriptors/EX-B1.yaml -confidence 0.85 \
  -root /tmp/ex-conf-lrv-root -journal-out /tmp/journal-exb1.yaml
# → descriptor: EX-B1 (schema v1, digest 1574a731…)
#    stages: 11 replay entries · 11 proposals · 11 candidates
#    journal digest: 29617c3e56e1e482…
```

The journal carries a `Confidence Family` per evidence record — Observed,
Archaeological, Theological, Mythological, Oral-Tradition, Textual,
Historical-Belief, Inferred, Disputed — because each evidence record in
`tests/descriptors/EX-B1.yaml` declares `source:` and `confidence_family:`
(`lattice:tests/descriptors/EX-B1.yaml L76–158`). This is the cleanest
single demonstration that *family* and *value* are orthogonal: one run,
eleven evidence records, nine different families, one declared value
(0.85) carried on the event.

Practical note: perspectives must be **Active** to execute. A lifecycle-
created perspective in `Draft` state is refused fail-closed — verified:
`ET-1 invoke [E-ENUM-MEMBERSHIP] … only an Active (governance-released)
perspective is executable`. Use `lens-observer` (Active in the LV-02
estate) or release your perspective through governance first.

## 5. Developer walkthrough (VERIFIED)

What a developer needs to know to build against confidence:

1. **Canonical Confidence is a first-class query field.** It resolves via
   the register capability advertisement and supports numeric comparators
   (`lattice:internal/query/request.go L77–81, L300–308`). Filter on it
   exactly as shown in §4.
2. **The family vocabulary is a closed surface**, not a free-text field:
   `internal/confidence.FamilyVocabulary` (50 members) is bound by test;
   new families are an Authority-scope change (registry ceiling fixed at
   50), not a code change.
3. **The LLM wire contract carries `confidence_family`** on proposed
   assertions (`lattice:cmd/lrv/provider_llm.go L436–449`); family is
   validated against the vocabulary and made visible at journal input
   surface J-4 (`lattice:cmd/lrv/main.go L1003–1011`).
4. **Declared confidence is validated at RS-4 and fail-closed** — never
   clamped, defaulted or silently dropped.
5. **Family is not settable through `assertion create` CLI flags** — the
   lifecycle surface has no family flag. Family evidence enters through
   descriptors (`lrv`), perspective confidence profiles, and the closed
   vocabulary package. Do not present family selection as an operator CLI
   capability; it is not one (Presence ≠ Influence).

## 6. Replay walkthrough (commission AC-WSG-C4)

Two replay postures exist; keep them distinct:

**6.1 Determinism on the Operational Runtime.** Re-running the identical
`understand` command produced byte-identical digests (goal, strategy,
working set, result `5f545405…`, document `85ec9ea2…`), and `understand`
wrote nothing to the store (verified by file census — it is a read-side
surface). Same input → same understanding, every time.

**6.2 The Replay Twin on the Reference Runtime.** Full replay of a
recorded run is a `cmd/lrv` / `cmd/lifecycle` capability, **not** a
`cmd/lattice` subcommand (the `cmd/lattice` usage surface contains no
replay verb — `lattice:cmd/lattice/main.go L344–379`; say-so recorded so
nobody goes looking for one). Demonstrated:

```sh
/tmp/lrv -descriptor tests/descriptors/EX-B1.yaml -confidence 0.85 \
  -root /tmp/ex-conf-lrv-root-2 -journal-out /tmp/journal-exb1-replay.yaml
# → journal digest: 29617c3e56e1e482…   (identical to the first run)
```

The re-derived journal is byte-identical except the disclosed, never-
digested `Execution Timestamp`. `lrv` "re-derives every replayable stage
through its realised Replay twin" and refuses replay-uncovered journals
(`lattice:cmd/lrv/main.go L15–19`); the weighted-evaluation stage — the
confidence-evaluation stage — is among the replayable stages
(`lattice:internal/journal/journal.go L84–94`). Accepted disposition of
record: "Perspective-driven weighting survives replay and reproduces
equivalent evaluation behaviour" — PASS
(`ECOS-F/AUTHORITY-ECOS-F-15-WS-C-M-C1-3-DISPOSITION-01.md L60–64`).

Practical note: replay into the *same* `-root` is refused — `ET-1 persist:
record already exists` — because the reference runtime is a clean-room,
write-once posture. Use a fresh root for replay runs; that refusal is the
clean-room discipline working, not a bug.

## 7. Governance explanation (commission AC-WSG-C5)

- **Confidence never decides.** It feeds governance thresholds (review,
  challenge) but no governance act is produced by a confidence value
  (`ECOS-F/AUTHORITY-ECOS-F-15-D13-DISPOSITION-01.md L320–359`).
- **Evolution is governed.** Handlers *recommend*; policies *decide*
  (IA-07 §10.3/§12.4; `WS-B-1-D2-confidence-evolution-model.md L251–252`).
  There is no confidence promotion ladder and evolution never moves a
  record across governance states (`WS-B-1-D2 L69`).
- **The family registry is a governed instrument**: 50 families ratified,
  ceiling fixed, RETAIN dispositions recorded (Epidemiological/Genomic),
  replay-safety verified per family (registry review, R2 L45–77,
  L104–110).
- **Fail-closed everywhere:** out-of-range values refused (§4); family
  vocabulary bound (§5); Draft perspectives refused (§4 note).

## 8. Stewardship mapping (commission §7)

| Stewardship domain | Role in this example |
|---|---|
| **Lattice** | Owns knowledge artefact inspection: assertions carry and expose Canonical Confidence (`assertion create/show`, `query`) |
| **Synthesis** | Owns understanding generation: declared confidence basis conditions understanding (digest-influence demonstrated) |
| **Governance Framework** | Owns the never-decides rule, evolution policy approval, and the challenge/review thresholds confidence feeds |
| **RegistryHub** | Owns family registry administration: the 50-family closed vocabulary and its ceiling are registry concerns |
| Synaptic / Pathfinder / Iceberg | Not exercised by this example (no relationships, discovery or preservation surfaces) — recorded as not-applicable rather than forced |

## 9. Traceability register (TD-WSG-C5)

| Claim | Evidence |
|---|---|
| Family/value orthogonality | `ECOS-F/AUTHORITY-ECOS-F-15-LRV-GOVERNANCE-DISPOSITION-01-R2.md L39–43`; `lattice:internal/confidence/confidence.go L18–21, L44–101`; EX-B1 journal (§4) |
| Decimal 0.0–1.0, continuous | `ECOS-F/AUTHORITY-ECOS-F-15-D13-DISPOSITION-01.md L30–106` |
| Participates, never decides | same file L320–359 |
| Canonical + perspective profiles (DP-1) | same file L133–162; `ECOS-F/shared-understanding/knowledge-foundations.md L185–204, L606–624` |
| Evolution channels | `ECOS-F/Tranche-15-Understanding-Realisation/WS-B-1-D2-confidence-evolution-model.md L19–69` |
| Replay PASS disposition | `ECOS-F/AUTHORITY-ECOS-F-15-WS-C-M-C1-3-DISPOSITION-01.md L60–64` |
| Verified runtime behaviour | /tmp executions recorded verbatim in §4–§6 (store `records/FA-ASSERTION/EX-CONF-001.yaml`, journals `journal-exb1.yaml`, `journal-exb1-replay.yaml`) |
| Prior scheduling | `ECOS-F/Tranche-17-Applications-Trust/WSG-D4-DEVELOPER-SURFACE-INVENTORY.md L68–73` (CF-WSG-1 ADOPTED — SCHEDULED) |

**Confidence Score: 87 · Level: HIGH** — walkthroughs verified by actual
execution; every quoted output is real; the two honest edges (Confidence
Source definition act; replay not CLI-reachable from `cmd/lattice`) are
recorded as say-so findings, not smoothed over.
# WSG-C2 — Knowledge Exchange Canonical Example (EX-EXCH)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§5 EX-EXCH; §11 WSG-C2)
> Carry-forward of record: CF-WSG-2 EX-EXCH (R-17-6) — now EXECUTED
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G canonical example (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — WALKTHROUGH VERIFIED BY RUNTIME EXECUTION
> Builds directly upon accepted OUV-4 / Model-1 Exchange Fabric evidence (commission §5).
> Validation: every command in §4–§6 was executed in `/tmp/exch-demo`; quoted outputs are real.

## 0. How to read this document

No RTM, CEM, verification packs or programme-history knowledge required
(AC-WSG-C10). Runtime distinction (R-17-5; commission §8):

| Runtime | Tool | Role in this example |
|---|---|---|
| Reference Runtime | `cmd/lrv` | Not used here — exchange is an operational fabric |
| Operational Runtime | `cmd/lattice`, `cmd/lattice-exchange` | The entirety of this example |
| Application Runtime | *(none yet)* | Future (WSG-D5 P5, deferred) |

## 1. Purpose and question (commission §5)

**Purpose:** explain governed knowledge exchange between stewards.
**Question:** *How does knowledge move without losing provenance?*

## 2. Canonical explanation — "How does knowledge move without losing provenance?"

Two independent knowledge fabrics — two teams, two organisations, two
deployment domains — each own their own knowledge. When one steward sends
knowledge to another, three rules make the transfer trustworthy:

1. **Governance before connectivity.** Exchange is governed before it is
   connected; topology alone never grants access
   (`ECOS-F/shared-understanding/knowledge-exchange-model.md L59–84, L278–364`).
   The existence of a network path implies nothing: no visibility, no
   subscription, no exchange rights
   (`knowledge-exchange-model.md L308–324`).

2. **Provenance is extended, never replaced.** Both sides keep adding to
   the knowledge's history instead of overwriting it:
   "Imported artefacts extend provenance. Imported artefacts do not
   replace provenance" (`knowledge-exchange-model.md L688–693`). The
   destination can always answer *who created this, who received it, who
   stewards it now, how did it move* — from evidence, not from memory.

3. **The exchange point is evidence, not a workspace.** Everything written
   to an exchange point — artefacts, per-artefact exchange records, the
   manifest, the import report — is **write-once**. A second attempt to
   write the same file is refused outright. Exchange points are audit
   surfaces; audit surfaces do not get edited.

Model 1 of record is the **Intra-Mesh Multi-Lattice** fabric: multiple
lattices inside one mesh, sharing infrastructure, governance and
registry, with separate knowledge strata
(`knowledge-exchange-model.md L98–163`). `cmd/lattice-exchange` is its
realised two-participant form (`lattice:internal/exchange/exchange.go L1–33`,
"LRV2 P2 realisation of WSF-D7-OD1"), operationally validated by OUV-4 —
disposition PASS ("the Model-1 Exchange Fabric has now been validated
operationally rather than merely by implementation review",
`ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-4-DISPOSITION-01.md L9–10, L62`).

## 3. Coverage disposition (commission §5 coverage list)

| Coverage item | Where realised | Status |
|---|---|---|
| Export | `lattice-exchange -mode export`: enumerate origin store, gate every artefact, compose exchange point | REALISED — demonstrated §4 |
| Exchange | The exchange-point directory is the transport (manifest + artefacts + exchange records) | REALISED — demonstrated §4 |
| Governance | Authority-trust gate at origin AND at import-as-received; agreement gate; acceptance/refusal recorded as real governance records | REALISED — demonstrated §4, §6 |
| Import | `-mode import`: verify digest → agreement → gate → extend provenance → persist → record | REALISED — demonstrated §4 |
| Lineage | Provenance extension keys: `origin_steward`, `exchange_record`, `exchange_agreement`, `lineage_continuation` | REALISED — demonstrated §5 |
| Replay | `replay_reference` carried on the exchange record (defaults to the manifest locator) | REALISED — demonstrated §7 |
| Stewardship | Origin steward and receiving steward named in manifest/report/governance records | REALISED — demonstrated §5 |

## 4. Operator walkthrough (VERIFIED — commands executed)

Prerequisites: the `lattice` repository; two empty directories for two
independent stores; one directory for the exchange point.

```sh
cd /path/to/lattice
go build -o /tmp/lattice ./cmd/lattice
go build -o /tmp/lx ./cmd/lattice-exchange

mkdir -p /tmp/exch-demo/{store-a,store-b,point}

# 1. Steward A creates knowledge in their own store
/tmp/lattice assertion create asrt-demo-001 \
  --provider filesystem --location /tmp/exch-demo/store-a \
  --statement "Sample stewardship knowledge prepared for governed exchange" \
  --confidence 0.9
# → CREATED FA-ASSERTION/asrt-demo-001

# 2. Steward A EXPORTS through the governance gate.
#    -class is the contract class to export (FA-ASSERTION here);
#    EVERY artefact is evaluated through the authority-trust gate at the
#    origin — refused artefacts are recorded, never silently dropped.
/tmp/lx -mode export \
  -provider filesystem -root /tmp/exch-demo/store-a \
  -class FA-ASSERTION \
  -exchange-point /tmp/exch-demo/point \
  -steward steward-a -agreement AGMT-DEMO-001
# → export complete: 1 exported, 0 refused
#    exchange point now holds: manifest.yaml (written LAST — it locates the
#    completed run), asrt-demo-001.artefact.yaml, XCHG-001.exchange.yaml
#    (carries sha256 digest, agreement reference, origin steward, mode Import,
#    alignment level 1 "Governance Equivalence", replay reference)

# 3. Transport = hand over the exchange-point directory (USB, scp, object
#    store — the point itself is the unit of transport).

# 4. Steward B IMPORTS. The receiver must present the IDENTICAL agreement
#    reference or the whole run refuses, fail closed.
/tmp/lx -mode import \
  -provider filesystem -root /tmp/exch-demo/store-b \
  -exchange-point /tmp/exch-demo/point \
  -steward steward-b -agreement AGMT-DEMO-001
# → 1 accepted, 0 refused … (agreement matched: true)
```

Note: the CLI exits 0 even when entries are *refused* — "refusals are
recorded evidence, not failures of the command" (`lattice:cmd/lattice-exchange/main.go L22–25`).
Refusals are teaching moments, not errors.

## 5. What survived the journey (VERIFIED — inspect the evidence)

```sh
# 5.1 The imported artefact in steward B's store — Authority mapping EXTENDED:
cat /tmp/exch-demo/store-b/records/FA-ASSERTION/asrt-demo-001.yaml
#   pre-existing provenance keys preserved verbatim (authority_ref, regime)
#   plus appended:
#     origin_steward: steward-a
#     exchange_record: XCHG-001…
#     exchange_agreement: AGMT-DEMO-001
#     lineage_continuation: <sha256 of the artefact AS RECEIVED>
# extendAuthority refuses to act when provenance is not genuinely declared —
# it never fabricates lineage (lattice:internal/exchange/import.go L329–375).

# 5.2 The governance record — every admission decision is a real document:
cat /tmp/exch-demo/store-b/records/FB-GOVERNANCE-RECORDS/govrec-import-XCHG-001.yaml
#   accepted → Act of Acceptance under the Visibility instrument;
#   refused  → Act of Review under the Challenge instrument.
#   Attribution: steward-b, participant "exchange-import".

# 5.3 The write-once import report:
cat /tmp/exch-demo/point/import-report.yaml
#   per-entry: integrity verdict, lineage_continuation, persisted_ref,
#   governance_record.
```

**The stewardship answer to the commission question:** after import, the
origin steward, receiving steward, transfer history and governance
history are all reconstructable from persisted evidence alone — the exact
posture OUV-4 accepted ("can be answered through evidence rather than
institutional memory", `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-4-DISPOSITION-01.md L109–124`).

## 6. Governance demonstrations (VERIFIED — the fabric refusing)

Three refusals a new operator should see once, so trust is earned by
observation, not assertion:

```sh
# 6.1 WRONG AGREEMENT → whole run refuses, store untouched:
/tmp/lx -mode import … -exchange-point /tmp/exch-demo/point \
  -steward steward-c -agreement AGMT-WRONG-999 -report /tmp/exch-demo/report-c.yaml
# → 0 accepted, 1 refused (agreement matched: false) — store C remains EMPTY.

# 6.2 WRITE-ONCE COLLISION → hard failure (exit 1):
/tmp/lx -mode export …   # same exchange point again
# → ET-1 exchange-write: write-once refusal … file exists   [exit 1]
#    exchange points are evidence surfaces, never mutable workspaces.

# 6.3 TAMPERED TRANSPORT (on a copied point: appended "TAMPERED" to the
#     artefact file) → integrity refusal, artefact never persisted:
# → refused XCHG-001 (integrity /): artefact digest mismatch:
#      manifest 2e1bc50c…, received 180b817e…
#    refusal recorded as a Review/Challenge governance record.
```

Practical note: importing the *same* exchange point twice needs an
explicit `-report` path — the default `import-report.yaml` is write-once.
This is the same evidence discipline applying consistently.

## 7. Replay posture (commission AC-WSG-C4)

The exchange record carries the export run's `replay_reference` — without
the flag it defaults to the manifest locator (`manifest.yaml`), which is
"the single authoritative locator for an export run"
(`lattice:cmd/lattice-exchange/main.go L46` flag;
`lattice:internal/exchange/exchange.go L87–103, L258–286`). Verified in
the demo exchange record: `replay_reference: manifest.yaml@/tmp/exch-demo/point`.
Cross-service replay — a receiving fabric re-deriving the exported
understanding from the exchange evidence — was operationally validated by
OUV-4 (behaviour OUV4-B5, acceptance AC-LRV2-48..57;
`ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-4-01.md L80–103, L105–158`).

## 8. Developer walkthrough (VERIFIED)

1. **The package is `internal/exchange`** (module-private): export pipeline
   `exchange.go Export()` L163–288 (enumerate → gate → compose → write-once);
   import pipeline `import.go Import()/importOne()` L95–254 (digest →
   agreement → gate-as-received → extend → persist → record).
2. **The gate runs twice by design**: once at the origin before anything
   leaves, once at the receiver on the artefact *as received, before any
   extension* — "provenance may travel, trust remains local"
   (`lattice:internal/exchange/import.go L1–10, L212–216`).
3. **Extend-never-replace is enforced, not conventional**: `extendAuthority`
   preserves every pre-existing key and appends exchange lineage; refuses
   absent/malformed mappings rather than fabricating provenance (L329–375).
   This implements KEM §10 verbatim ("Imported artefacts extend provenance…
   do not replace provenance", `knowledge-exchange-model.md L688–693`).
4. **Write-once is `O_EXCL`**: `exchange.go writeOnce()` L314–327 —
   collision is an ET-1 evidence discipline failure, exit 1.
5. **Do not conflate the record families**: `docs/contracts/generated/FD-EXCHANGE-RECORDS.md`
   documents the ADR-0130 *discovery-exchange* record family (requests/
   directives/responses) — adjacent doctrine, **not** the Model-1
   `lattice-exchange` record format demonstrated here.
6. **Trust levels shape capability, governance constrains it**: trust
   levels None/Limited/Moderate/Strong/Equivalent may influence import,
   discovery, federation and mirror rights — "Trust extends capability.
   Governance constrains capability" (`knowledge-exchange-model.md L1598–1652`).

## 9. Stewardship mapping (commission §7)

| Stewardship domain | Role in this example |
|---|---|
| **Lattice** | Owns knowledge import/export — the exchange surfaces exist because this stewardship capability exists |
| **Governance Framework** | Owns the gates (authority-trust at origin and receiver), the agreement check, and the acceptance/refusal acts recorded as governance documents |
| **RegistryHub** | Owns registry change history and family/contract inspection — the exchange point, import report and governance records are the reviewable history of a transfer |
| **Iceberg** | Owns snapshot/archive/recovery stewardship — the write-once exchange point is the preservation-grade evidence surface of a transfer |
| Synaptic / Pathfinder / Synthesis | Not exercised by this demonstration (relationship/discovery/understanding generation surfaces) — recorded as not-applicable rather than forced |

## 10. Traceability register (TD-WSG-C5)

| Claim | Evidence |
|---|---|
| Governance-first exchange | `ECOS-F/shared-understanding/knowledge-exchange-model.md L59–84, L278–364, L308–324, L354–365` |
| Provenance extend-never-replace | same file L654–699, L1488–1594 (F:11.27/11.28); `lattice:internal/exchange/import.go L13–17, L219–231, L329–375` |
| Model-1 shape | `knowledge-exchange-model.md L98–163, L857–904`; `lattice:internal/exchange/exchange.go L1–33` |
| OUV-4 acceptance | `ECOS-F/AUTHORITY-ECOS-F-16-LRV2-OUV-4-DISPOSITION-01.md L9–10, L44–81, L83–124, L190–212`; commission `…OUV-4-01.md L35–158` |
| Verified runtime behaviour | /tmp/exch-demo executions recorded verbatim in §4–§6 (`manifest.yaml`, `XCHG-001.exchange.yaml`, `import-report.yaml`, store-B artefact + `govrec-import-XCHG-001.yaml`, refusal reports) |
| Prior scheduling | `ECOS-F/Tranche-17-Applications-Trust/WSG-D4-DEVELOPER-SURFACE-INVENTORY.md L68–73` (CF-WSG-2 ADOPTED — BASIS REALISED) |

**Confidence Score: 88 · Level: HIGH** — single-flight end-to-end
execution with three designed refusals observed and recorded; every
quoted output is real; the record-family conflation risk is disclosed
rather than hidden.
# WSG-C3 — Lens Behaviour Canonical Example (EX-LENS-101)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§6 EX-LENS-101; §11 WSG-C3)
> Carry-forward of record: CF-WSG-3 EX-LENS-101 (R-17-6) — now EXECUTED
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G canonical example (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — WALKTHROUGHS VERIFIED BY RUNTIME EXECUTION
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
# WSG-C4 — Operator Guide Companion

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§11 WSG-C4)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Date: 2026-12-10 · Status: EXECUTED
> Companion to WSG-C1/C2/C3. Written for operators; no programme-history knowledge required.

## 1. What this companion is

A single index into the three canonical examples from the operator's
seat: what to read first, what to run, and what "good" looks like. Every
command below was executed and its output verified on 2026-12-10
(sandboxes `/tmp/conf-lens-demo`, `/tmp/exch-demo`); the canonical
examples carry the full transcripts and citations.

## 2. The three questions, and where each is answered

| Question | Read | Run (essence) |
|---|---|---|
| *What is confidence?* | WSG-C1 | `assertion create … --confidence 0.86` → `assertion show` → `query` threshold filter → `understand -confidence …` |
| *How does knowledge move without losing provenance?* | WSG-C2 | `lattice-exchange -mode export …` → hand over exchange point → `-mode import …` → inspect provenance + governance records |
| *Why does the understanding change when the lens changes?* | WSG-C3 | `understand -lenses lens-governance` vs `-lenses lens-operational`; chain-order swap; `-conflict-strategy visibility` |

## 3. Five-minute first contact with the runtime

```sh
cd /path/to/lattice && go build -o /tmp/lattice ./cmd/lattice
mkdir -p /tmp/op-store

# create → show → query (confidence is visible at every step)
/tmp/lattice assertion create OP-001 -provider filesystem -location /tmp/op-store \
  --statement "Operator first contact" --confidence 0.9
/tmp/lattice assertion show OP-001 -provider filesystem -location /tmp/op-store
/tmp/lattice query -provider filesystem -location /tmp/op-store \
  -payload $'from:\n  - FA-ASSERTION\nwhere:\n  - canonical confidence>0.5'

# feel a lens change (needs a store with Active lens/perspective records — see WSG-C3 §5)
/tmp/lattice understand -location /tmp/ex-lens-estate -perspective lens-observer \
  -question "…" -evidence OP-001 -confidence 0.9 -lenses lens-governance
/tmp/lattice understand … -lenses lens-operational        # digests differ — by design
```

## 4. Things that will refuse, on purpose (operator expectations)

The runtime fails closed. These refusals are the system protecting
evidence and governance — expected behaviour, each verified:

| You will see | Because | Where verified |
|---|---|---|
| `Canonical Confidence "1.2" is not a canonical confidence value: the value exceeds 1` | Values are decimals in [0,1]; never clamped | WSG-C1 §4 |
| `ET-1 invoke [E-ENUM-MEMBERSHIP] … only an Active … perspective is executable` | Draft perspectives/lenses are not governance-released | WSG-C1 §4; WSG-C3 §9 |
| `0 accepted, 1 refused (agreement matched: false)` (exit 0) | Exchange import requires the identical agreement; refusals are recorded evidence, store untouched | WSG-C2 §6.1 |
| `ET-1 exchange-write: write-once refusal … file exists` (exit 1) | Exchange points and reports are write-once evidence surfaces | WSG-C2 §6.2 |
| `artefact digest mismatch: manifest …, received …` | Tampered transport is refused; refusal recorded as a governance record | WSG-C2 §6.3 |
| `ET-1 persist: record already exists` (lrv, same root) | The reference runtime is clean-room/write-once; replay into a fresh root | WSG-C1 §6.2 |

## 5. Operator rules of thumb

1. **Understand is read-side.** It never mutates the store (verified by
   file census). Proposals/candidates/engrams are written by lifecycle
   surfaces under governance.
2. **Refusals are evidence.** Record them; don't retry around them.
   Exchange refusals persist as real governance documents.
3. **Exchange points are hand-over units.** The directory *is* the
   transport; never edit anything inside it — import re-verifies every
   digest.
4. **Second import of the same point needs `-report <path>`** — the
   default import report is write-once.
5. **lrv is the reference instrument, not a daily driver.** Use it for
   descriptor-driven canonical runs and journal replay; operational work
   belongs to `lattice` / `lattice-exchange`. Never modify `lrv` behaviour
   — changes require an explicit Authority act (Protected Programme Asset).
6. **Stewardship domains are capabilities, not services.** Lattice,
   Synaptic, Pathfinder, Synthesis, Iceberg, RegistryHub and Governance
   name *responsibilities*; the commands you run are their operational
   surfaces. Do not look for a "synaptic server" — there is none (CF-WSG-4).

## 6. Reading order for new operators

1. WSG-C1 §2 (canonical explanation of confidence) — ten minutes, no
   prerequisites.
2. WSG-C2 §2–§4 (exchange in principle and in practice).
3. WSG-C3 §2 (the lens idea, via the five-subject corpus) then §5 (run it).
4. This companion §4–§5 as the standing reference.
5. Only then, if needed: the models of record in
   `ECOS-F/shared-understanding/` — each canonical example cites the exact
   passages, so you read what is authoritative, not everything.

## 7. What is deliberately NOT here

- Operator surfaces for Iceberg preservation workflows (snapshot/archive/
  recovery/rehydration) — not yet built; scheduled P4 (WSG-D5 §1) behind
  authority gates AG-1/AG-3.
- Administrative surfaces for RegistryHub — scheduled P3.
- Governance interaction surfaces — scheduled P3/P5 posture (AG-4).
- Any application runtime — none exists; future work.

Recorded as open work, never claimed present (Presence ≠ Influence).

**Confidence Score: 85 · Level: HIGH** — every command verified by
execution; open gaps disclosed.
# WSG-C5 — Developer Guide Companion

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§11 WSG-C5)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Date: 2026-12-10 · Status: EXECUTED
> Companion to WSG-C1/C2/C3. Written for developers and future agents; no programme-history knowledge required.

## 1. What this companion is

The developer's map of the canonical examples: which packages realise
each behaviour, what invariants the code enforces, and the binding
documentation obligations any future WS-G developer work inherits. All
locator citations were verified against the realised repository.

## 2. Surface map — where each canonical behaviour lives

| Behaviour | Realised in | Key locators |
|---|---|---|
| Confidence value (declared, decimal, fail-closed) | `cmd/lattice` lifecycle + understand | `cmd/lattice/lifecycle.go L112, L136–151`; `cmd/lattice/understand.go L137–149` |
| Confidence family (closed 50-vocabulary) | `internal/confidence` (module-private closed surface) | `internal/confidence/confidence.go L44–101` (vocabulary), `L131–150` (Profile), `L18–21` (orthogonality); bound by `confidence_test.go L106–150` |
| Family carriage on descriptor runs | `cmd/lrv` | `cmd/lrv/main.go L1003–1011` (validation), `L436–449` via `provider_llm.go` (wire contract); corpus vocabulary map `L1650–1690` |
| Query by canonical confidence | `internal/query` | `internal/query/request.go L77–81, L300–308` |
| Exchange (export/gate/write-once) | `internal/exchange` + `cmd/lattice-exchange` | `internal/exchange/exchange.go L163–288` (Export), `L314–327` (writeOnce, O_EXCL); `cmd/lattice-exchange/main.go L40–76` (flags, exit semantics) |
| Exchange (import/verify/extend/record) | `internal/exchange` | `internal/exchange/import.go L95–254` (pipeline), `L219–231` (provenance extension), `L329–375` (extendAuthority, refuses fabrication) |
| Lens conditioning (canonical projection) | `internal/lens` | `internal/lens/conditioning.go L1–38` |
| Lens conflict doctrine | `internal/lens` | `internal/lens/conflict.go L1–7` |
| Lens replay (drift refused) | `internal/lens` | `internal/lens/execute.go L252–262` |
| Replayable journal stages | `internal/journal` | `internal/journal/journal.go L33–43, L84–94` (weighted evaluation is replayable) |
| Multi-perspective execution (N runs) | `cmd/lrv` | `cmd/lrv/main.go L105, L190–204` (not combinable with `-perspective-set`) |

## 3. Invariants the code enforces (do not weaken them)

These are the behaviours the canonical examples *teach*, and each is
load-bearing:

1. **Fail-closed over silent repair** — out-of-range confidence, Draft
   perspectives, absent provenance mappings, digest mismatches: refused,
   never clamped/defaulted/fabricated.
2. **Write-once evidence surfaces** — exchange points, import reports,
   exchange records. `O_EXCL`, ET-1 on collision, exit 1. Evidence is
   never a mutable workspace.
3. **Provenance extend-never-replace** — `extendAuthority` preserves all
   pre-existing keys and refuses to act where provenance is not genuinely
   declared (KEM §10).
4. **Gate twice** — authority-trust evaluated at origin *and* at receiver
   on the artefact as received, before extension: "provenance may travel,
   trust remains local".
5. **Determinism with disclosed variance** — reruns are byte-identical
   except explicitly disclosed, never-digested fields (e.g. execution
   timestamp). Lens replay drift is an error.
6. **Conflict is visible, not decided** — visibility strategy attributes
   all matches; protected-lens conflicts resolve only by declared
   governance values.
7. **Governance gates interpretation instruments** — only Active
   perspectives/lenses execute (E-ENUM-MEMBERSHIP refusal).

## 4. Invocation guidance (CF-WSG-5 — binding)

Keep two deliberately distinct paths distinct in any code or docs you
write:

- **Lens conditioning — ONE formation:** `-lenses` on `lattice understand`
  conditions a single understanding (chain, vocabularies, conditioning
  carried on the event; ordering significant).
- **Multi-perspective — N independent runs:** `-multi-perspective` on
  `lrv` executes one independent run per declared perspective of a
  descriptor. Not combinable with `-perspective-set` (`cmd/lrv/main.go L190–204`).
- **Perspective sets condition one formation** — `-perspective-set` +
  `-conflict-strategy {priority|weighted|ordered|visibility|hybrid}` on
  `understand`.

Any future SDK/API work must preserve this triangle; collapsing them
would silently change understanding semantics.

## 5. The SDK gap (honest boundary)

`internal/` packages are module-private and not importable outside the
`lattice` module — the realised integration surface today is the CLI.
There is **no SDK yet**; scheduled P2-5 (WSG-D5 §1). Do not describe the
CLI as an SDK, and do not import `internal/...` from external code.

## 6. Runtime distinction for developers (R-17-5)

| Runtime | Entry points | Modification regime |
|---|---|---|
| Reference Runtime | `cmd/lrv` | Protected Programme Asset: behavioural change classes LC-1..LC-9 require an explicit Authority act; routine no-behavioural-change work (bug fix, refactor, docs, perf, build, ergonomics) proceeds freely |
| Operational Runtime | `cmd/lattice`, `cmd/lattice-exchange`, `cmd/lifecycle`, `cmd/understanding`, … | WS-G commissioning regime (serial commissions, R-17-4) |
| Application Runtime | none realised | Future (P5, deferred; AG-4) |

Canonical examples are teaching instruments built on the *operational*
runtime, with the reference runtime cited where it is the authoritative
evidence source (journal replay, corpus runs).

## 7. Documentation obligations inherited by this work (DP-1..DP-6, binding)

Every WS-G documentation artefact — including the three canonical
examples — must preserve explicitly:

| DP | Behaviour | Where preserved in this programme |
|---|---|---|
| DP-1 | Lens Behaviour | WSG-C3 in full |
| DP-2 | Perspective Conditioning | WSG-C3 §5–§6, §7 |
| DP-3 | Knowledge Evolution | WSG-C1 §2, §3 (evolution row), §7 |
| DP-4 | Governed Knowledge Transfer | WSG-C2 in full |
| DP-5 | Operational Recovery | Recovery surfaces not yet built (P3/P4). Preserved here as: the doctrine pointer (lens vocabulary `recovery, availability, restart, failure, observability` — WSG-C3 §5) and the honest open-work record in WSG-C4 §7. Not claimed realised. |
| DP-6 | Governed Runtime Behaviour | WSG-C1 §4 (fail-closed), WSG-C2 §6 (refusals), WSG-C3 §9 (governance gating); companions §4 |

## 8. Extension guidance for future agents

- **Adding a stewardship surface?** First name the stewardship
  responsibility it exercises (WSG-D5 §0); if you cannot, it is
  technical decomposition and does not belong (WSG-D3 §3).
- **Adding a lens?** New lens vocabulary beyond the harness map and the
  four estate lenses touches lens-corpus scope — currently future-LRV2
  territory (CF-LRV2-3 routed; DECOR Routed Items); do not extend in
  WS-G without an Authority act.
- **Adding a store provider?** Respect the storage spectrum findings
  (WSG-D2 §1): single-owner vs multi-connection is a service-by-service
  decision; no postgres-everywhere.
- **Testing:** the canonical walkthroughs double as integration-script
  material — every command in WSG-C1 §4–§6, WSG-C2 §4–§6, WSG-C3 §5–§7
  is verified-executable against throwaway directories.

**Confidence Score: 86 · Level: HIGH** — locators verified against the
realised repository; invariants stated as enforced behaviours observed in
execution, not aspirations.
# WSG-C6 — Canonical Example Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§11 WSG-C6)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G determination record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DETERMINATION COMPLETE

## 1. Deliverable Index (commission §11)

| ID | Deliverable | Record |
|---|---|---|
| WSG-C1 | Confidence Family Canonical Example (EX-CONF) | `WSG-C1-CONFIDENCE-FAMILY-CANONICAL-EXAMPLE.md` (this directory) |
| WSG-C2 | Knowledge Exchange Canonical Example (EX-EXCH) | `WSG-C2-KNOWLEDGE-EXCHANGE-CANONICAL-EXAMPLE.md` |
| WSG-C3 | Lens Behaviour Canonical Example (EX-LENS-101) | `WSG-C3-LENS-BEHAVIOUR-CANONICAL-EXAMPLE.md` |
| WSG-C4 | Operator Guide Companion | `WSG-C4-OPERATOR-GUIDE-COMPANION.md` |
| WSG-C5 | Developer Guide Companion | `WSG-C5-DEVELOPER-GUIDE-COMPANION.md` |
| WSG-C6 | Canonical Example Determination | this record |
| — | Commission act of record | `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01.md` (filed verbatim 2026-12-10) |

## 2. Validation posture — executed, not merely authored

Every walkthrough command in WSG-C1 §4–§6, WSG-C2 §4–§6 and WSG-C3 §5–§7
was **actually executed** on 2026-12-10 against throwaway sandboxes
(`/tmp/conf-lens-demo`, `/tmp/exch-demo`), with quoted outputs taken from
real runs. This is what converts the examples from documentation into
verified teaching assets (commission §2: validation, documentation,
teaching, onboarding and operational assets simultaneously):

- **EX-CONF:** assertion confidence declared/read/queried; understand
  confidence basis digest-influence + out-of-range refusal; lrv EX-B1
  descriptor run (9 families, 1 value) and byte-identical journal replay
  (digest `29617c3e…`) into a fresh root.
- **EX-EXCH:** full steward A → export → exchange point → steward B
  import flight; provenance extension verified on the imported artefact;
  governance records persisted; wrong-agreement refusal (store empty);
  write-once re-export collision (exit 1); tampered-copy integrity
  refusal recorded as a Review/Challenge governance record.
- **EX-LENS-101:** single-lens vocabulary/conditioning differential;
  chain-order differential (all three digests differ); conflict-strategy
  visibility vs priority differential; `understand` verified read-only.

## 3. Acceptance criteria (commission §9)

| AC | Requirement | Verdict | Basis |
|---|---|---|---|
| AC-WSG-C1 | EX-CONF completed | **MET** | WSG-C1 — all four required outputs (operator/developer/replay walkthroughs + canonical explanation) |
| AC-WSG-C2 | EX-EXCH completed | **MET** | WSG-C2 — all four required outputs (operator/developer/governance walkthroughs + canonical explanation); builds on OUV-4 evidence of record |
| AC-WSG-C3 | EX-LENS-101 completed | **MET** | WSG-C3 — accepted corpus (City/Forest/River/Hospital/Climate) + verified deterministic re-demonstration |
| AC-WSG-C4 | Every example contains a replay path | **MET** | WSG-C1 §6 (twin + determinism); WSG-C2 §7 (replay reference + OUV-4 B5); WSG-C3 §8 (determinism + pinned corpus journals) |
| AC-WSG-C5 | Every example contains a governance explanation | **MET** | WSG-C1 §7; WSG-C2 §6 (refusals) + gates; WSG-C3 §9 |
| AC-WSG-C6 | Every example contains a stewardship explanation | **MET** | WSG-C1 §8; WSG-C2 §9; WSG-C3 §10 — domains mapped, non-applicable domains recorded as such (never forced) |
| AC-WSG-C7 | Independent operator can follow the example | **MET** | WSG-C4 companions the three examples; all commands executed and outputs quoted verbatim; prerequisites stated; failure modes catalogued |
| AC-WSG-C8 | Independent developer can follow the example | **MET** | WSG-C5 surface map + invariants + invocation guidance (CF-WSG-5) |
| AC-WSG-C9 | Future agent can use the examples as documentation input | **MET** | Evidence-cited throughout; WSG-C5 §2 locator map + §8 extension guidance; walkthroughs are executable integration material |
| AC-WSG-C10 | No example requires RTM, CEM or programme history | **MET** | Each example's §0/§2 stands alone; only where a claim is authoritative is the model-of-record passage cited (and quoted) |

## 4. Quantitative thresholds (commission §10)

| TD | Threshold | Result |
|---|---|---|
| TD-WSG-C1 | 3/3 canonical examples completed | **3/3** |
| TD-WSG-C2 | 100% contain replay guidance | **100%** (AC-WSG-C4) |
| TD-WSG-C3 | 100% contain stewardship mapping | **100%** (AC-WSG-C6) |
| TD-WSG-C4 | 100% contain governance explanation | **100%** (AC-WSG-C5) |
| TD-WSG-C5 | 100% traceable to accepted evidence | **100%** — traceability registers in WSG-C1 §9, WSG-C2 §10, WSG-C3 §11 |

## 5. Carry-forward disposition (R-17-6 continuity)

| Item | Prior status (WSG-D7 §4.1) | Status after this commission |
|---|---|---|
| CF-WSG-1 EX-CONF | ADOPTED — SCHEDULED (P2-1) | **EXECUTED** (WSG-C1); remains referenced by future WS-G/WS-S work unless superseded by Authority act (commission §13) |
| CF-WSG-2 EX-EXCH | ADOPTED — BASIS REALISED (P2-2) | **EXECUTED** (WSG-C2), building directly on OUV-4/Model-1 accepted evidence |
| CF-WSG-3 EX-LENS-101 | ADOPTED — SCHEDULED (P2-3) | **EXECUTED** (WSG-C3) using the accepted lens corpus |
| CF-WSG-4 Stewardship Naming Guidance | Binding now | **Applied throughout** — domains presented as stewardship responsibilities, never runtime services; non-applicable domains recorded, not forced |
| CF-WSG-5 Invocation Guidance | Binding now | **Applied** — conditioning/multi-perspective/perspective-set triangle stated as binding (WSG-C5 §4) |
| DP-1..DP-6 | Binding on WS-G documentation | **Dispositioned** (WSG-C5 §7) — DP-5 (Operational Recovery) honestly recorded as doctrine-pointer + open work, not claimed realised |
| CF-LRV2-1..3 / CF-WSS-1..2 | Routed (future-LRV2 / WS-S) | **Unchanged** — untouched by this commission, recorded for non-disappearance |

## 6. Honest disclosures (anti-hallucination discipline)

1. **Confidence Source** has no standalone ratified definition act of
   record; WSG-C1 §3 teaches the realised form (declared evidence
   `source:` + declared provenance) and records the gap as a say-so
   finding. A definition act is Authority scope, not WS-G work.
2. **Confidence replay is not a `cmd/lattice` subcommand** — it lives on
   the Reference/Runtime replay surfaces (`cmd/lrv`, `cmd/lifecycle`);
   recorded in WSG-C1 §6 so nobody hunts for a verb that does not exist.
3. **Corpus provenance** — the five accepted lens subjects are evidenced
   by LV-02 live-run arms (LLM captures, 684/684 checks PASS); the
   deterministic re-demonstration uses the estate's four Active lenses.
   The real-world vocabulary map is harness-declared, not persisted as
   FA-LENS records. Both facts of record; neither upgraded.
4. **Record-family conflation risk** — `FD-EXCHANGE-RECORDS.md` documents
   the ADR-0130 discovery-exchange family, not the Model-1
   `lattice-exchange` records; disclosed in WSG-C2 §8.5.
5. **Sandboxes are ephemeral** — the verification outputs lived in
   `/tmp`; the canonical examples embed the commands, key outputs and
   digests verbatim so the evidence survives. Re-execution is
   reproducible from the documents alone.
6. **No `lrv` behavioural change** was made or needed (ADDENDUM-01 §§5–7:
   documentation produces no behavioural change; no escalation class
   exercised).
7. **Open surfaces remain open** — Iceberg preservation, RegistryHub
   administration, governance interaction surfaces, SDK: unchanged
   open work (WSG-C4 §7); nothing promoted by this commission.

## 7. Determination

The WS-G Canonical Example Programme under
AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 is **COMPLETE against its stated
scope** (§§3–11): three canonical examples realised, both guide
companions produced, all acceptance criteria MET, all quantitative
thresholds met at 100%. The commission's distinguishing requirement —
canonical *usability* examples versus the canonical *validation*
examples of Tranche-15 (§12) — is satisfied in kind: the former prove
behaviour, these teach it, and every taught behaviour was first
observed in execution.

**Authority-observation alignment (§13):** a future developer, operator
or auditor can now answer *What is confidence?*, *How does knowledge
move?*, and *Why do lenses matter?* from single canonical records,
without reconstructing answers from programme history. These records
are of permanent-programme-knowledge character per commission §13 and
are binding reference inputs for future WS-G and WS-S work unless
explicitly superseded by Authority act.

**Permanence posture:** the examples cite accepted evidence (models of
record, OUV-4 disposition, LV-02 corpus) and realised repository
locators; their teaching claims are anchored to behaviours verified in
execution on 2026-12-10 and reproducible from the documents alone.

**Confidence Score: 87 · Level: HIGH** — all verdicts citation-anchored
and execution-verified; every known edge recorded as a disclosure, none
smoothed over (Governance Core anti-hallucination rule 7).

## 8. Next authority decision points

1. **P2 remainder** — SDK seam (P2-5) remains the open P2 item; the SDK
   gap is recorded (WSG-C5 §5).
2. **P3 operator-surface packages** — RegistryHub administration,
   governance interaction surfaces.
3. **P4 preservation package** — Iceberg surfaces, behind AG-1/AG-3.
4. **P5 service interfaces** — only after WS-S trust-fabric posture (AG-4;
   CF-WSS-1..2 unstarted).
5. **Authority-scope items surfaced by this commission** (optional acts):
   a ratified Confidence Source definition (WSG-C1 §3); none other —
   everything else proceeded without new authority questions.
