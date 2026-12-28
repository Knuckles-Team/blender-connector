"""The licence era of the wrapped upstream (CONN-BLENDER-CONNECTOR-R024)."""

from __future__ import annotations

import re

from .errors import UPSTREAM_POLICY_VIOLATION, ContentError

#: The first published release of the upstream that is no longer MIT.
FIRST_GPL_RELEASE = (2, 4, 1)

_PIN = re.compile(r"mcp-for-blender==([0-9]+(?:\.[0-9]+)*)")
_SERVED = re.compile(r"Served upstream version: `([0-9.]+)`")


def check_upstream_policy(pyproject: str, research: str) -> str:
    """The one pinned upstream version; refuse a pin outside the policy."""
    pins = sorted(set(_PIN.findall(pyproject)))
    if len(pins) != 1:
        raise ContentError(UPSTREAM_POLICY_VIOLATION, f"one pin expected, got {pins}")
    pin = pins[0]
    if tuple(int(part) for part in pin.split(".")) >= FIRST_GPL_RELEASE:
        raise ContentError(UPSTREAM_POLICY_VIOLATION, f"{pin} is not an MIT release")
    if _SERVED.findall(research) != [pin]:
        raise ContentError(
            UPSTREAM_POLICY_VIOLATION, f"research.md does not record the pin {pin}"
        )
    return pin
