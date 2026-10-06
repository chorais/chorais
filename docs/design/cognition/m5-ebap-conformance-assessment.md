# M.5 EBA-P Conformance Assessment

| Field | Value |
| --- | --- |
| Status | DISCOVERY ARTEFACT — awaiting tech-lead review |
| Date | 2026-10-01 |
| Tranche | HITL-3 / Batch M — M.5 tranche opening (discovery mode) |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Mode | Discovery and analysis only — no implementation, no code/test/ADR mutation, no retirement, no tranche execution |

> **Path convention.** All paths are repository-relative; line references re-verified against
> the working tree on 2026-10-01 unless marked *prior-verified*. Assessed against
> ADR-0093 (EBA-P) as amended and ratified — status basis per §17.7 of the session log, with
> the directive-status discrepancy recorded as CR-01 and awaiting confirmation.
> Companion documents: `m5-discovery-report.md`, `m5-decor-analysis.md`,
> `m5-conflict-register.md`, `m5-candidate-structure.md`.

---

## 1. Purpose

The directive requires an explicit assessment of M.5 through the ADR-0093 lens: what remains
Host-owned, what remains Boundary-owned, what becomes Engine-owned, and whether ownership may
become unclear — validating that M.5 appears capable of remaining compliant with the
normative model:

> Host owns authority. Boundary owns translation. Engine owns capability.

---

## 2. Ownership Projection for M.5

### 2.1 Remains Host-owned (Chorais)

| Authority | M.5 relevance | Binding source |
| --- | --- | --- |
| Identity issuance, echo validation, never re-derivation | Delegation counter and identity stay Chorais-owned; cognition echoes verbatim | D-8; S1 crossing freeze |
| Governance carriage | Governance metadata annotation of the execution context that X.9 consumes is written Chorais-side, read-only across the boundary | D-5; WS-G #15; CR-08 |
| Provider authority and transport initiation | `chorais/runtime/provider_runtime.py::invoke_provider` :239–340 remains the single authority; the bridge consumes the existing runtime execution environment | R2/R3; WS-G #20 |
| Registry (all registry concerns) | Capability registry, capability discovery, capability admission, entity lookup, entity precedence, reference ownership, distributed-registry participation — no M.5 mutation | ADR-0093 Registry Amendment |
| Persistence, including memory | Values-in-context (D-4); any future write-path consuming `memory_outputs` declarations is a Host design | D-4; DP-3 |
| Replay storage | Replay never re-delegates; artefacts remain Host-owned | D-7 |
| Policy | DelegationProfile remains the sole delegation-policy owner | R4 |
| Audit | Session-log and enforcement diagnostics remain Host surfaces | X.9 family |

### 2.2 Remains Boundary-owned (the bridge)

| Responsibility | M.5 relevance | Binding source |
| --- | --- | --- |
| NATOS envelopes, V1-only | Request/response envelopes unchanged in kind; execution populates existing fields | R1 |
| Loud validation | Unknown keys and structural violations fail at the boundary (TypeError/ValueError semantics) | S1 secondary defaults; M-S9 |
| Materialisation / dematerialisation | Envelope ↔ contract translation stays boundary-local; no third execution context | F2; S3 implementation |
| Identity carriage | Identity and counter travel in request/runtime_metadata and are echoed, never derived | D-8 |
| Replay carriage | Replay metadata echoed in responses (:233–237) | D-7/D-8 |
| Version negotiation | V1 pinning maintained; any future V2 requires ruling | R1 |

### 2.3 Becomes / grows Engine-owned (cognition)

| Capability | M.5 change | Evidence base |
| --- | --- | --- |
| Persona resolution → execution | Materialised persona becomes executable capability | Discovery §2 chain |
| Prompt construction | Builder chain becomes load-bearing under real execution (exercised, not redesigned) | DR-S6 rulings |
| Reasoning execution | Provider-mediated cognition execution via the host environment | WS-G #8/#20 |
| Response interpretation | Model output interpreted into the reserved contract fields | `cognition/engine/runtime.py` :247–248 |
| Consensus / arbitration participation | Real outputs feed real aggregation; persona-level arbitration invoked | WS-G #9/#10 |
| Behaviour | Behaviour state becomes executable rather than collected | R11 #5 |

