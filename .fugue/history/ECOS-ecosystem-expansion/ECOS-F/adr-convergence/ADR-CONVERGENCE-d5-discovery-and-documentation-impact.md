# ADR-CONVERGENCE-d5 — Discovery & Documentation Impact

**Deliverable:** D-5 of 6 · Analysis-only.
**Question answered:** would the current documentation–discovery estate retrieve Current Doctrine, Superseded Doctrine, Conflicting Doctrine, or Mixed Doctrine for each F:12-determined plane?

---

## 1. Retrieval Model Assessed

Discovery surfaces that read `docs/adr/` (docs site, agent context bundles per ADR-0066/0072, discovery skills over the corpus) plus the `.fugue/` governance estate and shared-understanding records. A query for any F:12 plane subject (e.g. "what is a registry", "how does discovery work", "what is mesh") currently traverses:

1. Legacy ADR bands (0001–0099) — oldest doctrine, highest rank for exact-title matches.
2. The ratified knowledge-fabric chain (0115–0144).
3. The registry model corpus (0151–0159).
4. Governance history records (Tranche-12 estate) — outside `docs/adr/`, weaker retrieval presence.
5. Candidate-grade shared-understanding records (`distributed-fabric-model.md` etc.).

## 2. Per-Plane Retrieval Assessment

| Plane (query subject) | Would retrieve | Doctrine class | Risk |
|---|---|---|---|
| Registry — "what is a registry" | 0001–0009 (Proposed, legacy), ADR-0093 (host-owned framing), ADR-0097 (RegistryHub), ADR-0121, ADR-0151–0159 | **Mixed** | Two registry doctrines surface: legacy Proposed core vs REG-1 meaning-plane definition. Legacy rank advantage makes superseded framing likely to outrank current. |
| Addressing/discovery | ADR-0095–0099, 0126–0129, 0131, 0152/0153/0156 | **Mixed** | DM chain and AM four-layer model exist only in the history estate; no promoted record states them. Discovery-first phrasings in 0126/0129 predate AD-12-3-R1. |
| Federation | 0008, 0046 (Superseded ADR), 0047–0052, 0130, 0134, 0135, 0155 | **Conflicting/Mixed** | 0008 (not marked superseded) and 0046 (marked) both surface for title-matched queries; 0046 header says superseded but body remains retrievable. |
| Collaboration | ADR-0130, 0134, 0135; XE estate only in history | **Current-adjacent** | Collaboration model (CB-1..7, instruments I-1..I-8) not present in corpus at all — retrieval yields exchange/federation mechanisms only; collaboration-as-distinct-doctrine invisible. |
| Mesh | ADR-0132, 0142, 0143, 0144 | **Mixed** | "Mesh" used in three senses across the corpus (re-evaluation scope, fabric instance, membership). MD-1's binding definition is history-only. MD-2.11-era F10-OQ3 standings conflict with ADR-0144 (see §3). |
| Topology / authority | ADR-0092, 0112, 0124, 0142 | **Mixed** | Authority vocabulary scattered and pre-DT-1; no corpus record states "topology = authority-boundary structure". |
| Lattice 1.0 | Nothing in corpus | **Current-absent** | The definition of the system itself exists nowhere in the promoted plane. |

## 3. Conflicting-Doctrine Findings (priority-ordered)

**CF-1 — DF-C/F10-OQ3/ADR-0144 vs :12:7/:12:8 records.** ADR-0144 (Ratified 2026-11-13) resolves F10-OQ3..OQ6; the accepted :12:8-d3 record classifies DF-C as uncommissioned/pause-listed and routes OQ3..OQ6 to future-programme, consuming candidate-grade standings (`distributed-fabric-model.md` L4225–4418) instead of the ratified plane; :12:7-d6 carries the same accounting. Retrieval by "F10-OQ3" or "re-evaluation deployment" yields **two authoritative-looking answers**. Doctrinally compatible (placement exercises no authority either way); records-hygiene conflict. → Correction note routed to Authority/GOV (D-2 §5); CONV-05 carries the reconciliation pointer.

**CF-2 — Legacy registry core vs REG estate.** 0001–0009 (mostly *Proposed*) define registry/visibility/versioning on a pre-REG-1 basis; ADR-0151–0159 + REG-1..REG-18 are current. A "registry" query returns both with legacy records ranking high on title match.

**CF-3 — Federation-readiness pair.** 0008 and 0046 are the same title under two numbers; 0046 is header-marked superseded, 0008 is not. Both predate FED-1/FD-1..FD-4.

**CF-4 — Duplicate numbers/titles degrade skill grounding.** 0064×2, 0093×3, 0006/0014, 0008/0046 — discovery skills citing "ADR-0064" or "ADR-0093" are ambiguous without filename completion.

**CF-5 — Candidate-grade shared-understanding standings treated as current.** `distributed-fabric-model.md` still shows F10-OQ3 Deferred/Unassigned despite ADR-0144 (same root as CF-1); other shared-understanding records may carry similar stale standings consumed by :12:8. General rule surfaced: **history and analysis estates must not be treated as doctrine retrieval surfaces without ratified-plane verification** — this is the root cause of CF-1.

## 4. Where Convergence ADRs Are Necessary

Without CONV-01..CONV-06, every plane row in §2 stays Mixed or Conflicting indefinitely, and F:13's certification work (per FE-1..FE-4) would inherit the same retrieval ambiguity the F:12 estate was built to eliminate. With them:

- CONV-01 resolves the topology/authority mixed-doctrine row.
- CONV-02 makes the AM/DM estates corpus-retrievable and re-anchors 0095–0099/0126–0129.
- CONV-03 is the single highest-value record: it retires legacy registry doctrine by pointer and unifies 0151–0159 under REG-1..REG-18.
- CONV-04 retires the federation-readiness pair cleanly and gives collaboration a corpus home.
- CONV-05 binds "mesh" to one definition and carries the CF-1 reconciliation.
- CONV-06 gives "Lattice 1.0" a retrieval target and serves as the F:13 entry citation.

## 5. Documentation Estate Impact

- `docs/adr/README.md` navigation list should (post-authorisation) add a "Governing Doctrine (Convergence)" section pointing at CONV-01..06 — the single highest-leverage documentation change; until then the README's flat list surfaces legacy and current doctrine with equal weight.
- Supersession markers: 0008 needs the same `# Superseded ADR` header treatment 0046 already has (pointer to CONV-04); 0014 already marked. Legacy registry core records need convergence pointers rather than rewrites (information-preservation rule from D-4 Q5).
- The ten status-placement anomalies (D-1 §2.4) are a minor retrieval drag; not blocking.
- History-estate linkage: each convergence ADR should cite its Tranche-12 review act by path so discovery skills can traverse ADR → authority act without leaving the corpus.

## 6. Verdict

Current state: **Mixed/Conflicting retrieval on four of six planes; two planes (collaboration, Lattice 1.0 definition) absent from the promoted corpus entirely.** The convergence set fixes all six rows with six records and three hygiene acts (0008 marker, legacy-core pointers, CF-1 correction note). No content rewrite required anywhere — all fixes are additive pointers or authority-recorded corrections.
