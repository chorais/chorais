# ECOS-F:8:10 D-3 — Replay Certification Package

> Work unit: **ECOS-F:8:10** — Certification Evidence Assembly
> (AUTHORITY-ECOS-F-8-10-COMMISSION-01 §5 D-3; acceptance criteria
> **AC-8-10-1**, **AC-8-10-8**, and the replay half of AC-8-10-3 /
> AC-8-10-12). Date: 2026-11-27.
> Status: **ASSEMBLED — E-1..E-5 replay-half evidence packaged with
> evidence references, implementation references, reproducibility
> verification and repository proofs.**
>
> **ASSEMBLY record** — this deliverable consumes and packages ACCEPTED
> evidence only. It creates no new evidence, performs no implementation,
> and amends no doctrine, no ADR, no D-CON register and no B-1..B-5 rule
> (commission §7). Regenerating evidence to TEMP directories is
> verification, not evidence production; nothing was written inside the
> lattice project. No Independent Validation is performed (§8
> Non-Claims).

---

## 1. Purpose

Commission §5 D-3 requires assembly of the **replay-half evidence
corpus E-1..E-5** including: (a) evidence references, (b) implementation
references, (c) reproducibility verification, and (d) repository
proofs. This package assembles the accepted evidence model (:8:5 D-7),
the realised corpus (:8:9 D-8) and fresh repository-truth verification
into one validation-ready record for ECOS-F:8:V-01.

The boundary half (EB-1..EB-8) is assembled separately as D-4; the two
corpora are distinct obligations assembled separately, and M6-10
completes only when both halves exist and are assembled (:8:5 D-7 §6,
consumed).

## 2. Sources consumed

| Source | Consumed content | Locator |
|---|---|---|
| **:8:5 D-7 M6-10 Evidence Model (accepted)** | E-1..E-5 definitions (DP-5-5-a..e realised), production requirements, completion model | `ECOS-F-8-5-d7-m6-10-evidence-model.md` §3–§6 |
| **:8:5 D-1/D-2/D-6 (accepted)** | Replay specification (RP-1..RP-6), fourfold replay identity and byte-identity surface, typed failure catalogue FM-1..FM-5 | `ECOS-F-8-5-d1-deterministic-replay-specification.md`; `ECOS-F-8-5-d2-replay-identity-equivalence-model.md`; `ECOS-F-8-6-…/ECOS-F-8-5-d6-replay-failure-catalogue.md` |
| **:8:9 D-8 Evidence Production Package (accepted)** | Realised corpus: builders, CLI mechanics, 13-item package, verified reproducibility (SHA-256 `c853e692…df8a26`) | `ECOS-F-8-9-d8-evidence-production-package.md` §3, §5, §6 |
| **:8:9 D-5 Replay Realisation (accepted)** | Replay implementation realisation record | `ECOS-F-8-9-d5-replay-realisation.md` |
| **AUTHORITY-ECOS-F-8-9-REVIEW-01** | RF-5 replay realisation accepted; RF-8 E-1..E-5 and EB-1..EB-8 accepted; M-6 ACHIEVED | `AUTHORITY-ECOS-F-8-9-REVIEW-01.md` §2 |
| **:8:9 CR-9 Delta Register** | Carried observations: ΔR-8 (fixture-count discrepancy 13 vs 12, verified count governing) | `ECOS-F-8-9-cr9-delta-register.md` §3 ΔR-8 |
| **Implementation truth (lattice)** | `internal/understanding/evidence.go` E-builders; `cmd/understanding/main.go` CLI; test suite; Revision 14 register | §4, §5 |

## 3. The assembled replay corpus (E-1..E-5)

Each row gives: the consumed evidence definition (a), the realised
implementation (b), and the executable builder that produces the item.
All five items are produced by executable behaviour from a live
demonstration run — nothing is hand-authored (:8:9 D-8 §7 REAL-2).

