# ⭐ **CEC 1.0 — Cognitive Execution Contract**  
### *Defines how the cognition engine executes a reasoning run.*

CEC ensures that every cognition run is:

- deterministic  
- replayable  
- traceable  
- provider‑agnostic  
- persona‑consistent  

### **CEC 1.0 — Required Execution Steps**

1. **Input Normalisation**  
   - Validate CIC 1.0 structure  
   - Canonicalise persona metadata  
   - Canonicalise behaviour_state  
   - Canonicalise context  

2. **Trace Hash Construction**  
   - Deterministic hash over:  
     - persona.id  
     - persona.revision  
     - behaviour_state  
     - context  
     - query  
     - provider metadata  
   - Stored in CIC.trace.trace_hash  
   - Echoed in CRC.metadata.trace_hash  

3. **Timestamping**  
   - ISO‑8601 timestamp  
   - Stored in CIC.trace.timestamp  
   - Echoed in CRC.metadata.timestamp  

4. **Provider Capability Routing**  
   - Select JSON vs Text rendering based on CIC.provider_capabilities  

5. **Prompt Rendering**  
   - Use CIC → Renderer → Provider Input  

6. **Provider Execution**  
   - Capture latency  
   - Capture token usage (if available)  
   - Capture model name  

7. **CRC Validation**  
   - Parse output  
   - Validate against CRC 1.0  
   - Raise deterministic errors on failure  

8. **Memory Extraction**  
   - Pass CRC to CMC 1.0  

CEC ensures the cognition engine behaves like a **deterministic state machine**, not a loose wrapper.

---

# ⭐ **CMC 1.0 — Cognitive Memory Contract**  
### *Defines how memory items are extracted from CRC responses.*

Memory must be:

- deterministic  
- persona‑aware  
- replay‑safe  
- schema‑driven  

