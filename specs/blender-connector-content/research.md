# Research

Unknowns settled while building this spec.

- Skills must be valid Agent Skills: lowercase names with hyphens that match their folder, so the functionality `build_scene` renders the skill `blender-build-scene` while its prompt keeps the task name `blender-build_scene`.
- The tool-use contract (ordered tools with arguments) is authored once per functionality as numbered steps, each with one objective and a check, and rendered into the skill, the prompt and the ontology.
- Role prompts follow the agent-definition shape (kind, tools, skills, data, guardrails, outputs) so the gateway can build agents from them.
- blender-skills (https://github.com/EL4CTEO/blender-skills) is MIT (© 2026 EL4CTEO) and ships 28 skills and 45 headless tools for Blender 5.2 LTS and 5.3; the absorbed set is `blender-core` (with its `run_in_blender.py` runner), `blender-export-pipelines`, `blender-asset-qa`, `blender-game-optimization` (with its `mesh_stats.py` budget report) and the shared `_bpyx.py` helper, vendored at revision d26a1324ab74b5e1b952b1f7d5e776231d3aae8e with the attribution the vendor lock records.
