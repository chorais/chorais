# FM-M9 Adoption Record — Role-Appropriate Production-Surface Conformance

**Instrument:** AUTHORITY-FUGUE-FM-M9-ROLE-APPROPRIATE-PRODUCTION-CONFORMANCE-METHODOLOGY-ADOPTION-01 (recorded verbatim in this directory)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Programme:** Fugue Methodology (recorded within Chorais tranche CHORAIS-MVP-ER-01 per the governing execution sequence)
**Date:** 2026-12-21
**Status:** ADOPTED — subject to designation verification (§1), which PASSED. Prospective application only.
**Origin chain:** MVP-PROD audit → MVP-R1 Part II standing tranche requirement → FM-M9 methodology-candidate addendum → MVP-R1-FM9-METHODOLOGY-ASSESSMENT-01 (verdict ADOPT WITH MODIFICATIONS) → MVP-R1 Authority checkpoint (accepted with modifications) → this ratification instrument.

---

## 1. Designation Verification — PASSED

FM-M9 verified UNALLOCATED prior to adoption:

1. Repository-wide `.md` search: FM-M9 occurs only in (a) one known-corrected typo in DEMO-AL-3 session log (L208, "FM-M9 — correction, FM-M7"), (b) FM-M8 register records explicitly stating FM-M9 UNALLOCATED (`FM-D1-MARKER-ALLOCATION-REPORT-01.md` §1 and `RAT-D4-METHODOLOGY-REGISTER-RECONCILIATION-01.md` §3), (c) the Chorais MVP-R1 candidate addendum/disposition/instrument records (the proposal itself), (d) this adoption's own records. No pre-existing FM-M9 directive, index, or methodology corpus exists.
2. Sibling repositories searched (`fugue`, `lattice`, `stellara`, `website`, `tree-sitter-chord`): zero FM-M9 occurrences.
3. Allocation convention: FM-M8 is allocated and ratified (2026-12-15); FM-M9 is the next sequential free marker per FM-D1 §2. **FM-M9 designation CONFIRMED FREE and now ALLOCATED.**

No numbering correction is required (Instrument 2 §1 stop condition not triggered).

## 2. Register Placement

Per RAT-D4 §1, the register-of-record IS the `.fugue/history/governance/` directory corpus; marker state remains consolidated in RAT-D4 §3 (which recorded FM-M9 as UNALLOCATED — superseded additively by this record; that file is NOT modified). Placement follows the FM-M7/FM-M8 in-directory precedent: this `FM-M9/` directory holds the verbatim ratification instrument, this adoption record, and `FM-M9-INDEX.md`. FM-M9 is a directive, not a programme — no `.fugue/programmes/` row created (FM-M8 precedent).

## 3. Adopted Standing Principle

A tranche SHALL NOT claim a capability as fully delivered solely because unit, integration, golden, dark, mock or component tests pass, where an authorised user would reasonably expect to exercise that capability through a production interface. Production conformance SHALL be evaluated against the intended user, authorised interface, deployment environment and applicable security and governance constraints. No Executor may automatically expose functionality merely to satisfy production-conformance acceptance.

## 4. Adopted Controls (bound into this record by reference)

The following populations from the governing instrument chain are adopted as FM-M9 methodology controls:

