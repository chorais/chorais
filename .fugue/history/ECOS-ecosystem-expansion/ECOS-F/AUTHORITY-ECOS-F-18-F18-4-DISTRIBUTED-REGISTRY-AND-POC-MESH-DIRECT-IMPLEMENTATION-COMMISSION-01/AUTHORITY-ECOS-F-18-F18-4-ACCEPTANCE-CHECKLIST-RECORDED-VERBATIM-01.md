# F18-4 ACCEPTANCE CHECKLIST — RECORDED VERBATIM (2026-12-24)

Record of: Authority Instrument 3 **AUTHORITY-ECOS-F-18-F18-4-ACCEPTANCE-CHECKLIST-01** (ISSUED / BINDING / OPERATIVE), received this session in the "ECOS-F:18 Authority Package — F18-3 GREEN Acceptance and F18-4 Direct Implementation Release" and transcribed below verbatim and complete. Companion recordings in this directory: Instrument 2 (commission), Instrument 4 (test matrix), Instrument 5 (security and failure acceptance).

---

# INSTRUMENT 3 — AUTHORITY-ECOS-F-18-F18-4-ACCEPTANCE-CHECKLIST-01 (VERBATIM)

INSTRUMENT 3
AUTHORITY-ECOS-F-18-F18-4-ACCEPTANCE-CHECKLIST-01

Status: ISSUED / BINDING / OPERATIVE

12. Mandatory acceptance gates

28 acceptance gates are established.

Gate	Requirement
F18-4-AC-01	Accepted predecessor baselines verified
F18-4-AC-02	Registry model preserves identity and provenance
F18-4-AC-03	Registry publication requires governed authority
F18-4-AC-04	Registry expiry and revocation enforced
F18-4-AC-05	Registry integrity validation enforced
F18-4-AC-06	Discovery does not create authority
F18-4-AC-07	Unknown/untrusted publishers refused
F18-4-AC-08	Synchronisation authenticated and bounded
F18-4-AC-09	Duplicate and stale updates handled safely
F18-4-AC-10	Conflicting records deterministically dispositioned
F18-4-AC-11	Revocation propagation and anti-rollback demonstrated
F18-4-AC-12	Three-node Mesh established over real test boundaries
F18-4-AC-13	Node identities and credentials isolated
F18-4-AC-14	Peer trust and attestation enforced
F18-4-AC-15	Unauthorised peer refused
F18-4-AC-16	Revoked peer refused
F18-4-AC-17	Cross-node delegation validated
F18-4-AC-18	Effective-authority intersection preserved
F18-4-AC-19	Local governance refusal precedence preserved
F18-4-AC-20	Cross-node attribution complete
F18-4-AC-21	Network partition fails safely
F18-4-AC-22	Recovery revalidates identity, trust and authority
F18-4-AC-23	Duplicate/out-of-order messages cannot create unsafe state
F18-4-AC-24	Secrets excluded from registry, logs and replay
F18-4-AC-25	Security-negative and threat-model tests pass
F18-4-AC-26	Existing F18-1/F18-2/F18-3 regression preserved
F18-4-AC-27	Protected surfaces, pauses and scratch preserved
F18-4-AC-28	Complete evidence return and Authority STOP

GREEN rule

F18-4 GREEN requires:

28/28 acceptance gates PASS.
All mandatory security-negative tests PASS.
All seven implementation-stage checkpoints complete.
Three-node authenticated Mesh demonstrated.
No unexplained regression.
No unmitigated HIGH/CRITICAL risk on implemented surfaces.
No unauthorised protected-surface change.
Complete evidence and preservation return.

No gate may pass solely because its design document exists.

13. Implementation checklist

Checklist: ECOS-F18-F18-4-IMPLEMENTATION-CHECKLIST-01

Entry and design
CK-01 Verify F18-0 through F18-3 accepted baselines.
CK-02 Verify CLI/CI-2 acceptance.
CK-03 Reconcile F18-3 matrix-count discrepancy.
CK-04 Reconcile accepted WS-I registry contracts.
CK-05 Reconcile MSS-01..10 and WS-B-3.
CK-06 Inventory existing registry and Mesh interfaces.
CK-07 Establish three-node test topology.
CK-08 Produce distributed-systems threat model.
CK-09 Record preservation baseline.
Registry lifecycle
CK-10 Implement registry record contract.
CK-11 Implement governed publication.
CK-12 Implement record integrity validation.
CK-13 Implement expiry.
CK-14 Implement withdrawal and revocation.
CK-15 Implement discovery and resolution.
CK-16 Implement provenance.
CK-17 Prevent authority creation through discovery.
Synchronisation
CK-18 Implement authenticated synchronisation.
CK-19 Implement version-aware updates.
CK-20 Implement duplicate suppression.
CK-21 Implement stale-update rejection.
CK-22 Implement conflict detection.
CK-23 Implement deterministic conflict disposition.
CK-24 Implement revocation propagation.
CK-25 Implement anti-rollback safeguards.
Mesh
CK-26 Implement explicit node enrolment.
CK-27 Implement peer authentication.
CK-28 Implement trust evaluation.
CK-29 Implement node discovery.
CK-30 Implement registry exchange.
CK-31 Implement peer withdrawal.
CK-32 Implement peer revocation.
CK-33 Demonstrate three-node real-boundary operation.
Distributed authority
CK-34 Integrate delegated execution.
CK-35 Enforce effective-authority intersection.
CK-36 Preserve local governance refusal.
CK-37 Prevent service-key impersonation.
CK-38 Preserve complete cross-node attribution.
CK-39 Verify credential/trust/delegation revocation.
Failure and recovery
CK-40 Inject network partition.
CK-41 Inject duplicate messages.
CK-42 Inject out-of-order updates.
CK-43 Inject stale registry revisions.
CK-44 Verify interrupted synchronisation.
CK-45 Verify recovery and resynchronisation.
CK-46 Verify no authority escalation during recovery.
Regression and preservation
CK-47 Execute registry test matrix.
CK-48 Execute Mesh test matrix.
CK-49 Execute security-negative tests.
CK-50 Execute F18-1/F18-2/F18-3 regression.
CK-51 Execute relevant full Lattice regression.
CK-52 Attribute all failures and skips.
CK-53 Verify protected surfaces and pauses.
CK-54 Verify scratch preservation.
CK-55 Record exact commits and no-push evidence.
CK-56 Produce successor obligation ledger.
CK-57 Complete acceptance crosswalk.
CK-58 Return GREEN/AMBER/RED.
CK-59 Commit governance evidence locally.
CK-60 STOP at Authority review.

Checklist total: 60 items.

---

RECORDING NOTE (executor, additive): transcribed verbatim and complete; nothing above modified. The Authority signature for this package ("Signed: figurativelycthulhu") appears once at the package disposition, recorded in the Instrument 2 file of this directory. The 28-gate GREEN rule binds disposition evidence at the F18-4 final return.
