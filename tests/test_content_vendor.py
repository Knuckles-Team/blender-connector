"""CONN-BLENDER-CONNECTOR-CONTENT-R011: the vendored skills keep their lock.

The absorbed blender-skills serve as vendored content: every file
matches its lock entry and none escapes the lock, the attribution names
the upstream, its revision and its licence, and the served skill surface
lists the absorbed skills with their entries.
"""

from __future__ import annotations

import shutil
import tomllib
from pathlib import Path

import pytest

from blender_connector.content_gen.errors import (
    CONTENT_VENDOR_MISSING,
    ContentError,
)
from blender_connector.content_gen.skill import render_skill
from blender_connector.content_gen.sources import load_app_source, load_snapshot
from blender_connector.content_gen.vendor import load_vendor_lock, verify_vendor_lock

REPO_ROOT = Path(__file__).resolve().parent.parent
LOCK_PATH = REPO_ROOT / "content" / "vendor" / "blender-skills.lock.json"
VENDOR_DIR = REPO_ROOT / "blender_connector" / "content" / "vendor" / "blender-skills"

pytestmark = pytest.mark.spec("CONN-BLENDER-CONNECTOR-CONTENT-R011")


def _lock():
    return load_vendor_lock(LOCK_PATH)


@pytest.mark.spec("CONN-BLENDER-CONNECTOR-CONTENT-R011")
def test_the_vendored_skills_keep_their_attribution() -> None:
    lock = _lock()
    assert lock.licence == "MIT"
    assert "EL4CTEO" in lock.copyright
    assert lock.revision == "d26a1324ab74b5e1b952b1f7d5e776231d3aae8e"
    notice = (VENDOR_DIR / "NOTICE.md").read_text(encoding="utf-8")
    assert lock.revision in notice
    assert lock.upstream in notice
    assert lock.licence in notice
    assert (VENDOR_DIR / "LICENSE").is_file()
    verify_vendor_lock(VENDOR_DIR, lock)


@pytest.mark.spec("CONN-BLENDER-CONNECTOR-CONTENT-R011")
def test_the_served_skill_surface_lists_the_absorbed_skills() -> None:
    source = load_app_source(REPO_ROOT / "content" / "apps" / "blender.yml")
    snapshot = load_snapshot(REPO_ROOT / "content" / "snapshots" / "blender.tools.json")
    vendor = _lock()
    text = render_skill(source, snapshot, vendor)
    assert "## Absorbed skills" in text
    for skill in vendor.skills:
        assert skill.name in text
        assert skill.entry in text
    committed = (
        REPO_ROOT / "blender_connector" / "skills" / "blender" / "SKILL.md"
    ).read_text(encoding="utf-8")
    assert "## Absorbed skills" in committed
    for skill in vendor.skills:
        assert skill.name in committed


@pytest.mark.spec("CONN-BLENDER-CONNECTOR-CONTENT-R011")
def test_a_vendored_file_without_a_lock_entry_refuses(tmp_path: Path) -> None:
    lock = _lock()
    dest = tmp_path / "vendor"
    shutil.copytree(VENDOR_DIR, dest)
    verify_vendor_lock(dest, lock)
    (dest / "blender-core" / "scripts" / "sneaky.py").write_text(
        "x = 1", encoding="utf-8"
    )
    with pytest.raises(ContentError) as escaped:
        verify_vendor_lock(dest, lock)
    assert escaped.value.code == CONTENT_VENDOR_MISSING
    assert "sneaky.py" in str(escaped.value)
    (dest / "blender-core" / "scripts" / "sneaky.py").unlink()
    edited = dest / "blender-asset-qa" / "scripts" / "qa_check.py"
    edited.write_text(
        edited.read_text(encoding="utf-8") + "\n# edited\n", encoding="utf-8"
    )
    with pytest.raises(ContentError) as digest:
        verify_vendor_lock(dest, lock)
    assert digest.value.code == CONTENT_VENDOR_MISSING
    assert "qa_check.py" in str(digest.value)


@pytest.mark.spec("CONN-BLENDER-CONNECTOR-CONTENT-R011")
def test_only_the_vendored_files_are_outside_the_complexity_census() -> None:
    tool = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))[
        "tool"
    ]
    counted = tuple(tool["complexity"]["census_paths"])
    vendored = VENDOR_DIR.relative_to(REPO_ROOT).as_posix()
    assert tool["pipelines"]["connector"]["vendored"] == [vendored]
    for path in (REPO_ROOT / "blender_connector").rglob("*.py"):
        name = path.relative_to(REPO_ROOT).as_posix()
        inside = any(name == item or name.startswith(f"{item}/") for item in counted)
        assert inside != name.startswith(f"{vendored}/"), name
