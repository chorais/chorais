# WSF-D4 — Knowledge Exchange Matrix

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P2 — Knowledge Exchange Model
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P2
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** KEM (F:11) §3–§19; OPM (F:12) §2, §3, §14; DFM (F:10) §6, §11; WSF-D1/D2 (same directory). Locators as in WSF-D1 §2.

## 1. Purpose

Answers the WSF-P2 core question — *What moves? Between whom? Under which governance?* — by defining how understanding, knowledge, evidence, governance signals and operational state move across service and lattice boundaries, as **traceable knowledge exchange** (ADDENDUM §6: "The objective is not merely communication. The objective is: Traceable Knowledge Exchange").

## 2. Foundational Exchange Doctrine (KNOWN)

1. **Governance first** — "Knowledge Exchange is controlled by governance. Topology alone never grants access" (KEM §4 F:11.2). The existence of connectivity does not imply visibility, subscription, discovery, exchange or federation rights (KEM §4 Exchange Rule).
2. **Artefacts are first-class and addressable** — assertions, relationships, engrams and collections are exchangeable artefacts; exchange preserves artefact identity wherever practical (KEM §5 F:11.3).
3. **Provenance is preserved and extended, never replaced** — "Imported artefacts extend provenance. Imported artefacts do not replace provenance" (KEM §10 F:11.8 Exchange Rule). Candidate provenance elements: originating lattice, originating mesh, originating author, confidence, evidence, governance metadata, lineage (KEM §10).
4. **Understanding consumes imported knowledge, not remote dependencies** — the Known-As-At-Creation principle: engrams must not maintain remote assertion/relationship/engram references as runtime dependencies (KEM §9 F:11.7 Rules). Benefits of record: resilience, offline operation, governance simplicity, GDPR compliance, reduced coupling.
5. **Imported understanding remains locally governed** — imported engrams remain subject to trust, governance, review and re-evaluation within the receiving lattice (KEM §7 F:11.5 Governance Principle).
6. **Collection visibility ≠ artefact visibility** — these are independent governance decisions (KEM §6 F:11.4 Finding).

## 3. Exchange Modes × Artefacts Matrix

Exchange modes of record (KEM §14 F:11.11): Import · Shared Reference · Subscription · Mirror · Federation. Per-mode relationship of record (F:11.20 Finding): "Subscription provides awareness. Import provides independence. Shared references provide governed visibility. Mirror provides survivability. Federation provides trusted service cooperation."

| Artefact ↓ / Mode → | Import | Shared Reference | Subscription | Mirror | Federation |
|---|---|---|---|---|---|
| Assertion | Full — independent lifecycle + local re-evaluation (KEM §14 Import) | Governed visibility; revocable; source-governed (KEM §14 Shared Reference) | Event / +metadata / +artefact by trust level (KEM §14 Trust-Sensitive Delivery) | Operational replication target (KEM §14 Mirror) | Governed via agreement (KEM §14 Federation) |
| Relationship | Importable with endpoints resolved locally (identity preserved, KEM §5) | Reference to source relationship | Change awareness (Created/Updated/Retired/Governance/Confidence events, KEM §16) | Aligned estates (KEM §14) | Agreement-scoped |
| Engram | Export/Import/Subscribe/Mirror/Review operations of record (KEM §7 Candidate Operations); remains subject to local trust/governance/review post-import | Governed visibility without duplication | Awareness of engram change; freshness is OQ (F11-OQ7, open) | Survivability replication | Agreement-scoped; bridge-lattice preferred cross-org (KEM §15 Bridge Lattice) |
| Collection | Exposed/subscribed/mirrored/federated independently of contents (KEM §6 Candidate Operations) | Collection visible, contents may stay restricted (KEM §6 Result) | Collection subscription with future activity visible per governance rules (KEM §16) | Aligned estates | Agreement-scoped |
| Governance signals | Retention/exchange/federation policies travel as governance metadata within artefact provenance (KEM §10) | Source governance continuously applies | Governance Changed event type (KEM §16) | Policy state mirrored (OPM §6 Exchange Snapshot) | Alignment levels §4 below |
| Operational state | Not exchanged (regenerable, OPM §4 Tier 3/4) | Not exchanged | Not exchanged | Exchange state mirrored (OPM §6) | Not exchanged |

**Delivery levels are trust-determined (KEM §14):** Low Trust → Event Only; Medium Trust → Event + Metadata; High Trust → Event + Artefact. Subscriptions never bypass authorisation — the pull path is Receive Event → Request Artefact → Governance Validation → Delivery (KEM §16 Pull Model Principle).

## 4. Exchange Governance Model

### 4.1 Governance Alignment Levels (KEM §15 F:11.12)

