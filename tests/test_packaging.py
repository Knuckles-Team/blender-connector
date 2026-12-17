"""CONN-BLENDER-CONNECTOR-R020: the connector runs on the SDK it declares."""

from __future__ import annotations

import tomllib
from importlib import metadata
from pathlib import Path

import pytest
from packaging.requirements import Requirement

pytestmark = pytest.mark.spec("CONN-BLENDER-CONNECTOR-R020")


def test_the_sdk_pin_is_the_current_line() -> None:
    project = tomllib.loads(
        (Path(__file__).resolve().parent.parent / "pyproject.toml").read_text(
            encoding="utf-8"
        )
    )["project"]
    declared = next(
        dep for dep in project["dependencies"] if dep.startswith("scion-sdk")
    )
    assert Requirement(declared).name == "scion-sdk"
    assert project["optional-dependencies"]["mcp"] == [declared]
    assert project["optional-dependencies"]["all"] == [declared]
    installed = metadata.version("scion-sdk")
    assert Requirement(declared).specifier.contains(installed, prereleases=True), (
        declared,
        installed,
    )
