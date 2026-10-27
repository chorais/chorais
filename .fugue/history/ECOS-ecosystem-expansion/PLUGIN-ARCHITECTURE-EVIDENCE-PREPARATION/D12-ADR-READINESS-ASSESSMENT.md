# D12 — ADR Readiness Assessment

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D12 · ADR Readiness Assessment |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Deliverable D12 |
| Boundaries | This assessment does NOT draft the ADR and does NOT commission it ("No ADR is commissioned by this act" — AD-ECOS-D-CLOSE-REVIEW-01 §Successor Posture). Evidence only. DP-7: evidence ≠ acceptance. |

---

## 1. Purpose boundary

The Plugin-Architecture ADR is the designated successor vehicle for the PG/DE/CA/FB gap registers and the U-C×4 recommendation set (AD-ECOS-D-CLOSE-REVIEW-01 §Successor Posture; AD-ECOS-D-R1 §U-C Review). This commission prepared its evidential foundation. This deliverable assesses how ready that foundation is.

## 2. What the ADR can be drafted from today

| Evidence base | Locators |
|---|---|
| Seven ECOS-D unit records — contract formalisation, dependency semantics, capability census, intake/fallback census, Mode-B substrate, XM8 S7, provenance boundary | `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/` |
| Gap registers designated as ADR inputs: PG-1…PG-10, DE-1…DE-5, CA-1…CA-6, FB-1…FB-5, PB-1…PB-3 | ECOS-D:1–7 §6 |
| Intake decision (a)/(b) — require `get_entry`-capable intake vs first-class fallback with carried provenance | ECOS-D:4 §5 |
| U-C×4 recommendation set | `ECOS-D-CLOSURE-REVIEW-PACKAGE.md`; destinations recorded in AD-ECOS-D-R1 |
| Binding architecture baseline ADR-0095…ADR-0100 — resolution domains, deterministic selection/identity freeze, RegistryHub role, participation model, common vocabulary, ten identity categories, A5 no-resolver, no-collapse rule | `docs/adr/` |
| EBA-P engine-boundary model — host/boundary/engine, onboarding incl. "Registry admission and resolution admitted", protocol, identity & replay | `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` (+ amendment review) |
| Trust/integrity estate — discovery gate classification + enforcement, X.8.4.2 binding trust, X.8.4.5 federation, signature contracts + permissive wired verifier, XM8 byte-identity, envelope determinism hashes | `chorais/discovery_security_gate.py`; `docs/spec/security/`; `chorais/execution/*contract*.py`; `tests/fixtures/mvp/lockdown_manifest.json` |
| Provenance machinery — IR tags, strip asymmetry (C-2), boundary-adapter drop, federated provenance BLOCK, provider provenance chain | `chord/ir/types.py` L215–244; ECOS-D:7; `chorais/execution/registry_entry_boundary_adapter.py` L105–119 |
| Dependency grammar state — TR-9 three forms, DE-4 ranges, DE-5 trait-clause exclusion | ECOS-D:2; `chord/grammar/Chord.g4` |
| Exposure chain — registry access, CLI Mode B, Sutarti import-level coupling, web plugin surfaces | D10 |
| This commission — D1–D10 area reviews + D11 matrix (55 matrix rows) | this directory |

**Determination:** the problem-formation inputs (context, decision drivers, evidence) for the ADR are **sufficient today**.

## 3. What requires authority decisions before decision sections can be drafted

These are decision inputs, not evidence gaps — the evidence is recorded; the resolutions belong to authority:

1. **Intake (a) vs (b)** — require `get_entry`-capable intake vs first-class fallback with carried provenance (ECOS-D:4 §5).
2. **P-4 unification timing** — late ECOS-D / ECOS-I / successor ADR (AD-ECOS-D-CLOSURE-REVIEW-01 §P-4).
3. **Capability-operator channel adoption** — the Useful/Implementable/Sound assessment is evidence-based (D3 §4); adoption, and any amendment to the DE-5 grammar boundary, is authority's.
4. **Dependency declaration format + range semantics** (DE-4) and which dependency classes become first-class (D4).
5. **Plugin identity model** — distribution-level vs entry-point-level vs a new ratified ADR-0100 category (D1; category extension is an authority act per Amendment A1).
6. **System convergence** — whether the web plugin system (PG-7) and the substrate system converge.
7. **Trust layering depth** — declared publisher/maintainer fields vs certificate-derived publisher trust (D6).
8. **Exposure surface set** — registry-only vs API/websocket surfaces; whether plugin→plugin invocation will exist (D10).
9. **Vocabulary unification** — runtime string-sets vs the ADR-0068 Proposed catalogue (CA register).
10. **Integrity model selection** — hash/signature vs the evidenced determinism/authority models (D7 §4).
11. **ADR commissioning itself.**

## 4. Genuine UNKNOWNs (investigation items, not authority questions)

1. CA-2 pair: `ProviderCapabilityEnvelope` construction sites (zero found); provider-path admissibility wiring site unlocated (ECOS-D:3).
2. Ecosystem population state: workspace EXECUTED-in-tests-only / installed ZERO / ecosystem UNKNOWN (ECOS-D:1 U-C1-2).
3. Whether the seven enforced `metadata_extensions` families include governance- or dependency-facing keys (D2/D8).
4. Whether caller-profile/permission carriage exists outside the reviewed `ExecutionContext` fields (D8 §5).
5. Whether any non-permissive `SignatureVerifier` is wired at runtime; whether distributed sync ever verifies signatures (D6/D7).
6. Whether the digest-chain pattern exists in live code outside `archive/retired/` (D7 §1).
7. Whether resolution-by-capability is wanted at all — an authority question with an evidence gap attached (D3 §4.4).

## 5. Readiness determination (evidence-based)

- **Problem-formation sections** (context, decision drivers, evidence): **ready** — the censuses, contract formalisations, registers, trust/integrity estate, and the ten area reviews cover the estate.
- **Decision sections**: **not ready without §3 dispositions** — those items are authority-owned; the ADR cannot resolve them from evidence.
- **§4 unknowns**: investigable (code/runtime searches) or attached to authority questions; none blocks drafting of the evidence sections.
- **Boundaries honoured throughout the commission**: no design proposed; no ADR written; no optimisation; no invention; no capability promoted (DP-7).

## 6. Disposition

**Evidence foundation: READY FOR ADR DRAFTING, SUBJECT TO §3 AUTHORITY DISPOSITIONS.**

The ADR remains uncommissioned. No commission identifiers were invented (receipt §3 gap stands).