| ID | Evidence element witnessed (consumed definition, :8:5 D-7 §3) | Builder + observation payload | Implementation reference | Fail-closed precondition |
|---|---|---|---|---|
| **E-1** | Deterministic replay demonstration — re-execution with pinned inputs producing a byte-identical artefact (INV-8-22; DP-5-5-a; M6-2/M6-10 continuity) | `ReplayEvidenceE1` — `carried_digest` = `recomputed_digest` (`e38956da…93e238`), `digest_match: true`, phases P-1..P-4 completed, canonical-digest equivalence over the digest-input surface | `evidence.go` L56–73; `replay.go` (`Replay` P-1..P-4); pins at `cmd/understanding/main.go` L171–215 | A divergent run produces **no valid evidence** — typed FM-2 |
| **E-2** | Resolution-bearing trace corpus — replay paths exercise resolution-bearing references resolved at the pinned revision 14 through the Registry Seam; evidence-of-exercise, nothing persisted (INV-8-20; DP-5-5-b; M6-7 continuity) | `ResolutionEvidenceE2` — `trace_count: 2`, regime RG-1, resolved classes ECOS-UNDERSTANDING and FA-ASSERTION, `outcome_persisted: false` throughout, `pinned_revision: 14` | `evidence.go` L79–113; `resolve.go` (RG-1 at Revision 14, FF-4-only) | Requires ≥1 trace, else typed ET-1 |
| **E-3** | Trust-at-replay-use-point corpus — trust evaluated at the replay-time use point, verdict discarded at post-use, zero trust state across the run; verdicts never replayed (INV-8-25/8-26/8-27; DP-5-5-c; M6-8 continuity) | `TrustEvidenceE3` — `use_points`, `verdict_discarded: true`, `zero_trust_state: true` | `evidence.go` L120–139; `trust.go` L56–94 (`EvaluateAtUse`) | Requires ≥1 use point; a surviving verdict is typed FM-4 |
| **E-4** | Failure-path evidence — the typed fail-closed paths as observations, each `fail_closed: true`, `nothing_persisted: true`, `condition_not_record: true` (INV-8-23; DP-5-5-d) | `FailureEvidenceE4` — exactly the five required paths: unpinable-input → **FM-1**; resolution-miss → **FF-4**; layer-b-refusal → **FF-10**; unanswerable-provenance → **FF-9**; replay-mismatch → **FM-2** | `evidence.go` L145–173; instantiated at `main.go` L277–284 and `understanding_test.go` L621–624 | Requires ≥1 observation, else typed ET-1 |
| **E-5** | Provider-independence evidence — replay outcomes independent of which provider persistence rides on (INV-8-24; DP-5-5-e; M6-9 continuity) | `ProviderEvidenceE5` — per-provider ride digests compared in sorted key order; identical digests across provider rides | `evidence.go` L179–202 | Requires ≥2 provider rides, else typed ET-1 |

The E-4 failure-path vocabulary realises exactly the five classes
required by the consumed model (:8:5 D-6 FM-1..FM-5 plus the FF-4/FF-9/
FF-10 seam/trust/provenance classes) with **no new failure class**.

## 4. Repository proofs

Repository truth verified 2026-11-27 against the lattice root
`/Users/calum.shaw-mackay/dev/lattice`:

| Proof | Command / check | Result |
|---|---|---|
| Build integrity | `go build ./...` | **PASS** (exit 0) |
| Static analysis | `go vet ./...` | **PASS** (exit 0) |
| Test suite | `go test ./internal/understanding/...` | **PASS** — `ok … 0.328s`; verbose: **40 PASS / 0 FAIL** (`internal/understanding/understanding_test.go`, 40 tests) |
| Corpus completeness in-test | `TestEvidenceCorpusComplete` renders the package twice, refuses any byte divergence, asserts all 13 IDs present | PASS (within suite) |
| Builder refusal discipline | `TestEvidenceBuildersRefuseInvalidInputs` — invalid inputs produce no evidence item | PASS (within suite) |
| Register pinning | `contracts/register.yaml` `revision: 14`; package sources revision via `registryseam.RegisterRevision` (`main.go` L63), never invents one (`artefact.go` L74–82 refuses unsourced revisions) | **Revision 14 confirmed** |
| Failure posture | FF-4 is the only reachable seam resolution failure class; FF-3 remains structurally unreachable (consumed determination, AUTHORITY-ECOS-F-8-9-REVIEW-01 RF-4; `resolve.go` FF-4-only surface) | Confirmed by consumed record + code surface |
| E-builders present | `ReplayEvidenceE1`, `ResolutionEvidenceE2`, `TrustEvidenceE3`, `FailureEvidenceE4`, `ProviderEvidenceE5` at `evidence.go` L56/79/120/145/179; EB-builders at L212–367 | Verified by read |

## 5. Reproducibility verification (performed 2026-11-27)

