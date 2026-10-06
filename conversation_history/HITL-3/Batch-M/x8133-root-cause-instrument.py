import copy, sys, json
sys.path.insert(0, "$PROJECT_ROOT")

from chorais.scena import execution_envelope as ee
from chorais.execution import runtime_evaluator_invocation as rev

scena_captures = []   # (stage_idx, payload_copy, hash)
meta_captures = []    # (stage_idx, execution_meta_copy)

_orig_compute = ee._compute_scena_hash
def _wrapped_compute(scena_config, scena_metadata, scena_caps):
    payload = {
        "run_id": scena_config.run_id,
        "assembly_id": scena_config.assembly_id,
        "parameters_hash": scena_config.parameters_hash,
        "created_at": scena_config.created_at.isoformat(),
        "owner": scena_config.owner,
        "version": scena_config.version,
        "posture": scena_config.posture,
        "metadata_extensions": ee._stable_meta(scena_metadata),
        "capabilities": {
            "required_providers": sorted(scena_caps.required_providers),
            "required_personas": sorted(scena_caps.required_personas),
            "required_pipes": sorted(scena_caps.required_pipes),
            "required_posture": scena_caps.required_posture,
            "supports_streaming": scena_caps.supports_streaming,
            "input_schema": scena_caps.input_schema,
            "output_schema": scena_caps.output_schema,
        },
    }
    result = _orig_compute(scena_config, scena_metadata, scena_caps)
    scena_captures.append((copy.deepcopy(payload), result))
    return result
ee._compute_scena_hash = _wrapped_compute

_orig_build = rev.RuntimeMetadataBuilder.build
def _wrapped_build(execution_context, **kw):
    md = _orig_build(execution_context, **kw)
    meta_captures.append((copy.deepcopy(md.execution.canonical_payload()), copy.deepcopy(md.scena.canonical_payload())))
    return md
rev.RuntimeMetadataBuilder.build = staticmethod(_wrapped_build)

from chorais.execution.replay_engine import run_replay_canonicalization_stage

hit = None
for attempt in range(300):
    scena_captures.clear()
    meta_captures.clear()
    stage_a = run_replay_canonicalization_stage()
    n = len(scena_captures)
    stage_b = run_replay_canonicalization_stage()
    if stage_a.canonical_payload() != stage_b.canonical_payload():
        hit = (attempt, n, len(scena_captures) - n)
        break
    if attempt % 20 == 0:
        print(f"attempt {attempt}: clean", flush=True)

if hit is None:
    print("NO DIVERGENCE in 300 attempts")
    sys.exit(0)

attempt, n_a, n_b = hit
print(f"DIVERGENCE at attempt {attempt}: builds stage_a={n_a} stage_b={n_b}")
half = len(scena_captures) // 2
for i in range(min(n_a, n_b)):
    p1, h1 = scena_captures[i]
    p2, h2 = scena_captures[i + n_a]
    if h1 != h2:
        print(f"BUILD {i}: scena_hash a={h1} b={h2}")
        if p1 == p2:
            print("SCENA PAYLOADS IDENTICAL -> nondeterminism inside canonical_hash path")
        else:
            def walk(a, b, path):
                if type(a) is not type(b):
                    print(f"  TYPE {path}: {type(a)} vs {type(b)}")
                    return
                if isinstance(a, dict):
                    for k in sorted(set(a) | set(b)):
                        if k not in a: print(f"  ADD {path}.{k}: {b[k]!r}")
                        elif k not in b: print(f"  DEL {path}.{k}: {a[k]!r}")
                        else: walk(a[k], b[k], f"{path}.{k}")
                elif isinstance(a, list):
                    if a != b: print(f"  LIST {path}: a={a!r} b={b!r}")
                else:
                    if a != b: print(f"  VAL {path}: a={a!r} b={b!r}")
            walk(p1, p2, "payload")
        break
else:
    print("scena_hash identical across ALL captured builds despite divergence!")
    print("stage_a scena hashes:", [h for _, h in scena_captures[:n_a]][:4])
    print("stage_b scena hashes:", [h for _, h in scena_captures[n_a:]][:4])

for i in range(min(n_a, n_b)):
    em1, sm1 = meta_captures[i]
    em2, sm2 = meta_captures[i + n_a]
    if em1 != em2:
        print(f"META BUILD {i} execution_a={json.dumps(em1, sort_keys=True)}")
        print(f"META BUILD {i} execution_b={json.dumps(em2, sort_keys=True)}")
        break
    if sm1 != sm2:
        print(f"META BUILD {i} scena_a={json.dumps(sm1, sort_keys=True)}")
        print(f"META BUILD {i} scena_b={json.dumps(sm2, sort_keys=True)}")
        break