**Engines still do NOT own** (EBA-P prohibitions, re-affirmed for M.5): orchestration of the
workflow, identity issuance, policy ownership, persistence ownership, registry authority,
transport initiation. The cognition engine composes requests and interprets responses; it
does not acquire authority.

---

## 3. Areas Where Ownership May Become Unclear

These are the exact zones the decision packages isolate — the assessment flags them rather
than resolves them:

1. **Execution shape (DP-1).** "The bridge must consume the existing runtime execution
   environment" (WS-G #20) is settled *authority-wise* but not *mechanism-wise*: does the
   engine call into the host environment (engine-initiated, host-executed), or does the
   engine return a composed request that the host executes? Both are EBA-P-conformant in
   authority terms; they differ in where execution initiation code lives. Without a ruling,
   an implementer could drift toward an engine-adjacent invocation path that bypasses
   `invoke_provider` — the duplicate-authority anti-pattern (CR-06).
2. **Arbiter admission (DP-2).** D-9 wants the arbiter delegated as `actor_type=arbiter`;
   the bridge rejects ARBITER resolution (`cognition/engine/runtime.py` :222–225); §16.25.2
   defers cluster-adjacent semantics (CR-05). Whether arbiter admission is an engine-capable
   reference or a Host-governed admission concern is unclear.
3. **Memory declaration consumption (DP-3).** If `memory_outputs` activation enters M.5, the
   consuming write-path is Host-owned by D-4 — but its design boundary against cognition's
   declaration semantics needs ruling (CR-10/CR-17).
4. **Transport reality (DP-5).** Transport initiation is Host authority; the package has no
   production transport (CR-07). Whether transport wiring enters M.5 scope is a scope
   ruling, not an architecture change.
5. **CLI-ingress policy consultation (CR-15).** DR-S7-1 leaves Mode B without
   DelegationProfile consultation; consistent-ingress policy for M.5 execution surfaces is
   unclear until a future governance-ingress ruling.

**Assessment:** in every unclear zone the *authority* answer already exists in the ruling
set; what is missing are *mechanism and scope* rulings. EBA-P ownership is not threatened by
M.5 — but five specific decision points must be ruled before implementation to prevent
drift.

---

## 4. Mandatory-Properties Check (ADR-0093 protocol family)

| Property | Holds for M.5? | Basis |
| --- | --- | --- |
| Single authoritative identity owner | Holds | D-8 echo verified in code (:230–237) |
| Single policy owner | Holds, with CR-15 caveat on CLI ingress | R4; DR-S7-1 |
| Explicit contracts | Holds | NATOS family; loud validation live today |
| Loud validation | Holds | `execute_delegation` :197–210; M-S9 |
| Deterministic identity lifecycle | Holds; re-affirmation required when wiring lands | D-8; Final Acceptance R-2; CR-14 |
| Replayability | Holds for infrastructure; model output is probabilistic and must remain classified as such | D-7; CR-14 |
| Transport versioning | Holds (V1 pin) | R1 |
| Boundary-local validation | Holds | S1/S3 envelope validation |
| Engine-native execution forms | Holds | PersonaModel / orchestrator / builder chain |

---

## 5. Registry Lens

No fourth architecture layer is created or needed for M.5. The Registry Amendment's
position — registry (including the capability registry) is a Host-owned authority concern —
fully covers M.5's needs:

- Delegated resolution flows through the existing resolver
  (`cognition/registry/resolve.py` — the S1-frozen crossing set) and the runtime hub (R5
  activation), which is Host-side registry/routing machinery.
