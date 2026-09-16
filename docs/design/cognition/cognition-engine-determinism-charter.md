## ⭐ **Cognition Engine Determinism Charter (CEDC) — Version 1.0**  
### *The constitutional invariants that all cognition engine components MUST obey.*

The cognition engine is the foundational substrate of Chorais.  
All higher‑level systems — personas, Chord, Sutarti, governance, clusters, memory, validation — depend on its determinism.

This charter defines the **non‑negotiable invariants** that guarantee deterministic behaviour across all cognition runs.

---

# **1. Deterministic Input Canonicalisation**

Before any reasoning occurs:

1. All CIC 1.0 fields MUST be canonicalised:
   - persona metadata  
   - behaviour_state  
   - context  
   - provider capabilities  
   - query  
   - trace metadata  

2. Canonicalisation MUST:
   - sort keys lexicographically  
   - normalise numeric types  
   - normalise booleans  
   - normalise empty structures  
   - remove non‑deterministic fields  

3. No provider, persona, or extension may bypass canonicalisation.

---

# **2. Deterministic Prompt Rendering**

The renderer MUST:

- choose JSON or Text mode based solely on provider capabilities  
- produce byte‑for‑byte identical output for identical CIC inputs  
- omit optional fields when empty  
- never include timestamps or hashes in the prompt  
- never include non‑deterministic whitespace  
- never include randomisation  

The renderer MUST be a pure function:

```
render(CIC) → provider_input
```

---

# **3. Deterministic Execution Semantics**

The cognition engine MUST:

- compute trace_hash BEFORE provider execution  
- timestamp AFTER provider execution  
- measure latency deterministically  
- normalise provider metadata  
- normalise token usage (0 if unavailable)  

Provider execution MUST NOT influence:

- trace hash  
- persona metadata  
- behaviour_state  
- memory extraction thresholds  

---

# **4. Deterministic Output Validation**

All provider outputs MUST be:

1. Parsed  
2. Validated against CRC 1.0  
3. Normalised  
4. Rejected if invalid  

Validation MUST:

- enforce required fields  
- allow optional fields  
- reject unknown top‑level fields  
- reject malformed JSON  
- reject non‑deterministic structures  

Validation MUST be a pure function:

```
validate(CRC) → CRC_normalised
```

---

# **5. Deterministic Memory Extraction**

Memory extraction MUST:

- use CRC 1.0 only  
- follow CMC 1.0 rules  
- apply persona memory constraints  
- apply confidence threshold  
- never extract dissent  
- never extract hallucinated citations  
- never extract ambiguous statements  

Memory extraction MUST be deterministic:

```
extract_memory(CRC) → [memory_items]
```

---

# **6. Deterministic Persona Behaviour**

Personas MUST:

- be versioned  
- be immutable at runtime  
- never override CRC structure  
- never introduce randomness  
- influence reasoning only through CPC 1.0 fields  

Personas MUST NOT:

- alter trace hash  
- alter timestamps  
- alter provider metadata  
- alter memory extraction rules  

---

# **7. Deterministic Safety Behaviour**

Risk, confidence, and dissent MUST:

- be grounded in reasoning  
- follow CSC 1.0  
- be persona‑aware  
- be deterministic for identical inputs  

Safety fields MUST NOT:

- depend on provider behaviour  
- depend on randomness  
- depend on external state  

---

# **8. Deterministic Tool‑Use Behaviour**

Tool invocation MUST:

- be explicit  
- be deterministic  
- be replayable  
- be recorded in CRC.metadata.tools_used  

Tool traces MUST NOT:

- include raw tool output  
- include non‑deterministic fields  

---

# **9. Deterministic Replay**

Replay MUST be possible using:

- CIC 1.0  
- CRC 1.0  
- CEC 1.0  
- persona revision  
- provider metadata  
- trace hash  

Replay MUST produce:

- identical prompts  
- identical provider inputs  
- identical CRC outputs (for deterministic models)  
- identical memory extraction  

Replay MUST NOT depend on:

- external state  
- randomisation  
- system time (except timestamp field)  

---

# **10. Deterministic Error Semantics**

Errors MUST:

- be deterministic  
- be classified  
- be reproducible  
- include trace_hash  
- include provider metadata  

Errors MUST NOT:

- leak internal state  
- include non‑deterministic messages  
- vary across runs  
