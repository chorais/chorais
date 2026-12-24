# F18-3 TEST-MATRIX COUNT RECONCILIATION — ADDENDUM 01 (2026-12-24)

Executes the Authority direction in AUTHORITY-ECOS-F-18-F18-3-MILESTONE-ACCEPTANCE-AND-CLOSURE-01 §1.1, recorded verbatim at `AUTHORITY-ECOS-F-18-F18-3-MILESTONE-ACCEPTANCE-AND-CLOSURE-RECORDED-VERBATIM-01.md` (same directory). This addendum is ADDITIVE: the original milestone return (chorais `542d1bcc`) is preserved unmodified; nothing is rewritten, invented or discarded.

## 1. Canonical matrix of record

The canonical 46-case matrix is the issued text recorded at draft commit `60659ddc` (`Tranche-18-Trust-Service-Registry/DRAFT-...-RESERVED-01.md`, §"Test matrix", binding via the issuance recorded `ccb46d0d`):

| Population | Canonical cases | Definition of record |
|---|---|---|
| ADM | ADM-01..06 = 6 | undeclared endpoint fails closed; explicit declared binding honoured; unauthenticated refused typed; edge refusal excludes internal reason; admission precedes dispatch; no default network binding |
| SVC | SVC-01..06 = 6 | service-principal credential authentication incl. unknown/invalid/expired/revoked/suspended |
| DEX | DEX-01..06 = 6 | delegated on-behalf-of-user execution incl. service-key-cannot-act-as-user |
| EFF | EFF-01..04 = 4 | per-request intersection; governance refusal precedence; full attribution; no durable session authority |
| ATTR | ATTR-01..04 = 4 | no credential in refusal payloads; no secret in service logs; no secret in replay/audit records; no secret in CLI integration output |
| INT | INT-01..06 = 6 | real authenticated CLI-to-service integration (TS-15 = INT-01; CLI-T02 = INT-02) |
| SEC3 | SEC3-01..08 = 8 | boundary security-negative population |
| REG3 | REG3-01..06 = 6 | regression-evidence population (suite preservation, WS-B-3 unchanged, full regression reconciliation, commits/scratch/no-push) |
| **Total** | **46** | |

## 2. Executed evidence reconciliation

Executed dedicated test functions in lattice `5ebd1e5` (41 top-level): ADM 8 · SVC 6 · DEX 6 · EFF 4 · ATTR 3 · INT 6 · SEC3 8.

| Canonical case | Executed evidence | Status |
|---|---|---|
| ADM-01 | `TestADM01UndeclaredListenerFailsClosed` | PASS |
| ADM-01 supplementary | `TestADM01bNonLoopbackListenerRefused` (R-1 posture evidence beyond the canonical requirement) | PASS / supplementary |
| ADM-02 | `TestADM02ExplicitDeclaredBindingHonoured` | PASS |
| ADM-03 | `TestADM03UnauthenticatedRequestRefusedTyped` | PASS |
| ADM-04 | `TestADM04EdgeRefusalExcludesInternalReason` | PASS |
| ADM-04 supplementary | `TestADM04bExpiredCredentialUniformRefusal` (uniform-envelope evidence beyond the canonical requirement) | PASS / supplementary |
| ADM-05 | `TestADM05AdmissionPrecedesDispatch` | PASS |
| ADM-06 | `TestADM06NoDefaultNetworkBinding` | PASS |
| SVC-01..06 | 6 dedicated functions | 6/6 PASS |
| DEX-01..06 | 6 dedicated functions | 6/6 PASS |
| EFF-01..04 | 4 dedicated functions | 4/4 PASS |
| ATTR-01 | `TestATTR01NoCredentialMaterialInRefusalPayloads` | PASS |
| ATTR-02 | `TestATTR02NoSecretMaterialInServiceLogs` | PASS |
| ATTR-03 | `TestATTR03NoSecretMaterialInReplayAndAuditRecords` | PASS |
| ATTR-04 | no secret material in CLI integration output — executed assertion inside `TestINT01AuthenticatedServiceRoundTripTS15` (profile secret asserted absent from CLI stdout AND stderr), recorded in F18-3-D5 §1 and F18-3-D7 §5 | PASS |
| INT-01..06 | 6 dedicated functions (INT-01 = TS-15; INT-02 = CLI-T02) | 6/6 PASS |
| SEC3-01..08 | 8 dedicated functions | 8/8 PASS |
| REG3-01..04 | predecessor-suite preservation evidence in the full regression of record (internal/identity, internal/profile, internal/trustfabric green; internal/operator untouched) — F18-3-D6 §5 | PASS |
| REG3-05 | full Lattice regression reconciled vs baseline 1881 top = 1877/1/3 + 1657 → observed 1922 top = 1918/1/3 + 1657, delta +41 fully attributed; `TestAbsenceGoldenEstate` carried unwaived — F18-3-D6 | PASS |
| REG3-06 | commits, scratch, no-push verified — F18-3-D8 | PASS |

## 3. Discrepancy adjudication

- The milestone-return population table contained transcription errors: the ADM row reported "9" cases while listing eight identifiers, and the ATTR row reported "4" while three dedicated functions exist. The table summed to 49.
- Root cause: the table mixed canonical-case counts (ADM 6, ATTR 4) with executed-function counts (ADM 8 incl. two supplementary functions; ATTR 3 dedicated + 1 evidenced via INT-01) without stating which unit was being counted. No test was invented, discarded or double-counted in the underlying evidence; D7's per-gate rows were correct.
- Reconciled totals: **46/46 canonical cases dispositioned PASS with executed evidence**; 41 dedicated test functions + 2 supplementary ADM functions (01b, 04b) + the REG3 evidence population.
- **No unexecuted mandatory security test exists. Per Authority direction §1.1, NO STOP is required.** The F18-3 GREEN acceptance stands.
- Original return preserved unmodified (chorais `542d1bcc`); this addendum is the complete reconciliation of record.
