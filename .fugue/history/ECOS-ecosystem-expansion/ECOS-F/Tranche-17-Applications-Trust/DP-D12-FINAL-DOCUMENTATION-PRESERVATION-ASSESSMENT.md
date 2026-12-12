# DP-D12 — Final Documentation Preservation Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Have the six outstanding documentation-preservation obligations DP-1..DP-6 been discharged without reopening accepted runtime capabilities or altering established programme ownership, such that the Authority may issue the DP acceptance disposition and, separately, commission the WS-G Closure Assessment?

## 2. What was executed

- **Source verification before editing.** The DP source maps were verified against the repository (runtime packages, test evidence, accepted dispositions, contract anchors) and spot-verification was completed, including an exhaustive provenance search for the "253 / first attempt" claims (negative; documented in DP-D9 DP-UC-07).
- **Corpus determination.** The review target was fixed as `website/lattice/custom/` (hand-authored, editable); `website/lattice/generated/**` (2,663 pages, regenerated 2026-11-30) routes to graph regeneration; `lattice/docs/contracts/` artefacts are anchors and were not edited. Coverage gaps were framed as generation-timing artefacts consistent with the Authority's framing: the foundations are long-standing, but the user-facing CLI surfaces became usable only through the WS-F/WS-G designs and realisations.
- **Twelve documentation changes.** Eleven hand-authored pages edited; every change additive or qualifying, every one justified against verified evidence (DP-D8). No generated page, contract artefact, ADR, LRV behaviour, accepted deliverable body, or runtime package was modified. No commit was made.
- **Twelve deliverables.** DP-D1..D6 (obligation reports), DP-D7 (coverage matrix with the commission §8 traceability table), DP-D8 (change register), DP-D9 (unsupported claims register), DP-D10 (future concerns register), DP-D11 (acceptance evidence package), this assessment.

## 3. Obligation outcomes

| Obligation | Outcome | Headline |
|---|---|---|
| DP-1 Lens Behaviour | COMPLETE (as executed) | Flagship pages already evidence-anchored; conditioning, replay-drift refusal and Reference-vs-Operational distinction supplemented; unsupported replay-count claims corrected |
| DP-2 Conditioning | COMPLETE (as executed) | Conditioning now documented with its inputs, carriage, digest and fail-closed boundaries; all four mandatory distinctions preserved; graph concept node routed |
| DP-3 Knowledge Evolution | COMPLETE (as executed) | Evolution prose verified against runtime; rehydration, historical-access and tension-history claims aligned to IPD-PD-10; truth-taxonomy page routed |
| DP-4 Governed Transfer | COMPLETE (as executed) | Exchange Plane made user-visible (command entry + map row) with manifest discipline and the exchange≠federation and P5-D≠P5-R boundaries explicit; register row routed |
| DP-5 Operational Recovery | COMPLETE (as executed) | Recovery page extended from LRV-only to the full operational model: 4R contracts, Preservation Catalogue, outcome model, corruption fail-closed, WS-S seam disclosure |
| DP-6 Governed Runtime Behaviour | COMPLETE (as executed) | Governance/trust, design/realisation and WS-S/WS-I boundaries verified intact; two generated-side conflicts routed as STOP items |

## 4. Acceptance battery and gates

| Battery | Result |
|---|---|
| DPT-1..DPT-12 | 12/12 PASS (DP-D11 §3) |
| DP-G1..DP-G9 | 9/9 Discharged (DP-D11 §4) |

## 5. STOP items presented for Authority (not acted upon)

1. **DP-UC-03** — `what-lattice-cannot-do.html` recovery-scope sentence vs the accepted preservation-recovery model. Requires an Authority ruling on which accepted statement governs the page's scope.
2. **DP-UC-04** — `generated/trust.html` "Implemented" badge on a federation-trust concept (Layer-A admission gate ≠ federation trust). Generated page; badge semantics doctrine-adjacent.
3. **DP-UC-05** — `generated/structural-absence.html` exchange-exclusion wording + incorrect LD-3.1 citation (exclusion sources are LD-2.3/MD-1; the Exchange Plane is now realised). Generated page; citation correction touches accepted doctrine citation.
4. **DP-UC-06** — `lattice/docs/contracts/implementation-register.md` missing exchange-plane row. Authority-dispositioned artefact; requires a register reconciliation act plus `go run ./cmd/registergen -verify`.

These items are recorded in DP-D9 and DP-D10 and do not block the DP determination, because each concerns an artefact outside this commission's authorised edit scope precisely because correcting it would implicate accepted doctrine framing.

## 6. Doctrine-integrity statement

No doctrine was amended. Every executed change aligns user-facing prose to accepted runtime behaviour or accepted programme determinations; every withheld change was withheld because it would have required doctrine framing changes. LRV behaviour, Registry Resolve doctrine, Current Truth doctrine, Relationship Stewardship, Discovery doctrine, Tension doctrine (including the accepted UT derivation parameters), trust ownership and WS-I ownership were not modified. G-11/G-12 commit governance was preserved: nothing was committed, tagged or preserved beyond this deliverable set and the session-log record.

## 7. Residual posture

Ten future concerns are registered (DP-D10), of which three are Authority-routed (§5 above) and the remainder are documentation-regeneration, content-enrichment or WS-S-consumer items. The generated corpus's systemic staleness (FUTURE-DOC-DP-4) is the largest single residual item and is correctly a pipeline act: the graph should be regenerated after this disposition so the generated corpus inherits the corrections this commission made in the hand-authored layer.

## 8. Commission §13 closure objective

The commission's closure objective — that the Authority may determine DP-1..DP-6 COMPLETE and receive the evidence package required for a separate WS-G Closure Assessment — is met on the evidence of this package. Per the commission and the UT-01 disposition, completion of DP-1..DP-6 does **not** automatically close WS-G; the closure assessment (Instrument 2) remains a separate, subsequently commissioned activity, conditioned on the DP disposition being issued first.

## 9. Final determination

**AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01: EXECUTED.** DP-1..DP-6 are discharged on evidence, with twelve traceable documentation changes, a closed unsupported-claims register, ten routed future concerns, twelve passing acceptance tests and nine discharged gates. Four STOP items are presented for Authority determination. The commission awaits the Authority disposition; no closure of WS-G is claimed or implied by this assessment.