- **TRANCHE-PROD01..PROD16** — sixteen tranche-completion acceptance gates (MVP-R1 Part II §17).
- **PC-1..PC-6** — production-conformance classifications (Part II §18; PC-1 default for delivered capabilities; PC-5 requires explicit Authority acceptance with successor ownership).
- **TP-D01..D10** — ten tranche-completion deliverables (Part II §21).
- **FM9-01..05** — five role-appropriate assessment questions (Addendum §6) with permitted outcomes PRODUCTION-CONFORMANT / INTERNAL-CONFORMANT / RESTRICTED BY DESIGN / AUTHORISED DOWNSTREAM DEPENDENCY / TEST-ONLY BY DESIGN / PRODUCTION GAP / CONTRACT CONFLICT.
- **E1..E9** — evidence-class hierarchy for production reachability (Part II §16; not a universal ranking of test quality).
- **Role-appropriate interface model** (Addendum §2 / Instrument §3) — per-programme surface determination; FM-M9 does not require every capability to have a CLI.
- **Security/governance override** (Addendum §3–4 / Instrument §4) — exposure never required where it would weaken governance admission, bypass authn/authz, introduce vulnerability, expose privileged internals, violate platform constraints, enable prohibited execution, breach a standing pause, or expose test-only negative-path functionality. Every exception: explicit reason, evidence, responsible owner, Authority disposition.
- **In-tranche remediation sequence** (Addendum §5 / Instrument §5) — remediation does not automatically grant permission to expose; Authority must accept the resulting exposure.
- **Downstream-dependency exception contract** (Addendum §4 / Instrument §6) — capability, missing prerequisite, successor, owner, successor acceptance, review trigger, classification, Authority approval.
- **Golden/dark-test interpretation** (Addendum §7 / Instrument §8) — golden/dark tests remain valid; golden ≠ user reachability; dark ≠ exposure obligation; mock ≠ live-provider proof; component ≠ end-user invocation. Some tests must remain tests.

## 5. Modifications Accepted at MVP-R1 Checkpoint (§7 of that disposition)

1. **Prospective application** — previously closed workstreams are NOT retrospectively reclassified (FM9-D-7 / Instrument §9).
2. **Per-programme role-to-production-surface matrix** — recorded at programme level, not assumed CLI-universal.
3. **PC-5 successor obligation** — an accepted PC-5 classification requires an explicit successor acceptance obligation, not merely a scheduled intention.
4. **No automatic exposure** — reinforced as a hard Executor prohibition.
5. **Explicit Authority records for exceptions** — each exception is a governance record, not a note.

## 6. Application to CHORAIS-MVP-ER-01

FM-M9 applies to the current tranche's eventual completion determination. The accepted MVP-PROD audit is the starting tranche production-conformance inventory (not an unconditional acceptance certificate). Known gaps each require a final PC classification or explicit successor disposition: PB-1 CLI recorded replay (**DISCHARGED** by MVP-R1), PB-2 authored tool-stage invocation (**assessment complete**; PC classification awaits the S1/S2 adjudication — see PB2-AUTHORED-TOOL-STAGE-EXECUTION-CONTRACT-ASSESSMENT-REPORT-01), raw-spec Scena entry posture, WS6-C CLI fixture, WS6-D CLI mode coverage, onboarding/blueprint examples, governance analysis consistency, Sutarti provider flag. Previously accepted WS-6 closure remains historically valid within its recorded evidence scope — no retrospective rewrite.

## 7. Boundaries

This adoption does NOT: open any production interface; authorise CLI or web functionality; weaken security or governance; lift any standing pause; modify certified surfaces; close any FCQR concern; reclassify test-only functionality as delivered; open WS-LE; change XM8 membership; authorise remote push; or rewrite historical acceptance evidence. **FM-M7 execution semantics are unchanged** (FM9-D-8). No production feature implementation is authorised by FM-M9 adoption.

## 8. Methodology-Adoption Evidence (Instrument 2 §10 return)

| Obligation | Evidence |
|---|---|
| Verify the FM-M9 designation | §1 above — VERIFIED FREE, now allocated |
| Record the methodology instrument | Verbatim ratification instrument in this directory |
| Add FM-M9 to the authoritative Fugue methodology index | Directory-corpus register per RAT-D4 §1; `FM-M9-INDEX.md` created per FM-M8 in-directory precedent |
| Preserve FM-M7 execution semantics | §7; no FM-M7 file, skill, or rule touched |
| Add the tranche-completion evidence template | §4 (TRANCHE-PROD / PC / TP-D / FM9 / E-class populations adopted) |
| Record exception and successor-dependency requirements | §4 (security/governance override + PC-5 contract) |
| Avoid retrospective milestone-acceptance change | §5 (prospective only) |
| Return methodology-adoption evidence | This record + tranche-side `FM-M9-METHODOLOGY-ADOPTION-EVIDENCE-01.md` |

**Standing pauses:** all thirteen remain binding. **XM8:** `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 / X.M.8 / LOCKED. **FCQR:** unchanged. **Remote push:** NOT AUTHORISED.
