"""The contracts declarations, run 2 of 2, in declaration order."""

from scion_sdk.surface_contracts import (
    Refusal,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        "export_and_validate_kit",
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
                params=("mode", "target", "views", "max_size"),
                result=("result",),
                refusals=(),
            ),
            ToolStep(
                "blender_get_scene_info",
                params=("root", "fields"),
                result=("result",),
                refusals=(),
            ),
        ),
        "Build one asset-kit family in the live session from its kit script, export it as GLB, and report its triangle counts, LOD nodes and sockets.",
    ),
)
