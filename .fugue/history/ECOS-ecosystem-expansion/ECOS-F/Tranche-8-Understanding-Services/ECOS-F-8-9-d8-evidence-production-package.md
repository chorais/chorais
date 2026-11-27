# ECOS-F:8:9 D-8 — Evidence Production Package

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity
> (AUTHORITY-ECOS-F-8-9-COMMISSION-01 §5 D-8; UUC-2 → REAL-2 and
> UUC-3 → REAL-3 evidence rows; acceptance criterion **AC-8-9-10**).
> Date: 2026-11-27.
> Status: **IMPLEMENTED — E-1..E-5 AND EB-1..EB-8 PRODUCED AT BEHAVIOURAL
> DEMONSTRATION GRADE; REPRODUCIBILITY VERIFIED.**
>
> **IMPLEMENTATION record** — the first code-writing work unit of
> ECOS-F:8; it supersedes the zero-code posture of :8:2–:8:7, which was
> correct for those specification/integration commissions. The accepted
> evidence corpora are consumed closed and governing, unchanged
> (ECOS-F:8:5 D-7 E-1..E-5 replay half; ECOS-F:8:6 D-7 EB-1..EB-8 Engram
> half; DP-5-5-a..e and DP-6-5 consumed as adopted). Register stays
> **Revision 14** (additive in-14 only); no ADR or D-CON register edit;
> Authority stays Text; no trust persistence — evidence carries no
> verdict, no grant, no interpretation, no acceptance decision. **B-1..B-5
> are the sole canonical boundary identifiers** per
> AUTHORITY-RC-8-6-1-DISPOSITION-01 (DP-6-5 rows are source mappings into
> the canonical model). Fail-closed throughout; no authority-granting
> semantics.

## 1. What was realised

The behavioural evidence production capability (REAL-2) and the
certified-grade repeatable evidence generation machinery (REAL-3), in
`lattice/internal/understanding/evidence.go` and the demonstration CLI
`cmd/understanding/main.go`. The package header states the governing
corpora and the discipline (evidence.go L10–18): every evidence item must
be producible through executable behaviour; "Evidence is not trust, not
governance and not a record: evidence, if persisted, enters through
admission itself (IP-5), and evidence production persists nothing
(denials and observations persist nothing)."

## 2. Package mechanics (deterministic)

| Element | Realisation | Locator |
|---|---|---|
| `EvidenceItem` | one behavioural evidence element: corpus ID, obligation witnessed (`Element`, `Witnesses`), deterministic observation payload | `evidence.go` L23–28 |
| `EvidencePackage` | ordered, deterministic evidence package; rendering deterministic for the same run inputs (AC-8-9-10) | `evidence.go` L34–36 |
| `Render` | canonical YAML via `yaml.Marshal` (map keys sorted; deterministic run over run) | `evidence.go` L39–45 |
| `Add` | ordered append — corpus order is construction order, not map order | `evidence.go` L48–50 |

## 3. Replay-half evidence (E-1..E-5; ECOS-F:8:5 D-7, consumed unchanged)

| Builder | Observes | Fail-closed preconditions | Locator |
|---|---|---|---|
| `ReplayEvidenceE1` — deterministic replay demonstration (INV-8-22; DP-5-5-a) | digest-matched replay: carried vs recomputed canonical production digest, phases P-1..P-4, canonical-digest equivalence over the digest-input surface | a divergent run produces **no valid evidence** — refusal typed FM-2 | `evidence.go` L56–73 |
| `ResolutionEvidenceE2` — resolution-bearing trace corpus (INV-8-20; DP-5-5-b) | resolution traces exercised at the **pinned revision 14** through the Registry Seam, RG-1, regime and resolved class per trace; `outcome_persisted: false` throughout — evidence-of-exercise, nothing persisted | requires ≥1 trace, else ET-1 | `evidence.go` L79–104; `ResolutionTrace` L108–113 |
| `TrustEvidenceE3` — trust-at-replay-use-point corpus (INV-8-25/8-26/8-27; DP-5-5-c) | trust evaluated at the replay use point, verdict discarded at post-use, **zero trust state across the run**, verdicts never replayed (RP-6) | requires ≥1 use point; a surviving verdict is FM-4 | `evidence.go` L120–139 |
| `FailureEvidenceE4` — failure-path evidence (INV-8-23; DP-5-5-d) | the typed fail-closed paths as `FailurePathObservation`s, each `fail_closed: true`, `nothing_persisted: true`, `condition_not_record: true` | requires ≥1 observation, else ET-1 | `evidence.go` L145–167; `FailurePathObservation` L170–173 |
| `ProviderEvidenceE5` — provider-independence evidence (INV-8-24; M6-9 continuity; DP-5-5-e) | per-provider ride digests, compared in sorted key order; identical digests across provider rides evidence independence | requires ≥2 provider rides, else ET-1 | `evidence.go` L179–202 |

