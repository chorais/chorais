# ECOS-F:8:0 — D-3 Registry Architecture Impact Review

> Work unit: **ECOS-F:8:0** · Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> · Date: 2026-11-27. Commission question **Q3** answered: the effect of
> ADR-0151/0152/0154/0156/0157/0158/0159 upon the historical Understanding
> model.
>
> **ANALYSIS RECORD — CONSUMPTION ONLY.** The ADRs are consumed exactly as
> certified ("Accepted (Ratified)", `docs/adr/`); no ADR is redesigned,
> reinterpreted or amended. Every impact is described, classified, and
> answered for adaptation.

---

## 1. Method

For each ADR: (a) the certified position consumed, with locator;
(b) the impact on the historical Understanding model; (c) classification
of the impact; (d) whether adaptation is required. All ADR decisions
cited are ratified corpus decisions; no reinterpretation is performed.

## 2. Impact register

### 2.1 ADR-0151 — Identity

- **Certified position:** identity = `{namespace, name, version}`
  tuple, canonically `namespace/name@version` (D-1, `docs/adr/ADR-0151*` L220–249); version change = new identity, old persists, never
  rewritten (D-3); ownership by reference only (D-2); lineage
  `supersedes`/`derived_from` declared on identity-constituting events,
  loud typed failure at use, no proactive reference repair (D-4);
  retirement ≠ identity event (D-6); identity never crosses federation
  boundaries (D-7).
