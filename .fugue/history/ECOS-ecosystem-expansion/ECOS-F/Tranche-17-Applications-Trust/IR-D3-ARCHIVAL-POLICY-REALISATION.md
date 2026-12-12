# IR-D3 — Archival Policy Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have the PL-0..PL-3 archival policy transitions (IR-3) been realised with proof of no silent loss, no silent downgrade and no trigger ambiguity?

## 2. Realisation of record

The policy engine is realised in `internal/iceberg/policy.go` (96 lines) as a pure decision function: `Apply(class, current PolicyLevel, access, lifecycle, res Resolution, resolutionErr error) Decision`. Every decision — applied, denied or invalid — is returned as data for unconditional catalogue recording (IR-D1 §2.2); nothing is mutated implicitly and nothing is refused silently.

### 2.1 The transition model

PL-0..PL-3 are carried as the accepted vocabulary of record (IPD-D3 §3; `taxonomy.go`), with an explicit rank order making descent and ascent machine-checkable. Custody postures move only through evaluated decisions.

### 2.2 De-escalation lawfulness (no silent downgrade)

Preservation descent is lawful **only** via a T1 manual act or the governing T2 instruction — every other descent is DENIED with a reason that cites the doctrine line ("policy de-escalation … is lawful only via expiry of the governing T2 instruction or a new T1 act (IPD-D2 §6); no silent downgrade").

**Doctrine-carved exception (disclosed):** the accepted IPD-D3 §3 model determines that a Class F derived artefact "enters as PL-1 temporary; PL-0 on window expiry; PL-2 only by T1/T2 override". Acceptance testing (IRT-14) exposed that the initial de-escalation guard denied this doctrine-lawful T6 descent. The fix was applied at the model root, not the test: the guard now admits exactly one carved exception — winner T6, class F, current PL-1, target PL-0 — grounded verbatim in IPD-D3 §3. A Class F artefact raised to PL-2 by T1/T2 override may **not** descend by mere window expiry (the carve-out is scoped to the PL-1 temporary posture). This correction is recorded here and in IR-D11 as an execution-time conformance fix, not a doctrine amendment: the doctrine was right and the first implementation was narrower than the doctrine.

### 2.3 The retired floor (retirement deletes nothing)

Once `Lifecycle == RETIRED`, no decision may descend the posture below PL-2 — enforced as an explicit DENIED with reason ("retired floor: a retired chain never descends below PL-2 … retirement deletes nothing, retirement closes"). This is the executable form of DEL-3 and IPD-PD-6: **retirement closes, nothing deletes**.

### 2.4 No trigger ambiguity

`Apply` never chooses between candidate readings: the resolution layer (IR-D2) yields exactly one winner or a typed INVALID, and INVALID resolutions produce `OutcomeInvalid` decisions with the winner field cleared — ambiguity is disclosed, never averaged.

### 2.5 No silent loss

Because `Catalogue.Record` appends every decision (applied, denied, invalid) with full inputs, winner and reason, a denied instruction is preserved evidence rather than discarded noise. The catalogue replay reconstruction (IRT-14) then proves that recorded history alone reproduces recorded custody — the demonstration material for IRT-32.

## 3. Doctrine conformance

- IPD-PD-2/PL model accepted: PL-0..PL-3 consumed verbatim; `canReachNotPreserved` admits only Class F (IPD-D1 taxonomy floor).
- IPD-PD-6: "Retirement deletes nothing. Retirement closes." — enforced as the retired floor.
- IRT-3 (fail-closed resolution): malformed trigger instructions surface as typed INVALID decisions with no archival action executed (`TestIRT3MalformedInstructionFailsClosed`).
- AG-4: policy evaluation is pure library logic; no runtime exposure.

## 4. Evidence

`internal/iceberg/policy.go`; `internal/iceberg/trigger.go` (t-level resolution); `internal/iceberg/catalogue.go` (unconditional recording, rebuild); tests `TestIRT2TriggerPrecedence`, `TestIRT3MalformedInstructionFailsClosed`, `TestIRT14CatalogueRebuildsFromTransitions`, `TestIRT22GovernanceHoldOverridesRetention`, `TestIRT23ClosureCannotOverrideHold`, `TestIRT24RetirementAndHoldComposition`, `TestIRT25SupersessionAndHoldComposition`. All passing; `go vet` clean.

## 5. Determination

The archival policy model is **REALISED**: PL-0..PL-3 transitions execute under explicit, doctrine-cited lawfulness rules; de-escalation is lawful only through governing acts plus the disclosed, doctrine-grounded Class F taxonomy floor; the retired floor is enforced structurally; and no decision path permits silent loss, silent downgrade or trigger ambiguity. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.
