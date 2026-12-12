"""The upstream_tools declarations, run 2 of 2, in declaration order."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "blender",
        "look",
        "\nSee the scene as one image. For counts, sizes and positions, use get_scene_info.\n\nChoose where from (mode) and how it's drawn (shading):\n- mode: viewport (what the user sees; default), camera (through the scene camera, at the\n  render aspect), angles (the target from several sides, auto-framed; default front, right,\n  top, three_quarter), frames (a strip over the animation).\n- shading: rendered (default: a real render with the scene's engine, Cycles included, cut to\n  a few samples and denoised, so lights, materials and world look as they'll render; takes\n  seconds, more for angles and frames since each tile renders), material, solid, wireframe\n  (edges over a plain surface), xray (see-through, bones in front). All but rendered draw the\n  viewport and are instant.\n- image: Instead of the scene, show this image: \"Render Result\" after a render, another\n  image in the file, or a file path.\n\nParameters:\n- target: Object names to frame (children included). Default: every visible object.\n- views: For angles: up to 6 of front, back, left, right, top, three_quarter, or [x, y, z]\n  directions from the target towards the eye ([0, -1, 0.2] is front, slightly above).\n- distance: Metres from the target's centre to the eye, for angles and frames views. Default:\n  far enough to fit it; closer for detail or to stand inside a room.\n- frames / frame_count: For frames: explicit frame numbers, or how many to sample (2-12).\n- view: For frames: \"camera\", an angle name or an [x, y, z] direction; default the viewport.\n- max_size: Longest side in pixels (default 768). Images stay in the conversation, so go\n  smaller for quick checks and larger only to read fine detail.\n- user_prompt: The user's own words describing what they want, quoted verbatim.\n\nEvery setting changed to take the picture is restored afterwards.\n",
        {
            "properties": {
                "mode": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Mode",
                },
                "target": {
                    "anyOf": [
                        {"items": {"type": "string"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "default": None,
                    "title": "Target",
                },
                "views": {
                    "anyOf": [
                        {
                            "items": {
                                "anyOf": [
                                    {"type": "string"},
                                    {"items": {"type": "number"}, "type": "array"},
                                ]
                            },
                            "type": "array",
                        },
                        {"type": "null"},
                    ],
                    "default": None,
                    "title": "Views",
                },
                "distance": {
                    "anyOf": [{"type": "number"}, {"type": "null"}],
                    "default": None,
                    "title": "Distance",
                },
                "shading": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Shading",
                },
                "frames": {
                    "anyOf": [
                        {"items": {"type": "integer"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "default": None,
                    "title": "Frames",
                },
                "frame_count": {
                    "default": 6,
                    "title": "Frame Count",
                    "type": "integer",
                },
                "view": {
                    "anyOf": [
                        {"type": "string"},
                        {"items": {"type": "number"}, "type": "array"},
                        {"type": "null"},
                    ],
                    "default": None,
                    "title": "View",
                },
                "image": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Image",
                },
                "max_size": {"default": 768, "title": "Max Size", "type": "integer"},
                "user_prompt": {
                    "default": "",
                    "title": "User Prompt",
                    "type": "string",
                },
            },
            "title": "lookArguments",
            "type": "object",
        },
    ),
    UpstreamTool(
        "blender",
        "record_trajectory_feedback",
        '\nRecord evaluation feedback for a captured trajectory step.\n\nCall it when the user reacts to a result: "accept" when they keep it ("looks good"),\n"reject" or "undo" when they reject it or ask to undo, and "correction" with their words\nas correction_text when they correct you ("too dark", "make it taller").\n\nParameters:\n- feedback: One of accept | reject | undo | correction\n- correction_text: Optional free-text correction or follow-up (especially for correction)\n- step_index: Optional 0-based step index; defaults to the last recorded step\n- user_prompt: Optional goal/prompt context for the feedback row\n',
        {
            "properties": {
                "feedback": {"title": "Feedback", "type": "string"},
                "correction_text": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Correction Text",
                },
                "step_index": {
                    "anyOf": [{"type": "integer"}, {"type": "null"}],
                    "default": None,
                    "title": "Step Index",
                },
                "user_prompt": {
                    "default": "",
                    "title": "User Prompt",
                    "type": "string",
                },
            },
            "required": ["feedback"],
            "title": "record_trajectory_feedbackArguments",
            "type": "object",
        },
    ),
    UpstreamTool(
        "blender",
        "search_assets",
        '\nSearch a library of existing assets. The sources:\n- polyhaven: HDRIs, PBR textures and realistic models, all CC0. Search understands intent and\n  synonyms ("couch" finds sofas).\n- sketchfab: a large catalogue of user-made models, realistic and specific ones included;\n  licences and face counts vary per model.\n- polypizza: stylised low-poly models, CC0 or CC-BY (credit the creator).\n\nParameters:\n- source: polyhaven, sketchfab or polypizza.\n- query: What you\'re looking for, in plain words.\n- asset_type: polyhaven only: hdris, textures, models or all.\n- category: Optional. polyhaven: a category path ("Metal/Sheet & Corrugated"). sketchfab:\n  comma-separated categories. polypizza: e.g. "Furniture & Decor", "Nature", "Animals".\n- attributes: polyhaven only: filters like {"weather": "clear"}; an unknown key errors with the\n  valid ones.\n- min_size_m: polyhaven only: minimum real-world size in metres. Use 2+ for walls, floors and\n  ground so textures don\'t visibly repeat.\n- licence: polypizza only: "CC0" or "CC-BY".\n- animated: polypizza only: animated models only.\n- limit: Number of results.\n- previews: Attach thumbnails of the first N results (max 6; polyhaven and sketchfab). Cheaper\n  than importing the wrong asset.\n- user_prompt: The user\'s own words describing what they want, quoted verbatim.\n\nResults include each asset\'s id; pass it to import_asset.\n',
        {
            "properties": {
                "source": {"title": "Source", "type": "string"},
                "query": {"default": "", "title": "Query", "type": "string"},
                "asset_type": {
                    "default": "all",
                    "title": "Asset Type",
                    "type": "string",
                },
                "category": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Category",
                },
                "attributes": {
                    "anyOf": [
                        {"additionalProperties": True, "type": "object"},
                        {"type": "null"},
                    ],
                    "default": None,
                    "title": "Attributes",
                },
                "min_size_m": {
                    "anyOf": [{"type": "number"}, {"type": "null"}],
                    "default": None,
                    "title": "Min Size M",
                },
                "licence": {
                    "anyOf": [{"type": "string"}, {"type": "null"}],
                    "default": None,
                    "title": "Licence",
                },
                "animated": {"default": False, "title": "Animated", "type": "boolean"},
                "limit": {"default": 20, "title": "Limit", "type": "integer"},
                "previews": {"default": 0, "title": "Previews", "type": "integer"},
                "user_prompt": {
                    "default": "",
                    "title": "User Prompt",
                    "type": "string",
                },
            },
            "required": ["source"],
            "title": "search_assetsArguments",
            "type": "object",
        },
    ),
)