The E-4 failure-path corpus realises exactly the five required paths:
unpinable-input → **FM-1**; resolution-miss → **FF-4**; layer-b-refusal →
**FF-10**; unanswerable-provenance → **FF-9**; replay-mismatch → **FM-2**
(evidence.go L170–173 vocabulary; instantiated at
`cmd/understanding/main.go` L277–284 and `understanding_test.go`
L621–624).

## 4. Engram-half evidence (EB-1..EB-8; ECOS-F:8:6 D-7 §4, consumed unchanged)

Canonical B-claims are reported per AUTHORITY-RC-8-6-1-DISPOSITION-01
(AD-RC-4: DP-6-5 rows are source mappings into the canonical B-1..B-5
model); each row gives the builder's own witness string verbatim.

| Builder | Observes (executable behaviour) | Canonical boundary claim | Locator |
|---|---|---|---|
| `BoundaryEvidenceEB1` — construction separation | scans all carriage for Engram/lifecycle machinery (clean required); hand-off is a consumption event, not a lifecycle transition; IX-1 refusal present | **B-1** (witnesses "INV-8-15/8-17; AD-4 B-1; DP-6-1-a/d") | `evidence.go` L212–227 |
| `BoundaryEvidenceEB2` — no governance effect | scans all carriage for governance-effecting content (clean required); IX-2 refusal present | **B-3** (witnesses "INV-8-16; AD-4 B-3; DP-6-1-b; M6-3") | `evidence.go` L232–245 |
| `BoundaryEvidenceEB3` — consumable-without-conferral | zero authority flow on consumption: designation confers nothing, resolution confers nothing, favourable provenance confers nothing; IX-3 refusal present | **B-2** (witnesses "AD-4 B-2; register.yaml designation ≠ grant; DP-6-4-b; D-2 IP-1") | `evidence.go` L251–264 |
| `BoundaryEvidenceEB4` — replay/boundary separation | requires a complete (P-1..P-4) digest-matched replay — a partial claim is FM-3, a divergent replay FM-2; zero replay governance effect; no conversion to Engram; IX-7 refusal present | **B-3** replay row (witnesses "INV-8-25; DP-6-1-d; DP-5-3; AD-4 B-3 replay row") | `evidence.go` L269–289 |
| `BoundaryEvidenceEB5` — typed-reference linkage | re-runs the full typed-reference check over the record; typed L2 only, no persisted discovery expression, no persisted locator, no cached resolution; RG-1 at Revision 14 | **B-4** (witnesses "INV-8-18/8-19/8-20; AD-4 B-4; DP-6-4; seam.go L54-57") | `evidence.go` L295–311 |
| `BoundaryEvidenceEB6` — trust boundary integrity | scans all carriage with the trust-marker vocabulary (clean required); zero trust propagation, zero trust storage (record and cache), evaluation use-time only, Layer-A absent; IX-4 refusal present | trust-integrity posture underpinning B-2/B-3 (witnesses "INV-8-26/8-27/8-28/8-29; DP-6-2; D-3 of :8:6" — the DP-6-5 trust-boundary row, a source mapping into the canonical model) | `evidence.go` L317–333 |
| `BoundaryEvidenceEB7` — provenance boundary integrity | consumption read-only; extension append-only via `AppendOnlyLineage`, never from the other side of a crossing; unanswerable element is FF-9 fail closed, never silent acceptance (BV-11); chain untouched by any crossing | provenance-integrity posture underpinning B-2/IP-3 (witnesses "CR-5; INV-8-7/8-9/8-10; DP-6-3; D-4 of :8:6" — the DP-6-5 provenance row, a source mapping into the canonical model) | `evidence.go` L338–350 |
| `BoundaryEvidenceEB8` — ambiguity routing | boundary ambiguity routes to Authority review under D-CON-1 CR-3 and resolves nothing locally; escalation conditions EC-1..EC-4 exercised as routing; fail-closed posture held throughout | **B-5** (witnesses "AD-4 B-5; BP-5; D-6 §5-§6 of :8:6") | `evidence.go` L356–367 |