- **Impact on the historical model:** the flat `Id/Name/Version`
  structures of the four Understanding Registry Artefact classes and any
  candidate artefact structures (understanding-model.md L1086–1143,
  D-2 #9) have no certified rendering; identity semantics of the new F:8
  class must be born under ADR-0151.
- **Classification:** semantic replacement of the identity encoding —
  binding, structural.
- **Adaptation required:** YES — class identity posture per ADR-0151
  (D-1 §5 L-3); historical structures adapted at realisation; namespace
  selection routed as an authority decision item (ADR-0152 D-G).

### 2.2 ADR-0152 — Addressability

- **Certified position:** four layers — L1 identity / L2 reference /
  L3 locator / L4 discovery expression (D-A L273–314); `category:namespace/name@version` canonical reference rendering (D-B); locator =
  WHERE (no semantic standing), identifier = WHAT (D-C); authority
  designation references, never grants (D-C); discovery widens sources,
  resolution never widens authority scope (D-D L374–410); Resolution
  Ambiguity / Version Not Found fail closed (D-E/D-H, FF-4); discovery
  expressions never persisted as references (D-I); Fabric Scope never
  authority (D-F).
- **Impact:** the historical model's direct fabric references with no
  seam (D-2 contact F.5) are reshaped: the Understanding Artefact is
  addressed as a registry artefact and resolved exclusively through the
  Registry Seam (M6-7); understanding consumption of sources becomes
  reference-based, never embedded copy-as-authority.
- **Classification:** mechanical re-scoping of addressing with a hard
  fail-closed property (ambiguity fails closed) attached.
- **Adaptation required:** YES — seam-resolved posture (D-1 §2.2);
  typed references (IR-3 pattern, ACA-09 D-6 L404–444) for all source
  and target links; discovery expressions never become persisted
  references on the artefact.

### 2.3 ADR-0154 — Admission Governance

- **Certified position:** named pipeline `construct → ingest → validate
  → arbitrate → coerce` (D-2 L244–255), pre-resolution; the admission
  DAG SHALL NOT construct candidate sets, select, consult authority,
  evaluate compatibility or invoke capability (D-1 clarification
  L233–239); every failure typed at the earliest layer (FR-CAN-1 map,
  D-6 L321–334); fail-closed; never persisted permission records (D-4);
  compatibility-validated = admission precondition, not use-time
  evaluation (D-5); no new INV-2 gate (D-4); D-10 migration items
  authority-reserved.
- **Impact:** the historical candidate-promotion model
  (understanding-model.md L964–988) and the ECOS-F:7 Store-seam
  admission policy map onto the pipeline via ECOS-CON-ADM-01 §3; the
  Understanding Artefact class is a **new artefact class entering
  admission** and must consume certified pipeline machinery — the seam
  is not extended (ECOS-CON-ADM-01 §4 D1).
- **Classification:** admission-path re-scoping; fail-closed posture
  strengthened and unified.
- **Adaptation required:** YES — full pipeline consumption with CR-9
  delta classification (M6-5); Arbitrate has no seam equivalent —
  conformant-by-absence, any future authority-consultation need is new
  Realisation Activity (ECOS-CON-ADM-01 §4 D2), not a seam extension.

### 2.4 ADR-0156 — Discovery

- **Certified position:** discovery = candidate sets only, never
  interpretations/copies/resolutions (D-1 L212–231); discoverable ⊆
  visible; discoverable-but-not-visible prohibited; Unavailable ≠
  Denied (D-2); canonical pipeline Governance Filter → Collection Filter
  → Discovery Execution → Candidate Set; governance first, fail-closed,
  monotonic narrowing, Filter Trail provenance, verbatim reference
  carriage (D-3); **no expression grammar adopted** (D-5 L334–337);
  federated exchange carries references + provenance only (D-4); no new
  failure classes (D-7).
- **Impact:** the historical discovery-as-retrieval and
  materialised-cache/ranking surfaces (engram-model.md L1313–1331,
  D-2 #23) and decay-influenced discovery ranking (F:5.10 L1184–1198)
  cannot be consumed unchanged; Understanding consumption of discovery
  is confined to candidate-set inputs; no discovery runtime or grammar
  may be constructed by ECOS-F:8 (GC-12/GC-13).
- **Classification:** prohibition-aligned confinement of historical
  retrieval optimism; ECOS-F:6 surfaces layer-compatible
  (ECOS-CON-DIS-01 §3, HIGH behavioural confidence).
- **Adaptation required:** YES — discovery consumption posture per D-5
  §4 and ECOS-CON-DIS-01 D2 classification discipline; no extension of
  `internal/discovery` into ADR-0156 layer semantics without a fresh
  commission (ECOS-CON-DIS-01 §4 D2).

### 2.5 ADR-0157 — Trust & Provenance

- **Certified position:** Layer A = authority-claim acceptance at the
  boundary (admission-side); Layer B = use capability via INV-2, local
  and sovereign, never propagated (D-1..D-3); outputs are
  conditions-not-records; evaluated never propagated (D-2); **PR-1..PR-6
  canonical chain** (D-4 L287–316: PR-1 Authority Origin, PR-2 Authority
  Domain, PR-3 Lineage, PR-4 Evidence, PR-5 Delegation, PR-6 Integrity
  Context); carriage floor TR-5/CL-9, unanswerable element = FF-9 fail
  closed (D-5); provenance preserved-and-extended, never replaced (D-6);
  trust verdicts/grants/interpretations/acceptance decisions MUST NOT
  travel as provenance; carried provenance ≠ trusted provenance (D-5
  clarification); read-only consumption, favourable provenance never
  writes a trust outcome (D-6); no registry-scope Trust Posture Record;
  no serialization format adopted (D-11).
- **Impact:** the highest-priority historical contacts collapse:
  stored Engram trust metadata (engram-model.md §15 L749–775), trust-
  keyed governance thresholds (governance-model.md §10 L543–563) and
  KF provenance/authority/confidence level vocabularies
  (knowledge-foundations.md L143–204) are superseded by the two-layer
  + PR-chain model (D-2 #19/#21/#22). The ECOS-F:7 TRUST-USE-DECISION
  is confirmed and subsumed as Layer B (ECOS-CON-TRUST-01 §3).
- **Classification:** semantic replacement of stored trust and
  discretionary provenance by certified evaluation-at-use + canonical
  provenance carriage.
- **Adaptation required:** YES — PR-1..PR-6 carriage floor with CR-5
  monotonicity (M6-4); Layer-B-only consumption (M6-8); unanswerable
  provenance elements fail closed (FF-9) — partial lineage never lowers
  the carriage floor (D-2 #17).

### 2.6 ADR-0158 / ADR-0159 — Family Governance / Federation (structural)

- **Certified position:** structural family/federation governance;
  establish nothing themselves; membership never implies trust or
  authority (skimmed; both ratified).
- **Impact:** none on the F:8 class beyond inherited constraints: the
  artefact's identity never crosses federation boundaries (ADR-0151
  D-7) and any future federated exchange of understanding would carry
  references + provenance only, never trust verdicts or interpretations
  (ADR-0156 D-4 / ADR-0157 D-5). No federation runtime is authorised
  (GC-14).
- **Classification:** no governance significance for ECOS-F:8 beyond
  the recorded inheritance.
- **Adaptation required:** NO (inheritance only).

## 3. Consolidated verdict

| ADR | Impact class | Adaptation |
|---|---|---|
| ADR-0151 | Semantic replacement of identity encoding | Yes (class identity posture; namespace = authority item) |
| ADR-0152 | Addressing re-scope + fail-closed ambiguity | Yes (seam-resolved; typed references) |
| ADR-0154 | Admission-path re-scope onto named pipeline | Yes (CR-9-classified pipeline consumption) |
| ADR-0156 | Confinement to candidate sets; retrieval optimism superseded | Yes (consumption posture; D2 discipline) |
| ADR-0157 | Replacement of stored trust + discretionary provenance | Yes (PR-1..PR-6 floor; Layer-B only) |
| ADR-0158/0159 | Inheritance only | No |

No impact requires redesign of any ADR; every adaptation is on the
historical/ECOS side of the contact, consistent with the reconciliation
records' "compatible layers, not competing admissions" posture
(ECOS-CON-ADM-01 §5 L62–66).

*End of D-3.*
