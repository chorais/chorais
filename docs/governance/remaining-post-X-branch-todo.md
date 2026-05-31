# Restored from Fugue Archive

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)

Source: archive/fugue_docs/concerns/remaining-post-X-branch-todo.md

Here’s a clean, high‑signal overview of **what’s left in Branch 0** and the **remaining branches** based on the architecture we’ve been building. I’ll keep it crisp but meaningful so you can see the runway ahead without drowning in detail.

---

# 🎼 **Branch 0 — Remaining Tasks (Post‑Task 10)**  
Branch 0 is the **language + runtime foundation branch**.  
After Task 10, the remaining work is about *completing the execution layer* and *connecting it to real backends*.

Below is the authoritative list.

---

## **0.11 — Provider Implementations (OpenAI, Azure, Anthropic, Local)**
- Implement real provider adapters  
- Capability registry population  
- Provider‑specific error normalization  
- Provider‑specific metadata extraction  
- Streaming support (if available)  
- Rate‑limit and retry semantics  

This is the first “real” backend integration.

---

## **0.12 — Tool Execution Runtime**
- Tool IR → runtime adapter  
- Tool invocation contract  
- Tool sandboxing  
- Tool error model  
- Tool registry  
- Tool execution in persona/cluster/assembly  

This unlocks agentic workflows.

---

## **0.13 — Pipe Execution Runtime**
- Pipe IR → runtime adapter  
- Pipe chaining semantics  
- Pipe error model  
- Pipe registry  
- Integration into assembly nodes  

This unlocks data‑flow transformations.

---

## **0.14 — Concurrency & Streaming**
- Persona streaming output  
- Cluster concurrent persona execution  
- Assembly parallel node execution  
- Stream merging  
- Backpressure semantics  
- Cancellation semantics  

This is the “Chorus becomes fast” milestone.

---

## **0.15 — Persistent Memory Backends**
- Vector store abstraction  
- Embedding provider selection  
- Memory scoring  
- Memory retrieval pipelines  
- Memory writeback policies  
- Local + cloud backends  

This completes the memory system.

---

## **0.16 — Safety Pipeline Runtime**
- Multi‑stage safety filters  
- Safety providers  
- Safety scoring  
- Safety escalation  
- Safety override semantics  
- Safety logs  

This completes the safety system.

---

## **0.17 — Observability & Telemetry**
- Execution traces  
- Node‑level logs  
- Provider‑level logs  
- Safety/memory logs  
- Structured event stream  
- Debug mode  

This is essential for real‑world debugging.

---

## **0.18 — CLI & API Layer**
- `chord run`  
- `chord upgrade`  
- `chord explain`  
- Programmatic API for persona/cluster/assembly execution  
- Workspace management  

This is the developer‑facing interface.

---

## **0.19 — End‑to‑End Integration Tests**
- Full persona → provider → memory → safety → output  
- Full cluster arbitration  
- Full assembly DAG execution  
- Multi‑provider tests  
- Multi‑expansion tests  

This is the final stability milestone.

---

# 🎼 **Branch 1 — Developer Experience & Tooling**
This branch focuses on making Chord *pleasant* to use.

## **1.1 — VSCode Extension**
- Syntax highlighting  
- LSP server  
- Autocomplete  
- Inline diagnostics  
- Hover docs  
- Jump‑to‑definition  

## **1.2 — Chord Formatter**
- Canonical formatting  
- Developer formatting  
- Configurable style rules  

## **1.3 — Chord Language Server**
- Real‑time validation  
- Minor → Major upgrade suggestions  
- Expansion resolution hints  
- Graph visualization  

## **1.4 — Chord Playground**
- Browser‑based execution  
- Persona/cluster/assembly preview  
- Expansion preview  
- Graph visualization  

---

# 🎼 **Branch 2 — Standard Library & Expansions**
This branch builds the “batteries included” ecosystem.

## **2.1 — Provider Defaults Library**
- OpenAI defaults  
- Azure defaults  
- Anthropic defaults  
- Local model defaults  

## **2.2 — Safety Defaults Library**
- General safety  
- Domain‑specific safety  
- Enterprise safety  

## **2.3 — Memory Defaults Library**
- Local memory  
- Vector memory  
- Hybrid memory  

## **2.4 — Cognition Defaults Library**
- Reasoning styles  
- Persona archetypes  
- Domain cognition packs  

## **2.5 — Composition Packs**
- GeneralDefaults  
- ResearchDefaults  
- CodingDefaults  
- EnterpriseDefaults  

---

# 🎼 **Branch 3 — Orchestration & Multi‑Agent Systems**
This branch turns Chorus into a full orchestration engine.

## **3.1 — Advanced Arbitration**
- Weighted voting  
- Confidence scoring  
- Multi‑persona consensus  

## **3.2 — Multi‑Agent Patterns**
- Debate  
- Critique  
- Reflection  
- Planning  
- Delegation  

## **3.3 — Multi‑Assembly Orchestration**
- Assembly chaining  
- Assembly composition  
- Assembly scheduling  

---

# 🎼 **Branch 4 — Deployment & Hosting**
This branch makes Chorus deployable.

## **4.1 — Local Runtime**
- Local execution engine  
- Local provider support  

## **4.2 — Server Runtime**
- HTTP API  
- Multi‑tenant execution  
- Rate limiting  
- Authentication  

## **4.3 — Cloud Runtime**
- Scalable execution  
- Distributed memory  
- Distributed safety  
- Distributed logging  

---

# 🎼 **Branch 5 — Governance & Policy**
This branch handles enterprise‑grade governance.

## **5.1 — Policy Engine**
- Policy IR  
- Policy enforcement  
- Policy overrides  

## **5.2 — Audit Logging**
- Execution audit trail  
- Provider audit trail  
- Safety audit trail  

## **5.3 — Compliance Packs**
- GDPR  
- SOC2  
- HIPAA  

---

# 🎼 **Summary: What’s Left?**

### **Branch 0 (Core Language + Runtime)**  
You’ve completed Tasks 1–10.  
Remaining: **11–19** (providers, tools, pipes, concurrency, memory, safety, observability, CLI, integration tests).

### **Branch 1 (DX)**  
VSCode, LSP, formatter, playground.

### **Branch 2 (Stdlib)**  
Provider defaults, safety defaults, cognition packs, composition packs.

### **Branch 3 (Orchestration)**  
Advanced arbitration, multi‑agent patterns, assembly chaining.

### **Branch 4 (Deployment)**  
Local runtime, server runtime, cloud runtime.

### **Branch 5 (Governance)**  
Policy engine, audit logging, compliance packs.

---


The Task X Ticket Suite
X.1 package rename

X.2 runtime refactor

X.3 EBNF changes

X.4 IR changes

X.5 Effective IR changes

X.6 emitter changes

X.7 executor changes

X.8 engine integration

X.9 regression suite updates


If you want, I can now:

- Generate the **Task 11 preamble**,  
- Or produce a **Branch 0 roadmap diagram**,  
- Or help you prioritise which branch to tackle next.

Just tell me where you want to go.
