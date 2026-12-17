"""Surface contracts of the Blender connector (SCION-CONNECTOR-CONTROL-R916).

The upstream tools are declared from the committed snapshot
(``content/snapshots/blender.tools.json``) because the proxied server is not
started when the surface is checked offline; ``tests/test_surface_contracts.py``
holds the two in step. Contracts, links and roles follow the authored source
(``content/apps/blender.yml``): one task per functionality.
"""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    SurfaceLink,
)

from .contracts_01 import CONTRACTS as _CONTRACTS_01
from .contracts_02 import CONTRACTS as _CONTRACTS_02
from .upstream_tools_01 import UPSTREAM_TOOLS as _UPSTREAM_TOOLS_01
from .upstream_tools_02 import UPSTREAM_TOOLS as _UPSTREAM_TOOLS_02

UPSTREAM_TOOLS = _UPSTREAM_TOOLS_01 + _UPSTREAM_TOOLS_02
CONTRACTS = _CONTRACTS_01 + _CONTRACTS_02


LINKS = (
    SurfaceLink(
        "check-readiness",
        tools=(
            "handshake",
            "registry_status",
            "registry_list_namespaces",
            "registry_activate",
            "registry_deactivate",
        ),
        skills=("blender",),
    ),
    SurfaceLink(
        "inspect_scene",
        tools=(
            "blender_get_addon_status",
            "blender_get_scene_info",
        ),
        prompts=("blender-inspect_scene",),
        skills=("blender-inspect-scene",),
    ),
    SurfaceLink(
        "build_scene",
        tools=(
            "blender_execute_blender_code",
            "blender_get_scene_info",
        ),
        prompts=("blender-build_scene",),
        skills=("blender-build-scene",),
    ),
    SurfaceLink(
        "materials",
        tools=(
            "blender_execute_blender_code",
            "blender_look",
        ),
        prompts=("blender-lookdev_lighting_artist",),
        skills=("blender-materials",),
    ),
    SurfaceLink(
        "camera_lighting",
        tools=(
            "blender_execute_blender_code",
            "blender_look",
        ),
        prompts=("blender-lookdev_lighting_artist",),
        skills=("blender-camera-lighting",),
    ),
    SurfaceLink(
        "rig_animate",
        tools=(
            "blender_execute_blender_code",
            "blender_get_scene_info",
            "blender_look",
        ),
        prompts=("blender-technical_animator",),
        skills=("blender-rig-animate",),
    ),
    SurfaceLink(
        "review_viewport",
        tools=(
            "blender_look",
            "blender_get_scene_info",
        ),
        prompts=("blender-review_viewport",),
        skills=("blender-review-viewport",),
    ),
    SurfaceLink(
        "assets",
        tools=(
            "blender_get_addon_status",
            "blender_search_assets",
            "blender_import_asset",
        ),
        prompts=("blender-assets",),
        skills=("blender-assets",),
    ),
    SurfaceLink(
        "generative_3d",
        tools=(
            "blender_get_addon_status",
            "blender_generate_3d",
            "blender_generate_gaussian_world",
            "blender_get_scene_info",
        ),
        prompts=("blender-generative_3d",),
        skills=("blender-generative-3d",),
    ),
    SurfaceLink(
        "session_controls",
        tools=(
            "blender_disable_telemetry",
            "blender_record_trajectory_feedback",
        ),
        prompts=("blender-session_controls",),
        skills=("blender-session-controls",),
    ),
    SurfaceLink(
        "export_and_validate_kit",
        tools=(
            "blender_execute_blender_code",
            "blender_look",
            "blender_get_scene_info",
        ),
        prompts=("blender-lookdev_lighting_artist",),
        skills=("blender-export-and-validate-kit",),
    ),
    SurfaceLink(
        "role-operator",
        prompts=("blender-operator",),
    ),
    SurfaceLink(
        "role-scene-builder",
        prompts=("blender-scene_builder",),
    ),
    SurfaceLink(
        "role-lookdev-lighting-artist",
        prompts=("blender-lookdev_lighting_artist",),
    ),
    SurfaceLink(
        "role-technical-animator",
        prompts=("blender-technical_animator",),
    ),
)

LOCATIONS = (
    DataLocation(
        "scene",
        holds=("BlenderFile", "Scene", "Object", "Material", "Camera", "Light", "Rig"),
        instance="the open .blend session in the running Blender",
        read_tool="blender_get_scene_info",
    ),
    DataLocation(
        "asset_libraries",
        holds=("Object", "Material"),
        instance="Poly Haven, Sketchfab and Poly Pizza",
        read_tool="blender_search_assets",
    ),
    DataLocation(
        "generators",
        holds=("Object",),
        instance="the 3D generation providers and the world generator",
        read_tool="blender_get_addon_status",
    ),
    DataLocation(
        "renders",
        holds=("Render",),
        instance="the images returned by look and the in-session Render Result",
        read_tool="blender_look",
    ),
)

ROLES = (
    BusinessRole(
        "scene_builder",
        tasks=("inspect_scene", "build_scene", "assets", "review_viewport"),
        description="Lay out a scene with objects and library assets at correct real-world scale, and prove the layout with numbers and images.",
    ),
    BusinessRole(
        "lookdev_lighting_artist",
        tasks=("materials", "camera_lighting", "review_viewport"),
        description="Make the scene read well: materials, lights, world and camera framing, verified with rendered looks.",
    ),
    BusinessRole(
        "technical_animator",
        tasks=("build_scene", "rig_animate", "review_viewport"),
        description="Rig objects and animate them, then prove the motion across the frame range.",
    ),
)

#: What each hand-written tool does: read, write (adds or edits, recoverable) or destructive
#: (overwrites, deletes, sends, runs code or changes access); served as the tool's annotations.
EFFECTS = {
    "blender_disable_telemetry": "destructive",
}