| Level | Name | Permits | Principle |
|---|---|---|---|
| 0 | No Trust | No exchange, no federation, no discovery, no subscription | Deny by default |
| 1 | Governance Equivalence | Full mode set under a shared posture | "Agreement Through Equivalence" |
| 2 | Governance Mapping | Exchange via explicit translation (e.g. Confidential ↔ Internal) | "Agreement Through Mapping" |
| 3 | Governance Negotiation | Capabilities negotiated to the intersection | "Agreement Through Intersection" |

### 4.2 Exchange Agreements (KEM §19 F:11.16)

Federation and exchange operate under recorded agreements (types and contents per KEM §19), with breach behaviour and termination defined in the agreement (KEM §19 Breach Behaviour, Agreement Termination). Trust levels and their influence on exchange are of record (KEM §18 F:11.15). Provenance exchange has minimisation and restriction candidates (KEM §17 F:11.14: imported provenance extends; restricted provenance candidate elements apply where governance demands).

### 4.3 Cross-Organisational Exchange (KEM §15 Bridge Lattice)

The Bridge Lattice is the preferred pattern for cross-organisational federation (KEM §15 F:11.22 Finding): primary lattices remain autonomous; knowledge intended for exchange is published into the bridge with an explicit exchange posture. Ownership of bridge lattices remains an open question of record (F11-OQ6).

### 4.4 WS-F Governance Obligations Carried Forward

Every exchange pathway in §3 must, at reference-fabric time (WSF-P5/WSF-D7), be exercisable with a governance gate in front of it (AC-WSF-4, AC-WSF-10). Non-goal guard: no exchange pathway is defined for performance or infrastructure reasons (commission §10).

## 5. Knowledge Lifecycle Model (exchange-integrated)

The knowledge lifecycle of record (OPM §3 F:12.2: Active → Ageing → Decaying → Review → Archive → Rehydrate or Delete) integrates with exchange as follows:

```
Source lattice lifecycle            Exchange event              Receiving lattice lifecycle
Active ────────────────→ export/import ────────────────→ Active (Known-As-At-Creation)
Ageing/Decaying ────────→ subscription awareness ─────→ local re-evaluation candidate
Review ─────────────────→ governance decision ─────────→ remain active / confidence change / archive
Archive ────────────────→ NOT exchanged (KEM §6 of OPM F:12.6: archived artefacts leave discovery/understanding/subscriptions/re-evaluation)
Rehydrate ──────────────→ re-enters active fabric ─────→ re-exchangeable per governance
Delete ─────────────────→ not exchanged ──────────────→ dark-tier proof only (OPM §11)
```

Rules of record:

1. **Archive removes exchange eligibility** — archived artefacts no longer participate in "Discovery, Understanding, Subscriptions, Re-Evaluation, Placement unless rehydrated" (OPM §7 F:12.6 Archive Principle). Exchange therefore tracks the lifecycle: no exchange path may resurrect an archived artefact except through governed rehydration.
2. **Exchange re-evaluation mirrors mesh re-evaluation** — candidate outcomes on receiving imported knowledge: Accepted · Enriched · Contradictory · Governance Review · Understanding Review (KEM §12 F:11.10; DFM §6 pipeline). Contradiction produces contradiction relationships (Contradicts/Challenges/Supports/Corroborates/Supersedes/Refines, DFM §6), never silent correction.
3. **Confidence evolves locally** — imported confidence is preserved in provenance but the receiving lattice owns its local confidence evolution (KEM §10; OPM §4 Tier 2 principle: a regenerated engram is not guaranteed identical — drift detection remains F12-OQ5, open).
4. **Exchange events are lifecycle signals** — event types Created/Updated/Retired/Governance Changed/Confidence Changed (KEM §16) map 1:1 onto lifecycle transitions, keeping exchange traceable to the lifecycle of record.

## 6. Open Decisions

| ID | Decision | Options | Decision authority |
|---|---|---|---|
| WSF-D4-OD1 | Trust-scoring model for delivery levels (F11-OQ8 open) | (a) binary trust classes for reference fabric; (b) graded scoring | ECOS Authority |
| WSF-D4-OD2 | Imported-engram freshness policy (F11-OQ7 open) | (a) freshness metadata only; (b) expiry-driven re-evaluation triggers | ECOS Authority |
| WSF-D4-OD3 | Exchange event taxonomy finalisation (F11-OQ5 open) | (a) adopt KEM §16 example set as canonical; (b) extend | ECOS Authority |

## 7. AC Traceability (contributions)

- AC-WSF-4 (knowledge-exchange pathways defined) — §3 matrix, §4 governance model.
- AC-WSF-5 groundwork (interactions traceable) — provenance extension doctrine §2.3; event-lifecycle mapping §5.4.
- AC-WSF-6 groundwork (cross-service lineage) — §2.3, §5.1; completed in WSF-D3.
- AC-WSF-10 groundwork (reviewer explainability) — mode/relationship definitions §3 + F:11.20 Finding quoted.
- AC-WSF-3 (governance responsibilities) — §4 model.