Two consecutive evidence-package generations were executed exactly as
the commission prescribes (`-evidence-out` names a directory into which
`evidence-package.yaml` is written — `main.go` L157–166):

```
go run ./cmd/understanding -evidence-out /tmp/d3-ev1.yaml   → exit 0, UNDERSTANDING: PASS, 13 items
go run ./cmd/understanding -evidence-out /tmp/d3-ev2.yaml   → exit 0, UNDERSTANDING: PASS, 13 items
diff -r /tmp/d3-ev1.yaml /tmp/d3-ev2.yaml                    → empty (no differences)
```

- Both runs reported `UNDERSTANDING: PASS` with the full lifecycle
  transcript (admit → inspect → resolve RG-1 at revision 14 → trust
  evaluate/discard → replay digest match=true → use with zero authority
  conferred) and `EVIDENCE: 13 items (E-1..E-5, EB-1..EB-8)`.
- **Byte-identity: PASS.** The two runs are byte-identical;
  SHA-256 of both outputs:
  `c853e69250984a1469df5ef2d691cf150b8d649bbca3e0ce59fd363164df8a26`
  — matching the SHA-256 recorded at acceptance (:8:9 D-8 §6).
- The regenerated packages were written to TEMP directories only; no
  evidence was written into the lattice repository, and no existing
  file was modified.

## 6. Carried observations (unresolved, disclosed)

- **ΔR-8 fixture-count discrepancy (carried, unresolved).** The :8:9
  commission brief and :8:9 D-1 §3 described "12" generated validator
  fixtures; direct enumeration verified **13** fixture files and 13
  index rows. The verified count (13) was recorded as governing in the
  CR-9 delta register (ΔR-8, `ECOS-F-8-9-cr9-delta-register.md` §3,
  "Provenance — Discrepancy recorded"), classified conformant
  (generated, verify-clean). The discrepancy is **not** about the
  evidence corpus: the evidence package is 13 items *by design*
  (E-1..E-5 + EB-1..EB-8 = 5 + 8). This assembly discloses the carried
  observation rather than absorbing it silently, per CR-9 discipline;
  its disposition remains with the Authority.
- No other gap was found in the replay-half corpus: every E item is
  defined, realised, produced by executable behaviour, reproducible and
  repository-verified.

## 7. Conclusions vs acceptance criteria

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-10-1 All E-1..E-5 evidence assembled | **PASS** | §3 — all five items with definitions, builders, payloads and preconditions |
| AC-8-10-8 Repository-truth references are verified | **PASS** | §4 — build/vet/test PASS 2026-11-27; Revision 14 confirmed; reproducibility SHA-256 matches the accepted record |
| AC-8-10-3 (E half) Milestone claims supported by traceable evidence | **PASS (E half)** | §3 — every item traces DP-5-5-a..e → :8:5 D-7 → :8:9 D-8 builder → verified package |
| AC-8-10-12 (replay half) Package exists as a complete reviewable artefact | **PASS (this deliverable's half)** | §3–§6 |
| AC-8-10-9 / AC-8-10-10 No implementation, no doctrine change | **PASS** | §4–§5 — verification only; no lattice file modified |

## 8. Non-Claims

- **No certification is claimed.** The assembled corpus is behavioural
  demonstration grade feeding this assembly; certification finality
  remains reserved to ECOS-F:8:V-01 Independent Validation and
  Authority acceptance (commission §7; :8:5 D-7 §5; :8:9 D-8 §8). This
  package performs no Independent Validation; the thirteen standing
  pauses remain UNLIFTED.
- **No new evidence was created.** Regenerated TEMP outputs are
  verification artefacts, not evidence production; the accepted corpus
  was consumed closed and governing, unchanged.
- **No trust content exists in any evidence item**: no verdict, no
  grant, no interpretation, no acceptance decision; verdicts are
  discarded at post-use and replay re-executes trust evaluation rather
  than reproducing trust (INV-8-8/8-26; DP-5-3).
- **Evidence is not trust, not governance and not a record**; if
  persisted it enters through admission itself (IP-5) — no self-admission
  path exists.
- **No replay-evidence item is construed as boundary evidence**: the
  E-set witnesses replay invariants (I-E); the boundary corpus
  (D-4) witnesses boundary invariants (I-D/I-F). M6-10 completes only
  when both halves are assembled (:8:5 D-7 §6).
- **FF-3 remains structurally unreachable**; FF-4-only resolution
  failure posture is consumed, not re-determined here.

*End of D-3.*
