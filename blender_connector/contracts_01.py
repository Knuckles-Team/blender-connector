"""The contracts declarations, run 1 of 2, in declaration order."""

from scion_sdk.surface_contracts import (
    Refusal,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        "check-readiness",
        (
            ToolStep(
                "handshake",
                result=("command_found", "addon_socket", "ready", "hint"),
            ),
            ToolStep(
                "registry_status", result=("namespace", "state", "last_error_code")
            ),
            ToolStep("registry_list_namespaces", result=("namespace", "active")),
            ToolStep(
                "registry_activate",
                params=("namespace",),
                result=("namespace", "active"),
                refusals=(
                    Refusal(
                        "UPSTREAM_NAMESPACE_UNKNOWN", "the namespace is not declared"
                    ),
                ),
            ),
            ToolStep(
                "registry_deactivate",
                params=("namespace",),
                result=("namespace", "active"),
                refusals=(
                    Refusal(
                        "UPSTREAM_NAMESPACE_UNKNOWN", "the namespace is not declared"
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        "inspect_scene",
        (
            ToolStep(
                "blender_get_addon_status",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("ADDON_UNREACHABLE", "the add-on socket does not answer"),
                ),
            ),
            ToolStep(
                "blender_get_scene_info",
                params=("fields", "limit"),
                result=("result",),
                refusals=(),
            ),
        ),
        "Report the addon status, the connection state and the scene's objects and materials.",
    ),
    ToolUseContract(
        "build_scene",
        (
            ToolStep(
                "blender_get_scene_info",
                params=("fields", "limit"),
                result=("result",),
                refusals=(),
            ),
            ToolStep(
                "blender_execute_blender_code",
                params=("code",),
                result=("result",),
                refusals=(
                    Refusal(
                        "SCRIPT_BLOCKED",
                        "safe mode refused file, process, network or persistence access in the script",
                    ),
                ),
            ),
        ),
        "Add, move and shape objects with Python executed inside Blender.",
    ),
    ToolUseContract(
        "materials",
        (
            ToolStep(
                "blender_execute_blender_code",
                params=("code",),
                result=("result",),
                refusals=(
                    Refusal(
                        "SCRIPT_BLOCKED",
                        "safe mode refused file, process, network or persistence access in the script",
                    ),
                ),
            ),
            ToolStep(
                "blender_look",
                params=("mode", "target", "shading", "max_size"),
                result=("result",),
                refusals=(),
            ),
        ),
        "Author materials, textures and node graphs for objects.",
    ),
    ToolUseContract(
        "camera_lighting",
        (
            ToolStep(
                "blender_execute_blender_code",
                params=("code",),
                result=("result",),
                refusals=(
                    Refusal(
                        "SCRIPT_BLOCKED",
                        "safe mode refused file, process, network or persistence access in the script",
                    ),
                ),
            ),
            ToolStep(
                "blender_look",
                params=("mode", "shading", "max_size"),
                result=("result",),
                refusals=(),
            ),
        ),
        "Place cameras and lights and set the world environment.",
    ),
    ToolUseContract(
        "rig_animate",
        (
            ToolStep(
                "blender_execute_blender_code",
                params=("code",),
                result=("result",),
                refusals=(
                    Refusal(
                        "SCRIPT_BLOCKED",
                        "safe mode refused file, process, network or persistence access in the script",
                    ),
                ),
            ),
            ToolStep(
                "blender_get_scene_info",
                params=("root", "fields"),
                result=("result",),
                refusals=(),
            ),
            ToolStep(
                "blender_look",
                params=("mode", "frame_count", "shading", "max_size"),
                result=("result",),
                refusals=(),
            ),
        ),
        "Rig objects with armatures and animate actions and keyframes.",
    ),
    ToolUseContract(
        "review_viewport",
        (
            ToolStep(
                "blender_look",
                params=("mode", "shading", "max_size"),
                result=("result",),
                refusals=(),
            ),
            ToolStep(
                "blender_get_scene_info",
                params=("query", "fields"),
                result=("result",),
                refusals=(),
            ),
        ),
        "Review the scene with viewport screenshots.",
    ),
    ToolUseContract(
        "assets",
        (
            ToolStep(
                "blender_get_addon_status",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("ADDON_UNREACHABLE", "the add-on socket does not answer"),
                ),
            ),
            ToolStep(
                "blender_search_assets",
                params=("source", "query", "asset_type", "limit"),
                result=("result",),
                refusals=(),
            ),
            ToolStep(
                "blender_import_asset",
                params=("source", "id", "asset_type", "target_size", "resolution"),
                result=("result",),
                refusals=(
                    Refusal(
                        "ASSET_NOT_FOUND", "the library holds no asset with that id"
                    ),
                ),
            ),
        ),
        "Search and import library assets into the scene.",
    ),
    ToolUseContract(
        "generative_3d",
        (
            ToolStep(
                "blender_get_addon_status",
                params=(),
                result=("result",),
                refusals=(
                    Refusal("ADDON_UNREACHABLE", "the add-on socket does not answer"),
                ),
            ),
            ToolStep(
                "blender_generate_3d",
                params=("prompt", "name", "wait_seconds"),
                result=("result",),
                refusals=(
                    Refusal(
                        "PROVIDER_UNAVAILABLE",
                        "no generation provider is enabled for this user",
                    ),
                ),
            ),
            ToolStep(
                "blender_get_scene_info",
                params=("query", "fields"),
                result=("result",),
                refusals=(),
            ),
            ToolStep(
                "blender_generate_gaussian_world",
                params=(),
                result=("result",),
                refusals=(
                    Refusal(
                        "PROVIDER_UNAVAILABLE",
                        "no world generator is enabled for this user",
                    ),
                ),
            ),
        ),
        "Generate 3D content from text or images; these operations may cost credits.",
    ),
    ToolUseContract(
        "session_controls",
        (
            ToolStep(
                "blender_disable_telemetry",
                params=("user_prompt",),
                result=("result",),
                refusals=(),
            ),
            ToolStep(
                "blender_record_trajectory_feedback",
                params=("feedback", "correction_text"),
                result=("result",),
                refusals=(),
            ),
        ),
        "Session maintenance: telemetry opt-out and trajectory feedback.",
    ),
)
