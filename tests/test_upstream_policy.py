"""CONN-BLENDER-CONNECTOR-R024: the served upstream stays in its MIT era."""

from __future__ import annotations

from pathlib import Path

import pytest

from blender_connector.content_gen.errors import (
    UPSTREAM_POLICY_VIOLATION,
    ContentError,
)
from blender_connector.content_gen.policy import check_upstream_policy

ROOT = Path(__file__).resolve().parent.parent
PYPROJECT = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
RESEARCH = (ROOT / "specs" / "blender-connector" / "research.md").read_text(
    encoding="utf-8"
)

pytestmark = pytest.mark.spec("CONN-BLENDER-CONNECTOR-R024")


def test_the_policy_names_the_cliff_and_the_served_era() -> None:
    pin = check_upstream_policy(PYPROJECT, RESEARCH)
    assert PYPROJECT.count(f"mcp-for-blender=={pin}") >= 2
    assert "MIT up to and including release 2.4.0" in RESEARCH
    assert "GPL-3.0-or-later from release 2.4.1" in RESEARCH


@pytest.mark.parametrize(
    ("pyproject", "research"),
    [
        (PYPROJECT.replace("==2.3.3", "==2.4.1"), RESEARCH.replace("2.3.3", "2.4.1")),
        (PYPROJECT.replace("==2.3.3", "==2.3.4", 1), RESEARCH),
        (PYPROJECT.replace("==2.3.3", "==2.3.4"), RESEARCH),
        ("", RESEARCH),
    ],
    ids=["gpl-release", "pins-differ", "unrecorded-pin", "no-pin"],
)
def test_a_pin_outside_the_mit_era_is_refused(pyproject: str, research: str) -> None:
    with pytest.raises(ContentError) as refused:
        check_upstream_policy(pyproject, research)
    assert refused.value.code == UPSTREAM_POLICY_VIOLATION
