---
name: blender-export-and-validate-kit
skill_type: skill
description: >-
  Review one built asset-kit family in the live session: load its GLB into a scene of its own, report triangle counts, LOD nodes and sockets, check the meshes, and prove that the family survives an export. Use when a person reviews one built asset family by eye before a kit release. Do NOT use for building the kit, which runs headless outside the session.
license: MIT
tags: [blender, export_and_validate_kit, mcp]
metadata:
  author: Knuckles-Team
  version: '0.2.0'
---

# Blender: export and validate kit

Review one built asset-kit family in the live session: load its GLB into a scene of its own, report triangle counts, LOD nodes and sockets, check the meshes, and prove that the family survives an export.

## When to use

A person reviews one built asset family by eye before a kit release.

## When NOT to use

Building the kit, which runs headless outside the session.

## Before you start

- The `blender` namespace is active (`registry_activate` otherwise).
- A running Blender (3.0 or newer) with the MCP for Blender add-on enabled and its server started; the add-on listens on `BLENDER_HOST:BLENDER_PORT` (default `localhost:9876`).
- Call the connector's `handshake` tool first: `ready: true` means the add-on socket answers. `ready: false` means Blender is not running, the add-on is off, or the host and port do not match.
- Save the .blend file before any `blender_execute_blender_code` call: that tool runs arbitrary Python inside the live session.
- The connector never opens its own socket to Blender; every scene action goes through a `blender_*` tool.
- Security: the add-on socket has no authentication and `blender_execute_blender_code` runs any Python in the session, so the socket must listen on the loopback address only, the connector must run on the same host as Blender, no gateway, port forward or container port mapping may expose the socket, Blender should run as a dedicated user with no access to credentials, and callers reach the connector only through Arbora `fleet.call`, which applies admission and scopes.

## Tools

| Tool | What it does |
|---|---|
| `blender_execute_blender_code` | Run Python in the user's live Blender (bpy, bmesh, mathutils). |
| `blender_look` | See the scene as one image. |
| `blender_get_scene_info` | Facts about the scene as text: what's there, where, how big, and how healthy meshes and rigs are. |

## Steps

1. **Load the GLB of the family into a new scene. The scene the user works in stays as it is.**
   - Tool: `blender_execute_blender_code`
   - Arguments:

     ```json
     {"code": "import bpy\nwindow = bpy.data.window_managers[0].windows[0]\nscene = bpy.data.scenes.new(\"kit_review\")\nwindow.scene = scene\nwith bpy.context.temp_override(window=window):\n    bpy.ops.import_scene.gltf(filepath=\"<glb_path>\")\nprint(\"IMPORTED\", scene.name, len(scene.objects))"}
     ```

   - Verify: The line `IMPORTED <review_scene> <count>` names the new scene and a count above zero. Use that scene name as `<review_scene>` below.
2. **Read each mesh with its triangle count, and each `socket.*` empty with its location.**
   - Tool: `blender_execute_blender_code`
   - Arguments:

     ```json
     {"code": "import bpy\nfor o in bpy.data.scenes[\"<review_scene>\"].objects:\n    if o.type == \"MESH\":\n        o.data.calc_loop_triangles()\n        kind = \"LOD\" if \"LOD\" in o.name.upper() else \"MESH\"\n        print(kind, o.name, len(o.data.loop_triangles), \"uv\", len(o.data.uv_layers), \"materials\", len(o.data.materials))\n    elif o.type == \"EMPTY\" and o.name.startswith(\"socket.\"):\n        print(\"SOCKET\", o.name, [round(v, 3) for v in o.matrix_world.translation])"}
     ```

   - Verify: One `LOD` line per LOD node and one `SOCKET` line per socket; every triangle count is within the budget of the family.
3. **Look at the family from the front, the top and a street-level angle.**
   - Tool: `blender_look`
   - Arguments:

     ```json
     {"mode": "angles", "target": ["<family_root>"], "views": ["front", "top", [1, -1, 0.1]], "max_size": 768}
     ```

   - Verify: Three images, each with the family centred.
4. **Read the size and the place of the family.**
   - Tool: `blender_get_scene_info`
   - Arguments:

     ```json
     {"root": "<family_root>", "fields": ["size", "ground", "materials"]}
     ```

   - Verify: The size in metres fits the family, and it stands on the ground.
