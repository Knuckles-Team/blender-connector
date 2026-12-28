"""Smoke test of the two images started by ``deploy/compose.yml`` (CONN-BLENDER-CONNECTOR-R018).

    python scripts/smoke_images.py [http://127.0.0.1:8000/mcp]

Waits for the connector, then checks four things through it: the readiness tool reports the
add-on socket reachable, ``blender_get_scene_info`` answers with scene data, a rendered
``blender_look`` returns an image, and the scripts of the kit review run under safe mode on a
model that the smoke test exports first. Each check is a pure function of the tool result.
"""

from __future__ import annotations

import asyncio
import json
import sys
import time
from pathlib import Path
from typing import Any

import yaml

DEFAULT_URL = "http://127.0.0.1:8000/mcp"
READY_TIMEOUT_S = 300.0
POLL_S = 5.0


def check_handshake(result: dict[str, Any]) -> list[str]:
    """Problems with the readiness result; empty when the add-on socket is reachable."""
    problems = []
    if not result.get("command_found"):
        problems.append("the upstream command is not on PATH in the connector image")
    if not (result.get("addon_socket") or {}).get("reachable"):
        problems.append(
            f"the add-on socket is not reachable: {(result.get('addon_socket') or {}).get('error')}"
        )
    return problems


def check_scene(text: str) -> list[str]:
    """Problems with the scene answer; empty when it carries scene data."""
    lowered = text.lower()
    if "timeout" in lowered or "not connected" in lowered:
        return [f"the scene query reports no Blender: {text[:200]}"]
    if "object" not in lowered and "scene" not in lowered:
        return [f"the scene answer holds no scene data: {text[:200]}"]
    return []


def check_look(content: list[Any]) -> list[str]:
    """Problems with the rendered view; empty when an image came back."""
    images = [
        item
        for item in content
        if getattr(item, "type", None) == "image" and getattr(item, "data", "")
    ]
    return [] if images else ["the rendered view returned no image"]


def _text(content: list[Any]) -> str:
    return " ".join(
        getattr(item, "text", "")
        for item in content
        if getattr(item, "type", None) == "text"
    )


def check_review(outputs: list[str]) -> list[str]:
    """Problems with the kit review; empty when every script ran and gave its line."""
    marks = ("IMPORTED kit_review", "MESH ", "CHECKED True", "ROUNDTRIP True")
    return [
        f"the kit review gives no {mark.strip()!r}: {text[:300]}"
        for mark, text in zip(marks, outputs, strict=True)
        if mark not in text
    ]


def _yaml(*parts: str) -> dict[str, Any]:
    path = Path(__file__).resolve().parent.parent.joinpath(*parts)
    return dict(yaml.safe_load(path.read_text(encoding="utf-8")))


def _bind(script: str) -> str:
    """The script with its placeholders set to files in the folder both containers share."""
    services = _yaml("deploy", "compose.yml")["services"]
    shared = set(services["connector"]["volumes"]) & {
        volume for volume in services["blender"]["volumes"] if isinstance(volume, str)
    }
    folder = shared.pop().partition(":")[2]
    return (
        script.replace("<glb_path>", f"{folder}/smoke-kit.glb")
        .replace("<temp_path>", f"{folder}/smoke-kit-copy")
        .replace("<review_scene>", "kit_review")
    )


def review_scripts() -> list[str]:
    """The scripts of the authored kit review, bound to files both containers can reach."""
    document = _yaml("content", "apps", "blender.yml")
    review = next(
        item
        for item in document["functionality"]
        if item["name"] == "export_and_validate_kit"
    )
    return [
        _bind(json.loads(step["args"])["code"])
        for step in review["steps"]
        if step["tool"] == "execute_blender_code"
    ]


#: Exports one cube with a material: the model that the review then loads.
MODEL_SCRIPT = """import bpy
bpy.ops.mesh.primitive_cube_add()
cube = bpy.context.object
cube.data.materials.append(bpy.data.materials.new("smoke"))
bpy.ops.export_scene.gltf(filepath="<glb_path>", export_format="GLB", use_selection=True)
print("MODEL")"""


async def _review(client: Any) -> list[str]:
    outputs = []
    for script in [_bind(MODEL_SCRIPT), *review_scripts()]:
        result = await client.call_tool(
            "blender_execute_blender_code", {"code": script}, raise_on_error=False
        )
        outputs.append(_text(result.content))
    if "MODEL" not in outputs[0]:
        return [f"the model of the review is not exported: {outputs[0][:300]}"]
    return check_review(outputs[1:])


async def _connect(url: str) -> Any:
    """Open one client session, retrying until the connector listens.

    ``docker compose up -d`` returns before the connector listens, so a failed connection is
    retried until the deadline. The whole smoke then runs in this one session: the SDK refuses
    a request id it has already served, and every new session numbers its requests from one.
    """
    from fastmcp import Client

    deadline = time.monotonic() + READY_TIMEOUT_S
    while True:
        client = Client(url)
        try:
            await client.__aenter__()
        except Exception:  # the connector is not listening yet
            if time.monotonic() >= deadline:
                raise
            await asyncio.sleep(POLL_S)
        else:
            return client


async def _wait_ready(client: Any) -> dict[str, Any]:
    deadline = time.monotonic() + READY_TIMEOUT_S
    last: dict[str, Any] = {}
    while time.monotonic() < deadline:
        result = await client.call_tool("handshake", {})
        last = dict(result.data or {})
        if not check_handshake(last):
            return last
        await asyncio.sleep(POLL_S)
    return last


async def run(url: str) -> list[str]:
    client = await _connect(url)
    try:
        problems = check_handshake(await _wait_ready(client))
        scene = await client.call_tool("blender_get_scene_info", {})
        problems += check_scene(_text(scene.content))
        look = await client.call_tool(
            "blender_look", {"shading": "rendered", "max_size": 256}
        )
        problems += check_look(look.content)
        problems += await _review(client)
    finally:
        await client.__aexit__(None, None, None)
    return problems


def main(argv: list[str]) -> int:
    problems = asyncio.run(run(argv[1] if len(argv) > 1 else DEFAULT_URL))
    for problem in problems:
        print(f"smoke: {problem}", file=sys.stderr)
    print("smoke: ok" if not problems else "smoke: failed", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