## 5. The demonstration CLI (`cmd/understanding/main.go`)

The CLI executes the full lifecycle on live artefacts over the certified
estate and emits the evidence package:

| Element | Realisation | Locator |
|---|---|---|
| `-evidence-out` flag | writes the reproducible behavioural evidence package (E-1..E-5, EB-1..EB-8) as YAML | `main.go` L34; `go run ./cmd/understanding -evidence-out evidence` (L10) |
| Output file | `evidence-package.yaml` written into the named directory | `main.go` L157–166 |
| Lifecycle exercised | create (deterministic candidate, L82–87) → persist/admit through the certified pipeline (L92–96) → inspect (L99–104) → resolve exclusively through the seam, RG-1 at Revision 14 (L107–114) → trust-consume at use, verdict discarded (L118–122) → replay P-1..P-4 (L127–134) → use via `ConsumeAsInput`/`ObserveProvenance` (L138–146) → evidence assembly (L149–167) | `main.go` L45–169 |
| Corpus | **13 items** — E-1..E-5 plus EB-1..EB-8, assembled in `evidencePackage` (L245–316); reported as `EVIDENCE: 13 items (E-1..E-5, EB-1..EB-8)` | `main.go` L167 |
| Deterministic identity | fixed canonical ULIDs and the nine R-2 replay pins in `demonstrationArtefact` — the transcript and evidence package are reproducible run over run | `main.go` L171–215 |

Nothing the demonstration persists violates the estate: artefacts enter
through the certified admission pipeline only; no trust state, no
resolution state and no replay state is persisted (main.go L14–16).

## 6. Verified reproducibility (REAL-3; AC-8-9-10)

**Verified 2026-11-27.** Two consecutive `go run ./cmd/understanding
-evidence-out <fresh-tmp-root>` runs at fresh provider roots both exited
`UNDERSTANDING: PASS` with the 13-item corpus, and produced
**byte-identical** evidence packages:

- `diff` of the two `evidence-package.yaml` files: empty (no differences).
- SHA-256 of both outputs: `c853e69250984a1469df5ef2d691cf150b8d649bbca3e0ce59fd363164df8a26`.

This is the executable form of the in-test determinism claim:
`TestEvidenceCorpusComplete` renders the package twice and refuses any
byte divergence ("evidence rendering is not deterministic (AC-8-9-10)"),
also asserting all 13 IDs present (`understanding_test.go` L597–656).

## 7. Success conditions addressed

| Condition | Commission text | Disposition |
|---|---|---|
| REAL-2 / UUC-2 | "Every evidence item can be produced through executable behaviour." | **Met** — all 13 items are produced by executable builders (evidence.go) from a live demonstration run (cmd/understanding); nothing is hand-authored. Preconditions fail closed: invalid inputs produce no evidence item (`TestEvidenceBuildersRefuseInvalidInputs`, understanding_test.go L658–680) |
| REAL-3 / UUC-3 | "Certification-grade evidence can be generated repeatably." | **Met at behavioural demonstration grade** — deterministic rendering plus verified byte-identical repeat runs (§6); the AP-6 caveat is honoured: no certified-grade machinery is claimed as certified capability (:8:5 D-7 §4; :8:6 D-7 §5, consumed) |

## 8. Explicit non-claims

- **No certification is claimed.** The evidence produced here is
  behavioural demonstration grade feeding :8:8 Certification Evidence
  Assembly; final certification/validation remain reserved to
  ECOS-F:8:V-01 independent validation and Authority acceptance
  (commission §8 Successor Direction; :8:5 D-7 §5; :8:6 D-7 §6, consumed).
- Evidence is not trust, not governance and not a record; it carries no
  verdict, grant, interpretation or acceptance decision; if persisted it
  enters through admission itself (IP-5) — no self-admission path exists.
- No evidence-model amendment was made: E-1..E-5 and EB-1..EB-8 are
  consumed exactly as accepted (AUTHORITY-RC-8-6-1-DISPOSITION-01
  AD-RC-5: "EB-1 .. EB-8 remain unchanged").
- The corpora are distinct obligations assembled separately by :8:8
  (replay half E-1..E-5; Engram half EB-1..EB-8); M6-10 completes only
  when both halves exist and are assembled (:8:5 D-7 §6, consumed).

*End of D-8.*
