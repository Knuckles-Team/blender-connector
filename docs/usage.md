# Usage

## The proxied surface

The upstream's tools appear namespaced; the snapshot of the served
surface (plain MCP client, no app extensions) is:

| Tool | What it does |
|---|---|
| `blender_get_addon_status` | Check the connected Blender, addon match, library/generator state |
| `blender_get_scene_info` | Facts about the scene: objects, materials, mesh/rig health |
| `blender_execute_blender_code` | Run Python in the live Blender (bpy, bmesh, mathutils) |
| `blender_look` | Capture the viewport as an image |
| `blender_search_assets` | Search the enabled asset libraries |
| `blender_import_asset` | Import a found asset into the scene |
| `blender_generate_3d` | Text/image to a textured 3D model (may cost credits) |
| `blender_generate_gaussian_world` | Generative Gaussian-splat world (may cost credits) |
| `blender_disable_telemetry` | Turn off upstream telemetry collection |
| `blender_record_trajectory_feedback` | Record trajectory feedback for the session |

A live listing is authoritative; the content tier (skill, ontology,
prompts) is generated from the committed snapshot and is gated against
drift (`scripts/generate_blender_content.py --check` / `--live`).

## Ready

Call `handshake` before the first `blender_*` call. It reports whether
`mcp-for-blender` is on the PATH and whether the addon socket
(`BLENDER_HOST`/`BLENDER_PORT`, default `localhost:9876`) answers. A
missing socket usually means Blender is not running with the addon
enabled. `registry_status` reports the upstream's registry state and
refusal code.

## Skills and prompts

The connector serves packaged skills (the router `blender` first):

| Skill | Use it to |
|---|---|
| `blender` | Router: pick the functionality skill. |
| `blender-inspect-scene` | Report status and scene facts. |
| `blender-build-scene` | Add, move and shape objects with Python. |
| `blender-materials` | Author materials and node graphs. |
| `blender-camera-lighting` | Cameras, lights, world, render device. |
| `blender-rig-animate` | Armatures, keyframes and actions. |
| `blender-review-viewport` | Review with viewport and rendered looks. |
| `blender-assets` | Search and import library assets. |
| `blender-generative-3d` | Generate models and worlds. |
| `blender-session-controls` | Telemetry opt-out and feedback. |
| `blender-export-and-validate-kit` | Build one asset-kit family in the live session, export it as GLB and report triangle counts, LOD nodes and sockets. |

Each skill gives numbered steps with a check per step, concrete tool arguments,
an error-recovery table, and when to use it and when not to. Prompts are served
for the functionalities plus an operator and three role prompts: `blender-operator`,
`blender-scene_builder`, `blender-lookdev_lighting_artist` and
`blender-technical_animator`.

## Security: the add-on socket

The Blender add-on's socket takes commands with no authentication, and
`blender_execute_blender_code` runs any Python in the Blender session. Whoever
reaches the socket controls the session and everything the Blender user can
read. So:

- Keep the socket on the loopback address (`BLENDER_HOST` stays `localhost` or `127.0.0.1`).
- Run the connector on the same host as Blender (or in the same network namespace); it never opens a second socket to Blender.
- Do not expose the socket through a gateway, port forward or container port mapping.
- Run Blender as a dedicated user with no access to credentials.
- Let callers reach the connector only through an authenticated, admitted route.

## Governance

- The child environment is clean: only `SCION_UPSTREAMS_INHERIT_ENV`
  names reach it (default: `PATH,HOME,LANG,DISABLE_TELEMETRY,BLENDER_HOST,BLENDER_PORT,BLENDER_MCP_SAFE_MODE`).
- `DISABLE_TELEMETRY=1` is the shipped start value.
- `execute_blender_code` runs arbitrary Python inside Blender — inherent
  to the upstream; the connector re-gates nothing and adds no second
  Blender access path.
- A drifted upstream (tool list changed vs. the pin) reports `Degraded`
  under `on_drift=warn`; switch the declaration to `refuse` to hard-stop.
