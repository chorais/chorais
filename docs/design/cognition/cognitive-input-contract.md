# ⭐ **Cognitive Input Contract (CIC) — Version 1.0 (Final)**  
### *Defines the canonical input envelope for the cognition engine.*

This is the **internal representation** the cognition engine uses before rendering.

It is NOT what the LLM sees directly — the renderer transforms CIC → (JSON or Text) depending on provider capabilities.

---

# **1. CIC 1.0 — Canonical Internal Structure**

```json
{
  "version": "1.0",
  "persona": {
    "id": "core/analyst",
    "revision": "1.0.0",
    "cognition": { ... },
    "style": { ... },
    "constraints": { ... },
    "weights": { ... }
  },

  "behaviour_state": {
    "intent": "analysis",
    "mode": "default",
    "risk_level": "medium",
    "confidence_bias": "neutral"
  },

  "context": {
    "memory_items": [],
    "conversation_turn": 0,
    "session_id": "string"
  },

  "query": "string",

  "provider_capabilities": {
    "supports_json_input": false,
    "supports_text_input": true,
    "preferred_mode": "text"   // or "json"
  },

  "trace": {
    "trace_hash": "string",
    "timestamp": "string"
  }
}
```

This is the **single source of truth** for the cognition engine.

Everything else — renderer, validator, provider adapters — consumes this.

---

# ⭐ **2. CIC 1.0 — Required Fields**

### **version**
Always `"1.0"`.

### **persona**
Full persona metadata, including revision.

### **behaviour_state**
The persona’s current cognitive mode.

### **context**
Memory, conversation turn, session metadata.

### **query**
The user’s actual question.

### **provider_capabilities**
This is the key addition you asked for.

Providers declare:

- whether they support JSON input  
- whether they support text input  
- which mode they prefer  

This allows the renderer to choose:

- **JSON canonical mode**  
- **SYSTEM/USER/ASSISTANT text mode**  

### **trace**
Used for replay and hashing.

---

# ⭐ **3. CIC 1.0 — Canonical JSON Rendering Mode**

If a provider sets:

```json
"supports_json_input": true,
"preferred_mode": "json"
```

Then the renderer produces:

```json
{
  "version": "1.0",
  "persona": { ... },
  "behaviour_state": { ... },
  "context": { ... },
  "query": "Why is the sky blue?",
  "expected_output_contract": "CRC-1.0"
}
```

This is the **canonical JSON input envelope**.

It is designed for:

- OpenAI JSON mode  
- Claude JSON mode  
- Gemini structured mode  
- future structured providers  

---

# ⭐ **4. CIC 1.0 — Canonical Text Rendering Mode**

If a provider sets:

```json
"supports_text_input": true,
"preferred_mode": "text"
```

Then the renderer produces:

```
SYSTEM:
You are the persona described below...
<persona JSON>

USER:
Why is the sky blue?

ASSISTANT:
```

This is the **canonical text envelope**.

It is designed for:

- Ollama  
- vLLM  
- llama.cpp  
- Qwen  
- DeepSeek  
- any text‑only model  

---

# ⭐ **5. CIC 1.0 — Provider Registry Metadata**

Each provider registers:

```json
{
  "provider": "ollama",
  "supports_json_input": false,
  "supports_text_input": true,
  "preferred_mode": "text"
}
```

or:

```json
{
  "provider": "openai",
  "supports_json_input": true,
  "supports_text_input": true,
  "preferred_mode": "json"
}
```

This metadata is consumed by the renderer to choose the correct mode.

---

# ⭐ **6. CIC 1.0 — Deterministic Mode Selection Algorithm**

Renderer logic:

```
if provider.supports_json_input and provider.preferred_mode == "json":
    render JSON mode
else:
    render text mode
```

This ensures:

- deterministic behaviour  
- replay stability  
- no ambiguity  
- no provider guessing  

---
