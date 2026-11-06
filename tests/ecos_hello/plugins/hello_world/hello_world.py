"""ECOS-HELLO canonical plugin behaviour.

The hello_world plugin's callable action. ECOS-HELLO validates the plugin
through admission, discovery, matching, candidate production, selection and
admission — it does not execute the behaviour through the platform (runtime
execution belongs to future tranches). The module is nonetheless real and
functional: it is imported and sanity-checked by the consumer validation so
the plugin remains usable when runtime execution arrives.

The binding between this behaviour module and the platform runtime is a
future concern (ECOS-E): ECOS-CORE deliberately provides no execution
surface (ADR-0104 §15.2), so nothing here touches platform internals.
"""

from __future__ import annotations

__all__ = ["greet", "ACTIONS"]


def greet(name: str = "world") -> str:
    """The hello-world action: greet a named subject."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("hello-world requires a non-empty 'name'")
    return f"Hello, {name}"


ACTIONS = {"greet": greet}