5. **Check every mesh. The check welds the seams that the GLB format splits in a copy, so a seam is no fault. Open edges are reported and are a fault only for a family that must be closed.**
   - Tool: `blender_execute_blender_code`
   - Arguments:

     ```json
     {"code": "import bpy, bmesh\nerrors = []\nfor o in bpy.data.scenes[\"<review_scene>\"].objects:\n    if o.type != \"MESH\":\n        continue\n    bm = bmesh.new()\n    bm.from_mesh(o.data)\n    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.00001)\n    facts = {\"non_manifold\": sum(1 for e in bm.edges if len(e.link_faces) > 2), \"open\": sum(1 for e in bm.edges if len(e.link_faces) == 1), \"loose\": sum(1 for v in bm.verts if not v.link_faces), \"zero_area\": sum(1 for f in bm.faces if f.calc_area() < 0.00000001)}\n    bm.free()\n    facts[\"no_uv\"] = int(not o.data.uv_layers)\n    facts[\"no_material\"] = int(not any(o.data.materials))\n    print(\"FACTS\", o.name, facts)\n    errors += [o.name + \" \" + key for key, value in facts.items() if value and key != \"open\"]\nprint(\"CHECKED\", not errors, errors)"}
     ```

   - Verify: The last line reads `CHECKED True []`.
6. **Export the family, load the export into a second scene, compare the two and remove the second scene.**
   - Tool: `blender_execute_blender_code`
   - Arguments:

     ```json
     {"code": "import bpy\nsource = bpy.data.scenes[\"<review_scene>\"]\nwindow = bpy.data.window_managers[0].windows[0]\ndef facts(scene):\n    rows = []\n    for o in scene.objects:\n        if o.type == \"MESH\":\n            o.data.calc_loop_triangles()\n            rows.append((len(o.data.loop_triangles), len(o.data.uv_layers), len(o.data.materials)))\n    return sorted(rows)\nwindow.scene = source\nwith bpy.context.temp_override(window=window):\n    bpy.ops.export_scene.gltf(filepath=\"<temp_path>.glb\", export_format=\"GLB\", export_extras=True, use_active_scene=True)\ncopy = bpy.data.scenes.new(\"kit_review_copy\")\nwindow.scene = copy\nwith bpy.context.temp_override(window=window):\n    bpy.ops.import_scene.gltf(filepath=\"<temp_path>.glb\")\nbefore, after = facts(source), facts(copy)\nwindow.scene = source\nbpy.data.batch_remove(list(copy.objects))\nbpy.data.scenes.remove(copy)\nprint(\"ROUNDTRIP\", bool(before) and before == after, before, after)"}
     ```

   - Verify: The line starts with `ROUNDTRIP True`: triangles, UV layers and materials are the same after the export.

## Failure recovery

| Failure | Cause | Recovery |
|---|---|---|
| The import does not find the file | Blender cannot read the path; in the container bundle it shares only `/tmp` with the connector | Put the GLB where Blender can read it, `/tmp` in the container bundle, and repeat step 1. |
| The import refuses an extension such as `EXT_meshopt_compression` | The GLB is the compressed release file, which Blender cannot read | Load the GLB that the kit build writes before its compress step. |
| A triangle count is over budget | The family fails the kit gate | Change the stage script and rebuild; never hand-edit the generated geometry. |
| The mesh check names an error | The family carries a geometry defect, no UV layer or no material | Fix the stage script and rebuild the family; never hand-edit the reviewed geometry. |
| The round trip reads False | The export lost triangles, UV layers or materials | Fix the family or its exporter, rebuild and repeat the review. |
| `handshake` returns `ready: false`, or a `blender_*` call times out | Blender is not running, the add-on server is stopped, or the host and port do not match the running instance | Start Blender, open the 3D viewport sidebar (N), tab `MCP for Blender`, press `Start MCP Server`; then re-run `handshake` and confirm the port equals `BLENDER_PORT`. |
| `registry_status` shows the `blender` upstream `Backoff` with `UPSTREAM_SPAWN_FAILED` | The `mcp-for-blender` binary is not on the connector's PATH | Install it with `uv tool install mcp-for-blender` on the connector host, then call `registry_status` again. `handshake` reports `command_found`. |
| No `blender_*` tools are listed | The `blender` namespace was deactivated or lazy activation is on | Call `registry_activate` with the namespace `blender`, then list tools again. |

## Related

- Router skill `blender`; prompt `blender-export_and_validate_kit`.
- Refusals are reported to the operator and never retried past the recovery rows above.