- Capability *admission* for M.5 is not new admission authority: the cognition capability is
  already admitted; M.5 activates its execution, it does not register a new capability class.
- The `cognition_commands.py` registration surface retains its M.4-close/future disposition
  (RETAIN; final consolidation remains an M.4-close or future concern) — no registry-path
  mutation is contemplated by M.5.

**Conclusion:** future capability discovery, when it arrives (ECOS-era), can be expressed
entirely within Host-owned registry architecture without adding a fourth EBA-P layer. The
amendment anticipated this correctly.

---

## 6. Anti-Pattern Exposure Check (ADR-0093 P-series)

| Anti-pattern | Exposure in M.5? | Note |
| --- | --- | --- |
| Duplicated authority | Watch: DP-1 | Any engine-adjacent provider path would instantiate it; the ruling prevents it |
| Duplicated execution paths | Watch: DP-1 | In-process path is the reference; delegated path must consume it, not fork it |
| Duplicated bridges | None | One bridge, frozen crossing set |
| Host imports from engines | None | Crossing freeze in force |
| Engines importing authority owners | None | S1 guard asserts the corrected baseline |
| Fabricated transport layers | None | Transport is injection-only today; DP-5 must not create a parallel one |
| Fabricated replay paths | None | Replay metadata echo verified |
| Fabricated registry paths | None | Resolution via existing resolver/hub |
| Bridge bypasses | Watch: DP-1/DP-5 | The mechanism ruling is the safeguard |
| Engine-owned admission authority | Watch: DP-2 | Arbiter admission must stay Host-governed |

---

## 7. ROE-P Interaction Review

The Registry Object Engine Pattern (`docs/deliverables/ECOS/Registry-Object-Engines.md`) is a
pre-ADR design note for the future ECOS mega tranche. Assessment:

- **M.5 does not depend on ROE-P.** M.5 activates one already-admitted capability (cognition)
  through the existing authority path. No RegistryObjectEngine, ToolEngine, ProviderEngine,
  or CapabilityEngine is required or implied.
- **ROE-P is independent of M.5.** Its concern — a reusable `RuntimeEngine<T>` →
  `RegistryObjectEngine<T>` lifecycle pattern for future registry categories — is ECOS
  capability-execution architecture, to be considered in a future ECOS tranche.
- **ROE-P Principle 4 is already embodied.** *Execution authority ≠ execution
  implementation* is precisely the R2/R3 + WS-G #20 arrangement M.5 will exercise: the host
  runtime holds execution authority; the provider backend performs execution.
- **Cognition as specialised engine.** ROE-P's own analysis places Cognition as a specialised
  capability engine exceeding the common registry-object pattern — consistent with M.5
  treating cognition as the engine side of the EBA-P model rather than a template.

**Recommendation:** M.5 proceeds with no ROE-P dependency; ROE-P remains a recorded design
note for the future ECOS tranche. Memory execution patterns (ROE-P's memory generalisation)
remain ECOS concerns — consistent with DP-3 keeping any memory write-path design D-4-shaped
and Host-owned.

---

## 8. Conformance Conclusion

M.5 appears **capable of remaining fully EBA-P-compliant**:

- The Host/Boundary/Engine split distributes the M.5 work naturally, with no boundary
  changes and no new architecture layer.
- Every ownership-unclear zone is already isolated as a decision package (DP-1, DP-2, DP-3,
  DP-5) whose authority-side answers exist in the ruling set — only mechanism and scope
  rulings are outstanding.
- The protocol mandatory properties hold today and are re-affirmable under M.5, with the
  CR-14 determinism re-affirmation as the one binding validation consequence of execution
  wiring.
- The registry lens confirms no fourth layer and no registry mutation.
- ROE-P is confirmed independent.

The tranche can proceed to authorisation without any EBA-P conflict — provided the decision
packages are ruled first, precisely so that implementation cannot drift into the
duplicate-authority and bypass anti-patterns the model prohibits.
