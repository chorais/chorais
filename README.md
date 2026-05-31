## **Chorais**

**Chorais is a governance‑first, deterministic execution engine for the Chord language.**  
It provides a frozen API surface, capability‑based provider binding, MCP integration, strict replay semantics, and a fully validated scena → IR → EffectiveIR → runtime pipeline.

Chorais is designed for systems where correctness, auditability, and reproducibility matter as much as capability.

---

### **Why Chorais exists**

Most AI orchestration frameworks optimise for convenience. Chorais optimises for **governance, determinism, and traceability**:

- **Deterministic execution** with strict replay mode  
- **Frozen runtime API** with CI‑enforced drift protection  
- **Chord language compiler** (grammar → IR → EffectiveIR)  
- **Capability‑based provider binding** (llm.generate, http.fetch, embed.vector, etc.)  
- **Typed error taxonomy** (`runtime.binding.*`, `runtime.tool.*`, `runtime.execution.*`)  
- **MCP integration** under the same governance rules  
- **Persona / cluster / chorus execution semantics**  
- **Contract‑level envelopes** with replay metadata sealing  

Chorais is the runtime you use when “it worked” isn’t enough — you need to know *what ran, why, under which capabilities, and how to prove it later*.

---

### **Key Features**

- **Chord Language Support**  
  Full compiler pipeline: grammar → AST → IR → EffectiveIR → runtime execution.

- **Deterministic Runtime**  
  Strict replay mode, sealed metadata, deterministic envelopes.

- **Frozen API Surface**  
  Versioned, manifest‑backed, CI‑enforced stability.

- **Capability‑Based Provider Binding**  
  Canonical tool IDs → canonical capabilities → provider selection.

- **MCP Integration**  
  Governed envelopes, error mapping, capability mapping.

- **Typed Error Codes**  
  Structured, namespaced, machine‑interpretable error taxonomy.

- **Persona / Cluster / Chorus Execution Model**  
  Declarative orchestration semantics for multi‑agent and multi‑capability systems.

---

### **Documentation**

- **Runtime** — `docs/runtime/`  
- **Chord Language** — `docs/chord/`  
- **Scena Pipeline** — `docs/scena/`  
- **Provider Binding & MCP** — `docs/providers/`  
- **Examples** — `docs/examples/`  

---

### **Examples**

Canonical Chord examples live under:

```
examples/chord/
```

These include:

- Basic scena  
- Provider scena  
- MCP scena  
- Replay inspection scena  

All examples are validated by the X.14.2 example test suite.

---

### **Status**

Chorais is currently in **Beta (v0.14.x)**.  
The runtime API surface is frozen and protected by CI.

---

### **License**

MIT License (or your chosen license).

