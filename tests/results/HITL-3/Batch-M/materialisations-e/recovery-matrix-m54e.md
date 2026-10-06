# M.5.4.E Recovery Matrix

Heuristic classification (observational only — no runtime parser/validator).

| model | complete | recoverable | partially_recoverable | unrecoverable | strict JSON | strict rate | trunc-JSON repairable |
|---|---|---|---|---|---|---|---|
| model-a | 215 | 29 | 85 | 7 | 110 | 0.3274 | 29/39 |
| model-b | 156 | 43 | 115 | 22 | 104 | 0.3095 | 43/62 |

## Container distribution

- model-a: {"json": 110, "json-malformed": 4, "json-truncated": 39, "markdown-labelled": 146, "markdown-light": 9, "prose": 28}
- model-b: {"json": 104, "json-malformed": 1, "json-truncated": 62, "markdown-labelled": 128, "markdown-light": 4, "prose": 37}

## Container x recovery (cross-tab)

### model-a

```json
{
  "json": {
    "complete": 98,
    "partially_recoverable": 12
  },
  "json-malformed": {
    "partially_recoverable": 4
  },
  "json-truncated": {
    "partially_recoverable": 10,
    "recoverable": 29
  },
  "markdown-labelled": {
    "complete": 117,
    "partially_recoverable": 28,
    "unrecoverable": 1
  },
  "markdown-light": {
    "partially_recoverable": 9
  },
  "prose": {
    "partially_recoverable": 22,
    "unrecoverable": 6
  }
}
```

### model-b

```json
{
  "json": {
    "complete": 82,
    "partially_recoverable": 22
  },
  "json-malformed": {
    "partially_recoverable": 1
  },
  "json-truncated": {
    "partially_recoverable": 19,
    "recoverable": 43
  },
  "markdown-labelled": {
    "complete": 74,
    "partially_recoverable": 49,
    "unrecoverable": 5
  },
  "markdown-light": {
    "partially_recoverable": 1,
    "unrecoverable": 3
  },
  "prose": {
    "partially_recoverable": 23,
    "unrecoverable": 14
  }
}
```

