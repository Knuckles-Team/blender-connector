"""CONN-BLENDER-CONNECTOR-CONTENT-R008: the kit review stays inside safe mode.

``scripts/smoke_images.py`` runs the same scripts under the real safe mode and in a real Blender.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path

import pytest

from blender_connector.content_gen.sources import load_app_source
from scripts import smoke_images

ROOT = Path(__file__).resolve().parent.parent
SOURCE = load_app_source(ROOT / "content" / "apps" / "blender.yml")
ALLOWED_IMPORTS = {"bpy", "bmesh", "mathutils", "math", "json"}
BLOCKED_NAMES = {"open", "exec", "eval", "compile", "__import__", "binary_path"}

pytestmark = pytest.mark.spec("CONN-BLENDER-CONNECTOR-CONTENT-R008")


def _scripts() -> list[tuple[str, str]]:
    return [
        (func.name, json.loads(step.args)["code"])
        for func in SOURCE.functionalities
        for step in func.steps
        if step.tool == "execute_blender_code" and '"code"' in step.args
    ]


@pytest.mark.parametrize(("name", "code"), _scripts())
def test_every_script_stays_inside_safe_mode(name: str, code: str) -> None:
    tree = ast.parse(code)
    imports = {
        alias.name.split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.Import)
        for alias in node.names
    } | {
        (node.module or "").split(".")[0]
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
    }
    assert imports <= ALLOWED_IMPORTS, name
    names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
    names |= {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    assert not names & BLOCKED_NAMES, name


def test_the_smoke_run_names_each_step_that_gives_no_result() -> None:
    good = [
        "IMPORTED kit_review 1",
        "MESH Cube 12",
        "CHECKED True []",
        "ROUNDTRIP True",
    ]
    assert smoke_images.check_review(good) == []
    refused = ["line 1: import of 'sys' is not allowed", *good[1:3], "ROUNDTRIP False"]
    assert len(smoke_images.check_review(refused)) == 2


def test_the_smoke_run_uses_the_scripts_of_the_review() -> None:
    scripts = smoke_images.review_scripts()
    assert len(scripts) == 4
    assert not any(
        "<" + name in text for text in scripts for name in ("glb", "temp", "review")
    )
