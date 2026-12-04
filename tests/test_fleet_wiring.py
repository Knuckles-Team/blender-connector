"""CONN-BLENDER-CONNECTOR-R008: the connector registers once and the SDK suite passes.

``pyproject.toml`` declares one ``scion_sdk.connector`` entry point, and the SDK
conformance checks for startup, content surfaces and served prompts pass for it.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest
from scion_sdk.connector import resolve_connector
from scion_sdk.testing.conformance import run_check

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.spec("CONN-BLENDER-CONNECTOR-R008")
def test_one_entry_point_declares_the_connector() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    group = project["entry-points"]["scion_sdk.connector"]
    assert group == {"blender-connector": "blender_connector:connector"}


@pytest.mark.spec("CONN-BLENDER-CONNECTOR-R008")
@pytest.mark.parametrize("check", ["startup", "content_surfaces", "prompts_served"])
def test_sdk_conformance_check_passes(check, clean_upstream_env, monkeypatch) -> None:
    monkeypatch.setenv("SCION_UPSTREAMS_DISABLED", "blender")
    run_check(check, resolve_connector("blender_connector"))
