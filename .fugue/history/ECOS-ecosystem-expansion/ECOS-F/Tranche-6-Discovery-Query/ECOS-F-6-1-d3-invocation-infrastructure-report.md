# ECOS-F:6:1 D-3 — Invocation Infrastructure Report

Implementation deliverable, produced under the ECOS-F:6:1 commission
(S-3 — Invocation Infrastructure). Reports what WAS implemented: the
substrate underpinning the Authority-adopted Scoped Runtime Invocation
Surface (ECOS-F:6:0 D-4 definition; Charter Approval Finding AP-F6-4).
The substrate supports later behaviour implementation; it does not
itself implement discovery or query behaviour. Submitted for the
ECOS-F:6:1 Disposition Review; no self-acceptance occurs.

---

# 1. Basis and Boundary

The adopted Scoped Runtime Invocation Surface comprises:

- **INV-1** — the `cmd/lattice` discovery/query entry portion; and
- **INV-2** — the internal runtime API consumed by future behaviour
  units.

ECOS-F:6:1 realises the **substrate** for both: the hosting seam,
provider selection, capability gating, kind dispatch and the CLI
skeleton. The behaviours themselves (B-8 Discovery, B-9 Query) remain
future work units — commission exclusions E-1, E-2, E-3 are held and
no IA-04 execution semantics, ranking or search behaviour exists in
this substrate.

# 2. INV-2 — `internal/invocation` (NEW)

Locator: `lattice/internal/invocation/invocation.go`;
tests `lattice/internal/invocation/invocation_test.go`.

| Element | Posture |
|---|---|
| `Kind` | `discovery` / `query` — the two chartered behavioural families of the invocation surface |
| `Executor` | the hosting seam: a behaviour registers an executor against its kind and receives the opened provider `store.Store`. The runtime consumes the executor's outcome verbatim — **the runtime decides nothing** |
| `Open(ProviderSpec)` | opens one certified provider (filesystem/sqlite root; postgres DSN) and **gates on the declared enumeration capability** — an undeclared capability is an explicit ET-2 degradation; the invocation surface never opens against a provider that cannot support the scoped read path |
| `Dispatch(Request)` | routes by kind to the registered executor. **No registered executor → explicit `ErrNotRealised` degradation, zero response, never success-shaped.** Unknown kind → same explicit degradation |
| `Register` | registration is hosting, not governance: no policy, no trust grant, no visibility grant ever flows through the substrate (Schema ≠ Governance; Engines Propose, Governance Decides) |

Fail-closed tests pin the posture: both chartered kinds degrade
`ErrNotRealised` with no registered executor; an executor failure
propagates verbatim (never converted to success); unknown provider
selection is ET-1; the capability gate is exercised on all three
providers (filesystem, sqlite, postgres via an ephemeral certification
database — R-1 posture, no leg silently excluded).

# 3. INV-1 — `cmd/lattice` (placeholder replaced)

Locator: `lattice/cmd/lattice/main.go` (was `func main(){}` — the
WP-03 toolchain placeholder); tests `lattice/cmd/lattice/main_test.go`.

| Subcommand | Exit | Behaviour |
|---|---|---|
| `discovery`, `query` | 1 | opens the runtime, dispatches the kind, prints `LATTICE: NOT REALISED — <kind> is chartered (ECOS-F:6) but not yet implemented; no behaviour is synthesised` to stderr. Fail-closed: no success-shaped stdout |
| `enumerate` | 0 / 1 | realised read-only surface: enumerates one contract class through the opened provider, prints `class/id` lines in canonical order; an empty class is a legitimate empty outcome (exit 0, `ENUMERATION: 0 records`) |
| `capabilities` | 0 | prints the declared capability surface of the selected provider (`supports_enumeration: true` asserted in tests for filesystem and sqlite) |
| usage / unknown | 2 | `LATTICE: FAIL (usage)` banner |

# 4. Ownership Boundaries Preserved

Confirmed against the 6:0 invocation-surface definition:

- **ECOS-F:7 ownership preserved** — no workflow/orchestration
  surface exists in the substrate;
- **ECOS-F:8 ownership preserved** — no platform/ops surface exists;
- **ECOS-F:10 ownership preserved** — no presentation/delivery
  surface exists;
- **ECOS-F:11 routing preserved** — only the query-required read
  path was realised; no general enumeration capability;
- **ECOS-F:12** — no observability surface constructed.

# 5. Governance Boundaries

The substrate contains no governance authority: it grants no trust,
grants no visibility, produces no fact-status outcomes, and cannot
convert an unimplemented behaviour into a success-shaped result. The
NOT REALISED degradation is the runtime equivalent of fail-closed:
commission AC-11 held, commission C-7 (Engines Propose, Governance
Decides) held.
