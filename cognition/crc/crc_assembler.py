"""
Module: crc_assembler
Reference CEIT-1.8: CRC‑Logical Core Assembly.

This module implements a deterministic core representation for a CRC response.
The result is intended to be wrapped by CEIT‑1.9 which will inject runtime
metadata such as timestamps, provider information and token usage.
"""

from __future__ import annotations


def assemble_crc_logical(cic_data: dict, normalised: dict) -> dict:
    """Assemble a deterministic CRC logical core from CIC‑1.0 input and
    CEIT‑1.7 normalized provider output.

    The returned dictionary contains only the fields defined in the
    *CRC‑logical* schema and is fully deterministic – no timestamps,
    hashing, or runtime metadata are included.

    Parameters
    ----------
    cic_data:
        Raw CIC‑1.0 input data.  Expected keys: ``persona``, ``persona_revision``
        (both required), ``query`` (required), ``context`` and
        ``persona_extensions`` are optional.
    normalised:
        Normalized provider output from CEIT‑1.7.  Expected keys: ``answer``,
        ``reasoning``, ``confidence``, ``risk`` – all required; ``dissent`` is
        optional.

    Returns
    -------
    dict
        A deterministic CRC logical object.
    """

    # ---------- Extract CIC fields (required and optional) -----------------
    persona = cic_data.get("persona")
    persona_revision = cic_data.get("persona_revision")
    query = cic_data.get("query")
    context = cic_data.get("context")
    persona_extensions = cic_data.get("persona_extensions")

    # ---------- Extract normalised fields ---------------------------------
    answer = normalised.get("answer")
    reasoning = normalised.get("reasoning")
    confidence = normalised.get("confidence")
    risk = normalised.get("risk")
    dissent = normalised.get("dissent", [])

    # ---------- Build deterministic core ---------------------------------
    core: dict[str, object] = {
        "version": "1.0",
        "persona": persona if persona is not None else "",
        "persona_revision": persona_revision if persona_revision is not None else "",
        "query": query if query is not None else "",
        "answer": answer if answer is not None else "",
        "reasoning": reasoning if reasoning is not None else "",
        "confidence": confidence if confidence is not None else 0.0,
        "risk": risk if risk is not None else 0.0,
    }

    # Optional fields – include only when non‑empty
    if isinstance(dissent, list) and dissent:
        core["dissent"] = dissent

    if isinstance(persona_extensions, dict) and persona_extensions:
        core["persona_extensions"] = persona_extensions

    if isinstance(context, dict) and context:
        core["context"] = context

    # Return a copy to guarantee immutability of inputs (no side effects)
    return core.copy()
