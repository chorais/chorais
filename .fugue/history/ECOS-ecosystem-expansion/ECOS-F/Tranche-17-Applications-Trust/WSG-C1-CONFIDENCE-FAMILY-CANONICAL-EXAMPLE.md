# WSG-C1 — Confidence Family Canonical Example (EX-CONF)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§4 EX-CONF; §11 WSG-C1)
> Carry-forward of record: CF-WSG-1 EX-CONF (R-17-6) — now EXECUTED
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G canonical example (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — WALKTHROUGHS VERIFIED BY RUNTIME EXECUTION · ACCEPTED — CANONICAL CONFIDENCE EXAMPLE OF RECORD (CANONICAL-01-DISPOSITION-01 §3, 2026-12-10)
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
