# ECOS-F-12-3-execution-record
## Addressing and Discovery Determination Work Unit · ECOS-F:12:3

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Commission: AUTHORITY-ECOS-F-12-3-COMMISSION-01

Executor: Zed (Fugue executor role)

Record class: **Execution record.** Documentation-only work unit; zero code change.

---

## 1. Inputs Consumed

Mandatory inputs per commission:

| Input | Consumption |
|---|---|
| DT-1, DT-2, DT-6 (:12:1 determinations) | Fully consumed; governing frame; re-tested at AKS-2/AKS-4 (AC-12-3-10: unviolated) |
| N-1, N-2, N-5 (:12:1 node model) | Fully consumed; N-2 admission discipline applied to the Addressable Knowledge Space (AKS-2); N-5/W-1 presentation-class discipline applied (AM-5, AKS-4) |
| DT-7 (D-4-vs-L3 disambiguation) | Consumed; locator semantic-standing posture (AM-2) |
| TD-1 .. TD-7R (Annex D v2) | Consumed; bare-word "topology" ban observed (AD-12-1-R5); TD-7R applied at AKS-6 |
| AS-1..AS-4 (:12:2 addendum findings) | Fully consumed per SD-12-2-R2; basis of AKS-1/AKS-2 |
| VD-1..VD-3 (:12:2 addendum findings) | Fully consumed per SD-12-2-R3; confirmed at the addressing layer (VG-4) |
| TR-4 (visibility-first vs addressing-derived discovery) | Fully consumed; RESOLVED (DM-2 — visibility-first adopted; review-ready) |
| TR-10 (positive authority-attribution gap; Priority Review Item) | Consumed; addressability-layer disposition delivered (AA-5); where-authority-lives statements in every determination section of d1..d5 |
| TR-13 (digest-depth obligation, FL-C-1) | Consumed; discharged for this work unit (VG-5); standing discipline continues |
| C-6 (contradiction register) | Fully consumed; RESOLVED (AM-7; review-ready) |
| C-7 (contradiction register) | Fully consumed; RESOLVED-BY-RECONCILIATION (AA-4; reconciliation record located: ADR-0151 D-5) |
| C-8 (contradiction register) | Fully consumed; RESOLVED-BY-LAYER-SEPARATION (VG-3; review-ready) |
| ADR-0152 (addressability model, D-A..D-K) | Fully consumed at ratified grade (d1 throughout; D-F/D-G at AKS-4; D-J at DM-1/DM-2; D-D at AM-4/AA-1) |
| ADR-0151 (registry identity model) | Fully consumed at ratified grade (AM-1/AM-7/AM-8; D-2/D-5/D-7 at AA-1/AA-3/AA-4) |
| ADR-0133 (visibility model) | Fully consumed (DM-1/DM-3/DM-4/DM-6; VG-1/VG-2) |
| ADR-0129 (fabric model) | Fully consumed (DM-1 monotonic narrowing; DM-3 per-node fail-closed visibility) |
| ADR-0130 (exchange model) | Fully consumed (DM-7 provenance; DM-10 cross-fabric; AA-2) |
| IA-02 (reference contract, candidate grade) | Fully consumed (AM-1/AM-2/AM-8; VG-2 AccessDenied posture; VG-3 verification states) |
| IA-03 (addressability contract, candidate grade) | Fully consumed (AM-2/AM-3/AM-5/AM-8; AKS-1 namespace behaviour; O4/O5 → IA-09 untouched) |
| IA-04 (query/discovery contract, candidate grade) | Fully consumed (DM-5 rendering; DM-9 access-control observation) |
| Discovery Model (F:9 estate) | Fully consumed (DM-1 chain; DM-6 Discovery Scope F:9.2; DM-8 F:9.6/§18) |
| Collection Model (F:8 estate) | Fully consumed (DM-8: F8-D7 retained, F8-D9 → :12:4, §9 strong reading not adopted) |
| Knowledge Exchange Model (F:11 estate) | Fully consumed (DM-10; F11-FC12 recorded as :12:4/:12:6 input) |
| Registry Identity Addressability Analysis (RIA baselines) | Fully consumed (RIA-03/04/05/07/08/10 dispositions: 03/04/07/08/10 confirmed; 05 not adopted — AM-7) |
| RegistryHub Topology Analysis | Consumed; fenced posture recorded as :12:4 input only (AM-6) |
| Registry Families Analysis | Consumed; registry-family questions fenced for :12:4 |

Supporting estate consumed:

