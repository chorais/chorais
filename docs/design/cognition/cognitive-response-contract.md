# ⭐ **Cognitive Response Contract (CRC) — Version 1.0 (Final, Locked)**  
### *Persona‑aware. Deterministic. Replay‑safe. Token‑efficient.*

This is the **canonical output envelope** that every persona, every provider, and every model must produce.

All fields marked **OPTIONAL** must be *omitted entirely* when empty.

This keeps the contract powerful without wasting tokens.

---

# **1. CRC 1.0 — Final Schema**

```json
{
  "version": "1.0",
  "persona": "string",
  "persona_revision": "string",
  "query": "string",

  "answer": "string",
  "reasoning": "string",
  "confidence": 0.0,
  "risk": 0.0,
  "dissent": [],

  "metadata": {
    "timestamp": "string",
    "trace_hash": "string",
    "provider": "string",
    "model": "string",
    "latency_ms": 0,
    "token_usage": {
      "input": 0,
      "output": 0,
      "total": 0
    },

    "tools_used": [],      // OPTIONAL
    "citations": []        // OPTIONAL
  },

  "persona_extensions": {  // OPTIONAL
    "style": {},
    "constraints": {},
    "weights": {}
  },

  "context": {             // OPTIONAL
    "memory_items_used": [],
    "conversation_turn": 0
  }
}
```

---

# ⭐ **2. Why this is the correct CRC 1.0**

### ✔ **Deterministic**
Every field is machine‑parseable.  
No hallucinated structure.  
No free‑text contamination.

### ✔ **Persona‑aware**
Reasoning is shaped by persona metadata, but the structure is universal.

### ✔ **Replay‑safe**
`version`, `persona_revision`, `query`, and `trace_hash` allow exact reconstruction.

### ✔ **Memory‑safe**
Memory extraction becomes trivial and reliable.

### ✔ **Token‑efficient**
Optional fields are omitted when empty.  
This keeps responses small on local models.

### ✔ **Cross‑model compatible**
Works on:

- Ollama  
- vLLM  
- OpenAI  
- Claude  
- Gemini  
- llama.cpp  
- Qwen  
- DeepSeek  

### ✔ **Future‑proof**
CRC 1.1, 1.2, etc. can extend optional fields without breaking CRC 1.0.

---

# ⭐ **3. Optional Fields (Now Included in CRC 1.0)**

We folded in the two big ones:

### **metadata.tools_used**  
For future agentic workflows.

### **metadata.citations**  
For provenance and safety.

Both are optional.  
Both are omitted when empty.  
Both are essential for the long‑term vision.

This is exactly the right time to include them.

---

# ⭐ **4. The Final Prompt Template (LLM‑Safe, Token‑Efficient)**

This is the exact template your renderer should emit:

```
SYSTEM:
You are the persona described below. Use the persona configuration to shape your reasoning style, but do NOT describe the configuration itself.

Persona Configuration (JSON):
<persona JSON>

Your task:
Answer the user's query using the persona’s reasoning style.

You MUST return a single JSON object matching the following schema:

{
  "version": "1.0",
  "persona": string,
  "persona_revision": string,
  "query": string,
  "answer": string,
  "reasoning": string,
  "confidence": number,
  "risk": number,
  "dissent": array,

  "metadata": {
    "timestamp": string,
    "trace_hash": string,
    "provider": string,
    "model": string,
    "latency_ms": number,
    "token_usage": {
      "input": number,
      "output": number,
      "total": number
    },
    "tools_used": array OPTIONAL,
    "citations": array OPTIONAL
  },

  "persona_extensions": object OPTIONAL,
  "context": object OPTIONAL
}

Rules:
- Respond ONLY with valid JSON.
- Do NOT include any text outside the JSON.
- Do NOT include markdown.
- Do NOT explain the persona configuration.
- Do NOT include commentary before or after the JSON.
- OMIT optional fields entirely if they would be empty.

USER:
<query>

ASSISTANT:
```

This is the **final CRC 1.0**.
