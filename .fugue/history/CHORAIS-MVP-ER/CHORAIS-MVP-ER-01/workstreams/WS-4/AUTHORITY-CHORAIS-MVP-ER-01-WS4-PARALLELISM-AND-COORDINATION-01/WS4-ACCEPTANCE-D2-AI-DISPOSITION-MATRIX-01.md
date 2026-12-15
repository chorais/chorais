# WS4-ACCEPTANCE-D2 — AI-1..AI-8 Disposition Matrix

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
Authority: figurativelycthulhu
Executor: Zed
Classification: Executor matrix — disposition §11 deliverable D2
Date: 2026-12-13

## 1. Purpose

Record the Authority dispositions of AI-1 through AI-8 (the language and
architectural decision inputs raised in `WS4-D10-EXECUTIVE-RECOMMENDATION-01.md`
§5/§6) as determined by
`AUTHORITY-CHORAIS-MVP-ER-01-WS4-ACCEPTANCE-AND-FUTURE-CONCERNS-DISPOSITION-01` §4.
The dispositions are the Authority's; this matrix records them and their executor
obligations.

## 2. Matrix

| ID | Decision input (as raised) | Authority determination | Executor obligations | WS-4 acceptance impact |
|---|---|---|---|---|
| AI-1 | Uppercase `strategy ALL` is the only authorable form; lowercase `all` parses but is unauthorable | **ACCEPT uppercase `ALL` as the documented authoring form.** Preserve the lowercase parsing limitation as recorded (D12 STG-04) | Document uppercase form as canonical; make no claim that lowercase is an authorable strategy; keep the parsing-limitation evidence intact | None (implementation unchanged) |
| AI-2 | Hard cancellation excluded; deferred cancellation with bounded drain realised | **ACCEPT deferred cancellation with bounded drain. Hard cancellation remains excluded** | Preserve bounded-drain evidence (D5 §drain); make no claim of hard cancellation; excluded work remains attributable | None |
| AI-3 | NAMED realised at Level-S only; Level-I named-scope gap | **ACCEPT Level-I NAMED as explicitly deferred. Level-S NAMED remains realised** | Keep the Level-I gap visible in D11/D12; no claim of Level-I named consumption; no silent deferral | None (gate records the boundary) |
| AI-4 | Ambiguous same-stage parallel + wait composition | **ACCEPT loud refusal for ambiguous same-stage parallel and wait composition** | Preserve the loud refusal and its diagnostic evidence; no softening without authority | None |
| AI-5 | Barrier and stage-order limitations | **RETAIN barrier and stage-order limitations.** Preserve their existing contract and disposition evidence | Keep existing evidence reachable; make no claim of barrier/ordering support | None |
| AI-6 | `timeout partial` and `timeout freeze` admitted but not consumed | **REQUIRE corrective disposition of partial/freeze consumption before final WS-4 closure** (→ RC-WS4-3, Addendum WS4-C) | Execute the WS4-C correction within the permitted surfaces; T3-01..T3-16; reconcile freeze ledger; recommend resolution — Authority closes | **Blocks final WS-4 closure until dispositioned** |
| AI-7 | `> deterministic` cannot be authored on a parallel stage (one qualifier per stage) | **RECORD deterministic-authoring limitation as a future language concern** (→ RC-WS4-1) | Route via the future-concern ledger; no grammar change; no claim that deterministic authoring exists | None (does not block acceptance) |
| AI-8 | Level-S `> wait` over zero deferred participants silently no-ops | **REQUIRE corrective disposition of zero-deferral wait behaviour before final WS-4 closure** (→ RC-WS4-2, Addendum WS4-B) | Execute the WS4-B correction in `runtime_loop.py`; W2-01..W2-12; typed diagnostic; reconcile freeze ledger; recommend resolution — Authority closes | **Blocks final WS-4 closure until dispositioned** |

## 3. Boundaries

- Per disposition §4: these determinations authorise implementation **only within the
  existing WS-4 permitted surfaces** (WS4-B/C scope statements).
- AI-1, AI-3, AI-5 and AI-7 produce **no** implementation obligation; they produce
  preservation and truthfulness-of-claims obligations.
- AI-6 and AI-8 are the two PRE-CLOSURE CORRECTIVE GATES (D-7); their correction is
  authorised by Addenda WS4-C and WS4-B respectively upon formal issue, and their
  final closure remains reserved to the Authority.
