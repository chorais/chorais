# ECOS-F Authority Reconciliation Act

## Registry Ownership, Reference Semantics And Resolution Doctrine

### Deliverable 6 — Authority Reconciliation Recommendations

Status: Authority-Directed Reconciliation Review. Recommendations only — no doctrine created, no ADR drafted, no ownership assigned.

---

# Recommendation Index

```text
RC-01  RegistryHub three-role separation        Authority Clarification
RC-02  Reference content vs status layering     Authority Clarification
RC-03  Resolution locus under reference classes Authority Clarification
RC-04  Resolution-regime consistency divergence Open Question
RC-05  Silent-fallback posture vs degradation   Open Question
RC-06  Identity issuance deferral confirmed     No Action (record)
RC-07  URI composition-readiness evidence       Open Question (ED-30/ED-29 input)
RC-08  ED-30 scope confirmation                 No Action (record)
RC-09  F11 addressing assumptions               SU Clarification
RC-10  PSU "owns" wording for Registry Store    SU Clarification (via PSU revision)
```

---

# RC-01 — RegistryHub Three-Role Separation

```text
Classification: Authority Clarification
Basis:          Deliverable 1
Recommendation: Record that CR-01 reconciles as three compatible
                roles, none amended:
                  RegistryHub   — owns canonical definitions
                                  (ADR-0115 D-3/D-4, ADR-0140)
                  Lattice Core  — persists registry artefacts
                                  (PSU-006 Registry Store custody)
                  Runtime hub   — execution projection facade
                                  (implementation; ADR-0104 §11.5
                                  no-synthesis posture)
                No ownership is reassigned; the PSU layer's
                "owns Contract Registry" wording is re-read as
                persistence custody.
```

# RC-02 — Reference Content vs Status Layering

```text
Classification: Authority Clarification
Basis:          Deliverable 2
Recommendation: Record that CR-02 reconciles as layer separation:
                PSU-002's "References provide Identity only"
                constrains reference PAYLOAD; PSU-007's "References
                are knowledge artefacts" constrains reference
                STATUS. Both hold simultaneously. The formal
                Identity/Locator/Discovery Expression boundary
                remains with ED-30 (unchanged).
```

# RC-03 — Resolution Locus Under Reference Classes

```text
Classification: Authority Clarification
Basis:          Deliverables 2 and 3
Recommendation: Record that CR-03 (Core vs discovery resolution)
                dissolves under PSU-007.1's reference-class
                taxonomy, which the implementation already mirrors:
                  identity references  → deterministic lookup
                  (hub get_entry, exact key; abyss version
                  registries)
                  weak/discovery references → candidate
                  discovery and selection (PSU-007.2/.3/.4;
                  ADR-0126 candidate construction)
                Core resolution and Discovery candidate
                construction are already separate concerns in
                both doctrine and code; no re-routing is needed.
```

# RC-04 — Resolution-Regime Consistency Divergence

```text
Classification: Open Question
Basis:          Deliverable 3 (observations O-1, O-2)
Recommendation: Record as an open implementation-consistency
                question: five resolution regimes with three
                "latest" semantics and two negotiation polarities
                (min-based abyss/envelope vs max-based distributed
                schema). Each regime is internally defensible; no
                current doctrine governs their consistency. Route
                to Part Two implementation planning; candidate
                input to ED-30 RIA-08 (resolution responsibility).
```

# RC-05 — Silent Fallbacks vs Degradation Doctrine

```text
Classification: Open Question
Basis:          Deliverable 3 (observation O-3)
Recommendation: Record as an open question: the plugin contract
                enforces loud shorthand failure ("no silent
                default", §6.6) while abyss (unversioned → default
                1), envelope (unavailable → default) and lowering
                (out-of-range → v1) paths fall back silently.
                Whether silent fallbacks are compatible with
                ratified degradation posture (ADR-0144 AF-09
                "degrade-or-suspend, never silent truncation";
                PSU-006.16/17, PSU-007.15) is undetermined.
                Identification only — no posture is proposed.
```

