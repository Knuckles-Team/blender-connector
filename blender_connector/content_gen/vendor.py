"""The vendored content tier: the absorbed blender-skills at their lock."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

from .errors import CONTENT_VENDOR_MISSING, ContentError

#: The connector-authored file that names the upstream; not vendored, so
#: the lock never holds it.
NOTICE_FILE = "NOTICE.md"


@dataclass(frozen=True)
class VendorSkill:
    """One absorbed skill: what it serves and the entry the review runs."""

    name: str
    provides: str
    entry: str


@dataclass(frozen=True)
class VendorFile:
    """One vendored file and the digest the lock pins."""

    path: str
    sha256: str
    bytes: int


@dataclass(frozen=True)
class VendorLock:
    """The pinned blender-skills revision and every file it serves."""

    upstream: str
    revision: str
    version: str
    licence: str
    copyright: str
    package_dir: str
    skills: tuple[VendorSkill, ...]
    files: tuple[VendorFile, ...]


def load_vendor_lock(path: Path) -> VendorLock:
    """Read the vendor lock; an unreadable or incomplete lock refuses."""
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ContentError(
            CONTENT_VENDOR_MISSING, f"lock unreadable: {path}"
        ) from exc
    try:
        return VendorLock(
            upstream=doc["upstream"],
            revision=doc["revision"],
            version=doc["version"],
            licence=doc["licence"],
            copyright=doc["copyright"],
            package_dir=doc["package_dir"],
            skills=tuple(VendorSkill(**skill) for skill in doc["skills"]),
            files=tuple(VendorFile(**entry) for entry in doc["files"]),
        )
    except (KeyError, TypeError) as exc:
        raise ContentError(
            CONTENT_VENDOR_MISSING, f"lock incomplete: {exc}"
        ) from exc


def verify_vendor_lock(vendor_dir: Path, lock: VendorLock) -> None:
    """Every vendored file matches its lock entry and none escapes the lock.

    A locked file that is absent, edited past its digest or sized past
    its bytes refuses, and so does any file on disk that the lock does
    not name. The connector-authored ``NOTICE.md`` is exempt.
    """
    locked = {entry.path: entry for entry in lock.files}
    for entry in lock.files:
        path = vendor_dir / entry.path
        if not path.is_file():
            raise ContentError(
                CONTENT_VENDOR_MISSING, f"locked file absent: {entry.path}"
            )
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != entry.sha256 or path.stat().st_size != entry.bytes:
            raise ContentError(
                CONTENT_VENDOR_MISSING,
                f"digest differs from the lock: {entry.path}",
            )
    on_disk = {
        str(candidate.relative_to(vendor_dir))
        for candidate in vendor_dir.rglob("*")
        if candidate.is_file() and candidate.name != NOTICE_FILE
    }
    escaped = sorted(on_disk - locked.keys())
    if escaped:
        raise ContentError(
            CONTENT_VENDOR_MISSING,
            f"vendored files without a lock entry: {', '.join(escaped)}",
        )
