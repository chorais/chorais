# M.5.4.E Provider Configuration Matrix

Generated: 2026-10-05T15:19:08.380618+00:00  
Endpoint host: http://192.168.68.86:11434  
Ollama version: 0.35.1

| model | tag | context_length | thinking | modelfile parameters | num_predict in defaults |
|---|---|---|---|---|---|
| gemma4:12b | a | 262144 | True | `{'draft_num_predict': '3', 'temperature': '1', 'top_k': '64', 'top_p': '0.95'}` | False |
| gemma4:26b | b | 262144 | True | `{'temperature': '1', 'top_k': '64', 'top_p': '0.95'}` | False |

## Runtime request controls (delegated corpus path)

```json
{
  "payload": {
    "model": "requested persona model",
    "prompt": "rendered accepted D-6 prompt",
    "stream": false,
    "think": false,
    "options": {
      "temperature": 0.0,
      "num_predict": 512
    }
  },
  "source": "OllamaCorpusBackend.invoke (script bridge; carriage passthrough)",
  "budget_source": "PersonaExecutor default 512 (persona fields declare provider+model only)"
}
```

## Completion-budget ownership citations (E-1)

- **PersonaExecutor provider-config default (delegated corpus path)** — `chorais/runtime/persona_executor.py` lines [639, 873, 987, 1135]: provider_cfg.get('max_tokens', 512) and fields default 512. Authority: chorais host (configuration). Overridable: persona-declared provider config / persona fields (max_tokens).
- **Corpus bridge (script-local ProviderBackend)** — `m5s4d6-provider-corpus.py (OllamaCorpusBackend.invoke)` lines [253, 256]: num_predict = int(request.parameters.get('max_tokens', 512)); stream=False; think=False. Authority: bridge (executes the host-declared budget verbatim). Overridable: no — carriage passthrough only.
- **Generic provider backend (production adapter library)** — `chorais/providers/ollama_llm.py` lines [28, 41]: num_predict = int(request.parameters.get('max_tokens', 512)); claims supports_streaming=True. Authority: adapter (same host-default pattern; not the delegated corpus path). Overridable: via request parameters.
- **Legacy cognition provider client** — `cognition/provider/ollama.py` lines [25, 31, 41]: default max_tokens=512; env OLLAMA_MAX_TOKENS; no 'stream' key (ollama NDJSON default). Authority: client configuration (env-overridable; not the delegated corpus path). Overridable: OLLAMA_MAX_TOKENS environment variable.
- **Chord lowering default metadata (different layer)** — `chorais/chord/pipeline_v2/assembly_lowering.py` lines [143, 153]: max_tokens: 4096 default at assembly lowering. Authority: chord pipeline (upstream of persona execution; not exercised by the delegated corpus path). Overridable: assembly metadata.