# RC-06 — Identity Issuance Deferral

```text
Classification: No Action (record)
Basis:          Deliverable 4
Recommendation: Confirm, without disturbance, the existing deferral:
                identity issuance mechanics for Fabric Ids and Node
                Ids remain routed to F10-OQ1/F10-FC8 (RegistryHub
                ownership territory) per ADR-0142 L686-690 and
                ADR-0143 D-1. This act changes nothing; the deferral
                is recorded as verified and intact.
```

# RC-07 — URI Composition-Readiness Evidence

```text
Classification: Open Question (input to ED-30 / ED-29)
Basis:          Deliverable 4
Recommendation: Record as evidence for future concern investigation:
                all observed candidate addressing forms decompose
                into mechanisms that already exist (scheme routing,
                ownership-prefixed hierarchy, type taxonomy,
                name@version identity, shorthand expansion,
                plugin-injected registry categories). Missing
                pieces map one-to-one onto already-registered
                concerns (identity issuance → F10-OQ1/F10-FC8;
                discovery expressions → ED-30 RIA-07; cross-family
                semantics → ED-29 FFM-06/.07, ED-30 RIA-06/.07).
                No new concern is required.
```

# RC-08 — ED-30 Scope Confirmation

```text
Classification: No Action (record)
Basis:          Deliverable 5
Recommendation: Record that ED-30's registered scope (RIA-01..10,
                KQ-01..05) is confirmed correct by this act's
                evidence: the layered-model reading is supported by
                all examined doctrine and implementation, and the
                formal concept boundary is exactly the space ED-30
                is registered to investigate. ED-29's non-scope
                (addressability rules, canonical references) and
                ED-30's non-scope (URI formats/schemes) are both
                confirmed as correctly drawn. Neither concern is
                scheduled, expanded or consolidated by this act.
```

# RC-09 — F:11 Addressing Assumptions

```text
Classification: SU Clarification
Basis:          Deliverables 2 and 5; prior AR-15
Recommendation: F:11's "independently addressable" (L392-394) and
                "Remote Resolution" (L915-927) now have ratified
                context that postdates them (ADR-0142 R-1
                addressability; ADR-0140 IR-2 resolution-semantics
                boundary). Recommend a light SU alignment note
                anchoring F:11's usage to those ADR determinations
                — through normal SU revision, not doctrine creation.
                F11-OQ3 (Shared Reference Lifecycle) remains the
                open owner of reference expiry/revocation/migration.
```

# RC-10 — PSU "Owns" Wording for the Registry Store

```text
Classification: SU Clarification (via PSU revision process)
Basis:          Deliverable 1
Recommendation: The PSU layer's "Lattice Core owns: Contract
                Registry" (PSU-002 L105-137) and "Registry Store —
                Responsible for: Contracts…" (PSU-006 L186-202)
                should be revised, through the normal PSU revision
                process, to distinguish persistence custody from
                definition ownership (per RC-01). PSU-006.6's own
                "Registry artefacts are persisted records. Runtime
                registries are execution projections" already
                supplies the correct vocabulary.
```

---

# Summary

```text
Authority Clarifications:  3  (RC-01, RC-02, RC-03)
ADR Clarifications:        0  — no ratified ADR requires amendment;
                               all ADR doctrine examined was found
                               internally consistent and sufficient
SU Clarifications:         2  (RC-09, RC-10)
Open Questions:            3  (RC-04, RC-05, RC-07)
No Action (records):       2  (RC-06, RC-08)
Future Concerns:           0  — no new concern space was found;
                               existing ED-29/ED-30/F10-OQ1/F10-FC8/
                               F11-OQ3 coverage is confirmed correct
```

All recommendations are advisory until actioned through the normal
authority process. Nothing in this act closes, reopens, reassigns or
reschedules any concern.
