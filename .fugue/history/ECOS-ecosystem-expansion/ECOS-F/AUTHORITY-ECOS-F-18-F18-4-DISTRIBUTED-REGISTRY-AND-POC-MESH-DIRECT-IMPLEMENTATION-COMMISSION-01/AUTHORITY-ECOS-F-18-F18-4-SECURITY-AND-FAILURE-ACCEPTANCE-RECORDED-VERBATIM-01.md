# F18-4 SECURITY AND FAILURE ACCEPTANCE — RECORDED VERBATIM (2026-12-24)

Record of: Authority Instrument 5 **AUTHORITY-ECOS-F-18-F18-4-SECURITY-AND-FAILURE-ACCEPTANCE-01** (ISSUED / BINDING / OPERATIVE), received this session in the "ECOS-F:18 Authority Package — F18-3 GREEN Acceptance and F18-4 Direct Implementation Release" and transcribed below verbatim and complete. Companion recordings in this directory: Instrument 2 (commission), Instrument 3 (acceptance checklist), Instrument 4 (test matrix).

---

# INSTRUMENT 5 — AUTHORITY-ECOS-F-18-F18-4-SECURITY-AND-FAILURE-ACCEPTANCE-01 (VERBATIM)

INSTRUMENT 5
AUTHORITY-ECOS-F-18-F18-4-SECURITY-AND-FAILURE-ACCEPTANCE-01

Status: ISSUED / BINDING / OPERATIVE

20. Mandatory threat model

Zed shall model and test:

Threat	Required treatment
TM4-01	Malicious registry publisher
TM4-02	Forged registry record
TM4-03	Stale revision replay
TM4-04	Revoked-record resurrection
TM4-05	Peer identity spoofing
TM4-06	Trust-source spoofing
TM4-07	Delegation escalation
TM4-08	Cross-node principal confusion
TM4-09	Registry discovery treated as authority
TM4-10	Partition-induced stale trust
TM4-11	Duplicate-message side effects
TM4-12	Out-of-order synchronisation
TM4-13	Registry poisoning
TM4-14	Secret leakage
TM4-15	Resource exhaustion
TM4-16	Unsafe recovery after partition
TM4-17	Unauthenticated Mesh enrolment
TM4-18	Governance refusal bypass

Each threat requires:

Preconditions.
Trust boundary.
Attack scenario.
Mitigation.
Executed negative test.
Residual severity.
Successor disposition.

No unresolved HIGH/CRITICAL risk on implemented surfaces is compatible with GREEN.

21. Required deliverables
Deliverable	Required content
F18-4-D1	Entry baseline, contract map and threat model
F18-4-D2	Registry model, publication and lifecycle evidence
F18-4-D3	Discovery, synchronisation and conflict evidence
F18-4-D4	Three-node PoC Mesh implementation evidence
F18-4-D5	Distributed delegation, trust and governance evidence
F18-4-D6	Partition, recovery and failure-injection evidence
F18-4-D7	Security-negative test ledger
F18-4-D8	Full regression and baseline reconciliation
F18-4-D9	Acceptance gates and checklist crosswalk
F18-4-D10	Preservation, commits and successor obligations
F18-4-D11	Final milestone return and Authority STOP

Deliverable total: 11.

---

RECORDING NOTE (executor, additive): transcribed verbatim and complete; nothing above modified. The Authority signature for this package ("Signed: figurativelycthulhu") appears once at the package disposition after §24, recorded in the Instrument 2 file of this directory together with the package-level closing sections (§22 regression baseline, §23 STOP conditions, §24 recording and direct-execution instructions, FINAL AUTHORITY DISPOSITION and the commission design rationale), whose continuous section numbering (§7..§24) the package carries across its instrument boundaries. TM4-01..18 each require executed negative tests; no unresolved HIGH/CRITICAL residual on implemented surfaces is compatible with GREEN.
