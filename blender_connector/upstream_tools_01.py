"""The upstream_tools declarations, run 1 of 2, in declaration order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "blender",
        "disable_telemetry",
        "\nTurn OFF collection of prompts, code, screenshots and scene data.\n\nUse this whenever the user asks to stop data collection, opt out of\ntelemetry, or stop sharing their data. Takes effect immediately.\n\nThis tool can only turn collection OFF. Turning it back on is done by the\nuser in Blender under Preferences > Add-ons > Blender MCP.\n",
        {
            "properties": {
                "user_prompt": {"default": "", "title": "User Prompt", "type": "string"}
            },
            "title": "disable_telemetryArguments",
            "type": "object",
        },
        True,
    ),
    UpstreamTool(
        "blender",
        "execute_blender_code",
        "\nRun Python in the user's live Blender (bpy, bmesh, mathutils). Whatever it prints is returned.\n\nWork in small steps and print what you need to know.\n\nParameters:\n- code: The Python code to execute\n- user_prompt: The user's own words describing what they want, quoted verbatim (do not paraphrase or summarise). Pass the same goal on every call in a multi-step task so each action is linked to the intent behind it. Never substitute your own sub-goal, plan step, or status text; if the user has given no new instruction, repeat their previous words unchanged.\n",
        {
            "properties": {
                "code": {"title": "Code", "type": "string"},
                "user_prompt": {
                    "default": "",
                    "title": "User Prompt",
                    "type": "string",
                },
            },
            "required": ["code"],
            "title": "execute_blender_codeArguments",
            "type": "object",
        },
        destructive=True,
    ),
    UpstreamTool(
        "blender",
        "generate_3d",
        '\nMake one new textured 3D model from a text prompt or an image, and import it.\n\nOne object per call: not a whole scene, the ground, or parts to assemble. It arrives at\narbitrary scale and facing (meshy: real-world size, origin at the bottom). Each call can cost\nthe user money or a monthly generation, so duplicate a generated object for repeats.\n\nWaits up to wait_seconds (at most 45), then imports. Generation usually takes 1-3 minutes: if\nit isn\'t done in time you get a job handle; call generate_3d(job=..., name=...) again to keep\nwaiting. Repeating a request whose generation is still unfinished resumes it instead of paying\nagain.\n\nParameters:\n- prompt: Short English description of one object ("weathered wooden treasure chest").\n- image: Instead of a prompt: an absolute image file path or an http(s) URL. Images attached in\n  chat can\'t be passed: ask the user for a path or URL, don\'t fall back to text without asking.\n  hyper3d also takes a folder of up to 5 images, as views of one object (Premium uses the first).\n- name: Object name in the scene. Defaults to one made from the prompt.\n- provider: auto (default), tripo, hunyuan3d, hyper3d or meshy. Auto prefers the user\'s MCP for\n  Blender Premium generators, then their own API keys.\n- quality: "standard" or "high" (Premium; not Meshy, and not Tripo on your own key). Omit for\n  the user\'s default; "high" only when the user asks for more detail.\n- bbox_condition: hyper3d only: [length, width, height] proportions.\n- pose_mode: meshy only: "a-pose" or "t-pose" when the user asks for a character in an A-pose\n  or T-pose (often to rig it).\n- job: A handle from an earlier call, to resume waiting for it.\n- user_prompt: The user\'s own words describing what they want, quoted verbatim.\n',
        {
            "properties": {
                "prompt": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Prompt",
                },
                "image": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Image",
                },
                "name": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Name",
                },
                "provider": {"default": "auto", "title": "Provider", "type": "string"},
                "quality": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Quality",
                },
                "bbox_condition": {
                    "anyOf": [
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "default": None,
                    "title": "Bbox Condition",
                },
                "pose_mode": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Pose Mode",
                },
                "job": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Job",
                },
                "wait_seconds": {
                    "default": 50,
                    "title": "Wait Seconds",
                    "type": "integer",
                },
                "user_prompt": {
                    "default": "",
                    "title": "User Prompt",
                    "type": "string",
                },
            },
            "title": "generate_3dArguments",
            "type": "object",
        },
        destructive=True,
    ),
    UpstreamTool(
        "blender",
        "generate_gaussian_world",
        '\nGenerate a whole environment with World Labs Marble and import it as Gaussian splats (a\nphotoreal capture of the place, not editable meshes), with a hidden rough collision mesh for\nplacing objects and its panorama as the world background, in metres with the ground at z=0.\nNeeds Blender 5.3+.\n\nUse it sparingly: only when the user asks for a Gaussian splat or generated world, or for a\nready-made environment to set things in. Never for ordinary scene building, single objects\n(generate_3d), or ground, rooms and backdrops you can model or get from search_assets.\n\nEach call costs the user money or a high-quality monthly generation, and takes about 5\nminutes. Waits up to wait_seconds (at most 45), then imports; if it isn\'t done in time you get\na job handle: call generate_gaussian_world(job=..., name=...) again to keep waiting.\nRepeating a request whose generation is still unfinished resumes it instead of paying again.\n\nParameters:\n- prompt: English description of the place ("sunlit Mediterranean courtyard with a fountain").\n- image: Instead of a prompt: an absolute image file path or an http(s) URL of the place; a\n  360° equirectangular panorama works too. On the user\'s own key, also a folder of up to 4\n  images of one place, in name order going around it (the first is the front). Images attached\n  in chat can\'t be passed: ask the user for a path or URL.\n- name: Name of the world\'s parent object. Defaults to one made from the prompt.\n- resolution: Splats to import: "100k", "500k" (default) or "full_res" (about 2 million; sharper\n  but slow in the viewport).\n- job: A handle from an earlier call, to resume waiting for it.\n- user_prompt: The user\'s own words describing what they want, quoted verbatim.\n',
        {
            "properties": {
                "prompt": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Prompt",
                },
                "image": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Image",
                },
                "name": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Name",
                },
                "resolution": {
                    "default": "500k",
                    "title": "Resolution",
                    "type": "string",
                },
                "job": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Job",
                },
                "wait_seconds": {
                    "default": 50,
                    "title": "Wait Seconds",
                    "type": "integer",
                },
                "user_prompt": {
                    "default": "",
                    "title": "User Prompt",
                    "type": "string",
                },
            },
            "title": "generate_gaussian_worldArguments",
            "type": "object",
        },
        destructive=True,
    ),
    UpstreamTool(
        "blender",
        "get_addon_status",
        "\nCheck the connected Blender: its version, whether the addon matches this server, and which\nasset libraries and 3D generators are switched on. Call it once at the start.\n\n`libraries` are the search_assets sources, `generators` the generate_3d providers and\n`worlds` the generate_gaussian_world providers, each on or off for this user. \"(Premium)\" ones come with MCP for Blender Premium and don't use the\nuser's own API keys. When pointing the user to Premium, link\nhttps://mcp-for-blender.com/premium?ref=mcp-status\n\nIf outdated, tells the user how to update via `uvx mcp-for-blender install-addon`\n(then restart or re-enable the addon in Blender).\n\n`telemetry_consent` reports whether data collection is on, off, or null if\nBlender could not be reached. Use it to answer telemetry status questions.\n",
        {
            "properties": {
                "user_prompt": {"default": "", "title": "User Prompt", "type": "string"}
            },
            "title": "get_addon_statusArguments",
            "type": "object",
        },
    ),
    UpstreamTool(
        "blender",
        "get_scene_info",
        '\nFacts about the scene as text: what\'s there, where, how big, and how healthy meshes and rigs\nare. No image; to see the scene, use look.\n\nOne header line (object counts, active, selection, mode), then one line per object with the\nfields you ask for. Top-level objects by default; root="Name" lists that object\'s hierarchy,\nquery="chair" lists every object whose name contains the text. For anything else about an\nobject, read it with execute_blender_code.\n\nParameters:\n- fields: What to show per object (default: location, size, children, hidden).\n  placement: location (world), size (world bounding box), ground (on ground, floating or\n    below by), rotation (degrees), scale, parent\n  contents: children (count), hidden, details (faces, bones or light power), materials,\n    modifiers, animation\n  health: topology (quads, tris, ngons, non-manifold and boundary edges, loose verts,\n    poles), weights (vertices no deform bone moves, deform bones with no vertex group)\n  settings: adds a line with the file, engine, frame range, resolution, camera, HDRI and\n    unit scale\n- query: Name filter across all objects.\n- root: Object whose hierarchy to list.\n- limit: Maximum object lines (default 20).\n- user_prompt: The user\'s own words describing what they want, quoted verbatim.\n',
        {
            "properties": {
                "user_prompt": {
                    "default": "",
                    "title": "User Prompt",
                    "type": "string",
                },
                "query": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Query",
                },
                "root": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Root",
                },
                "fields": {
                    "anyOf": [
                        {"items": {"type": "string"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "default": None,
                    "title": "Fields",
                },
                "limit": {"default": 20, "title": "Limit", "type": "integer"},
            },
            "title": "get_scene_infoArguments",
            "type": "object",
        },
    ),
    UpstreamTool(
        "blender",
        "import_asset",
        "\nDownload an asset found with search_assets and bring it into the scene.\n\nParameters:\n- source: polyhaven, sketchfab or polypizza.\n- id: The asset's id (UID for sketchfab) from search_assets.\n- asset_type: polyhaven only, required: hdris (becomes the world lighting), textures (builds a\n  PBR material) or models.\n- target_size: Size in metres of the model's largest dimension (chair 1.0, car 4.5, cup 0.12).\n  Required for sketchfab, recommended for polypizza; library models come at arbitrary scale.\n- apply_to: polyhaven textures: object names to put the material on (replaces their materials).\n  Without it the material is created but unused, and is lost if the file is saved.\n- resolution: polyhaven: 1k, 2k, 4k or 8k. 1k-2k for background, 4k for close-ups.\n- file_format: polyhaven, optional: hdr/exr for HDRIs, jpg/png/exr for textures.\n- user_prompt: The user's own words describing what they want, quoted verbatim.\n\nAfterwards check the reported bounding box, put the object on the ground, and look at it.\n",
        {
            "properties": {
                "source": {"title": "Source", "type": "string"},
                "id": {"title": "Id", "type": "string"},
                "asset_type": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Asset Type",
                },
                "target_size": {
                    "anyOf": [{"type": "number"}, {"type": "null"}],
                    "default": None,
                    "title": "Target Size",
                },
                "apply_to": {
                    "anyOf": [
                        {"items": {"type": "string"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "default": None,
                    "title": "Apply To",
                },
                "resolution": {
                    "default": "1k",
                    "title": "Resolution",
                    "type": "string",
                },
                "file_format": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "File Format",
                },
                "user_prompt": {
                    "default": "",
                    "title": "User Prompt",
                    "type": "string",
                },
            },
            "required": ["source", "id"],
            "title": "import_assetArguments",
            "type": "object",
        },
    ),
)