- Commission AUTHORITY-ECOS-F-12-3-COMMISSION-01 (AC-12-3-1..10 mapped in d6 §2; RG-12-3-A..G answered in d6 §3; restriction compliance in d6 §7).
- Charter ECOS-F-12-CHARTER-DRAFT-02 (§5.2 :12:3 ownership row; §5.3 gates; Annex C routing C-6/C-7/C-8; Annex D).
- :12:0 review act (AD-12-0-R2 closure discipline; AD-12-0-R4 bindings C-6/C-7/C-8 → :12:3; AD-12-0-R7 TR-10 Priority Review Item) and :12:1/:12:2 review acts (governing inheritance).
- :12:2 review addendum (`ECOS-F-12-2-review-addendum-addressable-spaces.md`) — AS-1..AS-4, VD-1..VD-3, RB-1 (RBAC → GOV, no F:12 ownership — observed at VG-1/VG-4).

## 2. Governing-Question Answers (AQ-1 .. AQ-13)

| Question | Answer | Where |
|---|---|---|
| AQ-1 What is an address? | Locator-plane operational expression of reachability; non-authoritative | AM-2 |
| AQ-2 Identity/Reference/Locator/Discovery-Expression relationship | Four-layer model with fixed conversion rules; FR-CAN-1 failures only | AM-1/AM-8 |
| AQ-3 What constitutes an Addressable Knowledge Space? | Composition: designation + scope context + namespace path + discovery scope bounds + collection-derived visibility filters | AKS-1 |
| AQ-4 Does it become first-class? | NO — composition presenting as derived named view | AKS-2/AKS-3 |
| AQ-5 Addressability/visibility/governance relationship | Separate concerns; interaction governed by ratified instruments | VG-1/VG-2 |
| AQ-6 Discovery without visibility? | NO — fail-closed at every contributing node, never delegated | DM-3 |
| AQ-7 Visibility without discovery? | YES — visibility is not a pipeline stage | DM-4 |
| AQ-8 Architectural role of Fabric Scope | Locator-layer context, never authority, never a discovery scope | d1 AM-1/AM-5; DM-6 note |
| AQ-9 Collection-derived visibility × discovery | Optional accelerator, never mandatory boundary; strong §9 reading not adopted | DM-8 |
| AQ-10 Representation without violating DT-1/DT-2/DT-6 | Locator-layer scoping composition; examples decomposed onto ratified layers | AKS-4 |
| AQ-11 Authority implied by addressing? | None beyond designation-by-reference; delegation = authority act | AM-4/AA-1 |
| AQ-12 Authority implied by discovery? | None — cannot self-authorise; scope binds evaluation | AA-2 |
| AQ-13 Who issues identities? | Posture determined (exists by declaration; no issuer architecturally required); positive mechanics deferred (ADR-0151 D-5; F10-OQ1/FC8; GOV) | AA-3/AA-4 |

## 3. Restrictions Observed (commission §10)

- No registry architecture determination (fenced at AM-6; RegistryHub/scheme routing/IA-03 O4-O5 recorded as :12:4 inputs only).
- No collaboration-boundary determination (elevation routed to :12:5 at AKS-5).
- No federation determination (fenced at DM-10) and no mesh determination (TR-1 untouched).
- No F:13 posture determination (handoffs recorded at :12:8/F:13 only).
- Protected-concept Topology untouched (quarantine continues per AD-12-1-R1/RF-12-1-12).
- No implementation of addressing or discovery — documentation-only, zero code, Lattice `56e0536` clean.
- DT-1/DT-2/DT-6 unviolated; no pause lifted; Register untouched (Revision 14); no new record class.
- All contradiction closures review-ready only (AD-12-0-R2): C-6, C-7, C-8 close solely via AUTHORITY-ECOS-F-12-3-REVIEW-01.

## 4. Posture

Status at completion of execution: **ECOS-F:12:3 EXECUTED — deliverables D-1..D-6 and this execution record filed; all determinations, dispositions and tension updates review-ready and ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts** (charter §5.3; AD-12-0-R2).

Assumption status after :12:3: AC-2 (sub-lattice nodehood) DETERMINED NEGATIVE at :12:2 (unchanged); AC-1/TR-1 OPEN → :12:7; AC-3 (identity issuance follows authority-boundary structure) addressed at the posture layer by AA-3/AA-4 (apophatic confirmed; positive mechanics deferred); AC-4 (registry architecture aligns with authority topology) UNPROVEN → :12:4; AC-5 (positive authority attribution consistency) UNPROVEN → :12:5/:12:7. No downstream unit may assume any open assumption true (SD-12-1-R3).

Propagation: session log §18; DECOR dated entry + staging-mirror re-promotion; INDEX refresh 136.

## 5. Successor Direction

Successful completion permits AUTHORITY-ECOS-F-12-3-REVIEW-01. Subject to review outcome, the next eligible activity is AUTHORITY-ECOS-F-12-4-COMMISSION-01 (Registry Architecture Review), which shall consume the :12:4 handoff items recorded in d6 §4.
