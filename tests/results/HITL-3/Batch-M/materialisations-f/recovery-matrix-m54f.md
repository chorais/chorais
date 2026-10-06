# M.5.4.F Recovery Matrix

Heuristic classification (observational only — no runtime parser/validator).

| model | complete | recoverable | partially_recoverable | unrecoverable | strict JSON | strict rate | trunc-JSON repairable |
|---|---|---|---|---|---|---|---|
| model-a | 256 | 1 | 74 | 5 | 147 | 0.4375 | 0/0 |
| model-b | 229 | 0 | 95 | 12 | 165 | 0.4911 | 0/0 |

## Container distribution

- model-a: {"json": 147, "json-malformed": 7, "markdown-labelled": 146, "markdown-light": 10, "prose": 26}
- model-b: {"json": 165, "json-malformed": 2, "markdown-labelled": 131, "markdown-light": 1, "prose": 37}

## Container x recovery (cross-tab)

### model-a

```json
{
  "json": {
    "complete": 128,
    "partially_recoverable": 19
  },
  "json-malformed": {
    "partially_recoverable": 6,
    "recoverable": 1
  },
  "markdown-labelled": {
    "complete": 128,
    "partially_recoverable": 18
  },
  "markdown-light": {
    "partially_recoverable": 10
  },
  "prose": {
    "partially_recoverable": 21,
    "unrecoverable": 5
  }
}
```

### model-b

```json
{
  "json": {
    "complete": 130,
    "partially_recoverable": 35
  },
  "json-malformed": {
    "partially_recoverable": 2
  },
  "markdown-labelled": {
    "complete": 99,
    "partially_recoverable": 30,
    "unrecoverable": 2
  },
  "markdown-light": {
    "partially_recoverable": 1
  },
  "prose": {
    "partially_recoverable": 27,
    "unrecoverable": 10
  }
}
```

