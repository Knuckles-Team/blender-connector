"""What Blender provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""


from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Drive a running Blender session from an assistant: build scenes, edit materials "
        "and review the viewport through Blender's MCP add-on."
    ),
    asks=(
        "Is Blender running and reachable, and which version is it?",
        "Which Blender tool groups are available to me, and can you switch on the materials one?",
        "Show me the health of every Blender tool group this connector proxies.",
    ),
    example=ProfileExample(
        tool="handshake",
        arguments={},
        text="Checks that Blender is reachable and reports whether the toolchain is ready; nothing in the scene changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Check Blender",
            can_do="Confirm that Blender and its add-on server are running before any scene work.",
            tools=("handshake",),
        ),
        ProfilePurpose(
            purpose="Tool groups",
            can_do="List, show, hide and check the health of the Blender tool groups this connector proxies.",
            tools=("registry_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="BLENDER_HOST",
            required=False,
            meaning="Host where the Blender add-on server listens (default localhost).",
            example="localhost",
        ),
        ProfileSetting(
            name="BLENDER_PORT",
            required=False,
            meaning="Port of the Blender add-on server (default 9876).",
            example="9876",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Blender",
    profile=PROFILE,
)
