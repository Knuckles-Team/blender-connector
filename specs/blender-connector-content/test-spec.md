# CONN-BLENDER-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-BLENDER-CONNECTOR-CONTENT-R001` | `tests/test_content_surfaces.py::test_default_content_surfaces` | The listings include `skill://blender/SKILL.md`, `ontology://blender-connector/blender.ttl` and each of the nine packaged prompts. |
| T-002 | `CONN-BLENDER-CONNECTOR-CONTENT-R002` | `tests/test_content_drift.py::test_functionality_partition_covers_the_snapshot` | The committed source's functionalities partition the committed snapshot: no tool is unassigned. |
| T-003 | `CONN-BLENDER-CONNECTOR-CONTENT-R003` | `tests/test_content_drift.py::test_committed_content_matches_snapshot` | The committed `blender.ttl` matches the render of its sources byte for byte, pinning the pack classes, the dual parent edges and the individuals. |
| T-004 | `CONN-BLENDER-CONNECTOR-CONTENT-R004` | `tests/test_content_drift.py::test_committed_content_matches_snapshot` | The committed `SKILL.md` matches the render, pinning the full tool table against the snapshot. |
| T-005 | `CONN-BLENDER-CONNECTOR-CONTENT-R005` | `tests/test_content_drift.py::test_render_refuses_an_unknown_tool` | A functionality that names a tool the snapshot lacks fails with `CONTENT_PROMPT_TOOL_UNKNOWN`. The nine committed prompt files match the render through the drift gate. |
| T-006 | `CONN-BLENDER-CONNECTOR-CONTENT-R006` | `tests/test_content_drift.py::test_committed_content_matches_snapshot` | The committed content equals the render of its sources, so two runs give identical bytes. A run without the snapshot fails with `CONTENT_SNAPSHOT_MISSING`. |
| T-007 | `CONN-BLENDER-CONNECTOR-CONTENT-R007` | `tests/test_content_drift.py::test_committed_content_matches_snapshot` | The offline gate passes as a subprocess against the committed content and fails on a drift. The live gate is an operator step on a host with the binary; a host without it records the gap. |
| T-008 | `CONN-BLENDER-CONNECTOR-CONTENT-R008` | `tests/test_content_surfaces.py::test_the_kit_review_prompt_is_listed` | The server lists the prompt `blender-export_and_validate_kit`; the committed skill holds its four steps; the drift gate passes. |
| T-009 | `CONN-BLENDER-CONNECTOR-CONTENT-R009` | `tests/test_ontology.py::test_scene_and_file_are_creative_works` | `blender.ttl` states `BlenderFile` and `Scene` as subclasses of the core `CreativeWork`. |
| T-010 | `CONN-BLENDER-CONNECTOR-CONTENT-R011` | `tests/test_agent_rows.py` | The prompt `blender-assets` has exactly one row and the row names only tools the prompt holds. |
| T-011 | `CONN-BLENDER-CONNECTOR-CONTENT-R012` | `tests/test_agent_rows.py` | The prompt `blender-build_scene` has exactly one row and the row names only tools the prompt holds. |
| T-014 | `CONN-BLENDER-CONNECTOR-CONTENT-R015` | `tests/test_agent_rows.py` | The prompt `blender-generative_3d` has exactly one row and the row names only tools the prompt holds. |
| T-015 | `CONN-BLENDER-CONNECTOR-CONTENT-R016` | `tests/test_agent_rows.py` | The prompt `blender-inspect_scene` has exactly one row and the row names only tools the prompt holds. |
| T-016 | `CONN-BLENDER-CONNECTOR-CONTENT-R017` | `tests/test_agent_rows.py` | The prompt `blender-lookdev_lighting_artist` has exactly one row and the row names only tools the prompt holds. |
| T-018 | `CONN-BLENDER-CONNECTOR-CONTENT-R019` | `tests/test_agent_rows.py` | The prompt `blender-operator` has exactly one row and the row names only tools the prompt holds. |
| T-019 | `CONN-BLENDER-CONNECTOR-CONTENT-R020` | `tests/test_agent_rows.py` | The prompt `blender-review_viewport` has exactly one row and the row names only tools the prompt holds. |
| T-021 | `CONN-BLENDER-CONNECTOR-CONTENT-R022` | `tests/test_agent_rows.py` | The prompt `blender-scene_builder` has exactly one row and the row names only tools the prompt holds. |
| T-022 | `CONN-BLENDER-CONNECTOR-CONTENT-R023` | `tests/test_agent_rows.py` | The prompt `blender-session_controls` has exactly one row and the row names only tools the prompt holds. |
| T-023 | `CONN-BLENDER-CONNECTOR-CONTENT-R024` | `tests/test_agent_rows.py` | The prompt `blender-technical_animator` has exactly one row and the row names only tools the prompt holds. |
| T-024 | `CONN-BLENDER-CONNECTOR-CONTENT-R025` | `tests/test_prompt_approval.py::test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names` | — reads the declared upstream tools, asserts  every audited tool carries the destructive declaration, every prompt lists the destructive tools it names for approval and states what it changes, and a prompt that drops the approval is refused. |

## Row test entries

- `CONN-BLENDER-CONNECTOR-CONTENT-R001.1`: `tests/test_content_surfaces.py::test_default_content_surfaces` must observe the production server still listing the packaged prompts and rendering `contracts.ttl` from the split declaration modules, with the declaration surface unchanged; `tests/test_surface_contracts.py::test_declared_upstream_tools_match_the_snapshot` must observe the re-exported upstream tools still matching the committed snapshot.
- `CONN-BLENDER-CONNECTOR-CONTENT-R010`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-BLENDER-CONNECTOR-CONTENT-R001.1` | n/a: the split changes no input handling | n/a: the declaration modules import only the SDK contract vocabulary | n/a: the declarations are literal tuples read at load time; no shared mutable state | n/a: a module that cannot be imported fails the server start, never a partial surface | n/a: the declarations are static literal data | n/a: the declaration modules add no request path | n/a: the split adds no authorization boundary | `CONN-BLENDER-CONNECTOR-CONTENT-R001` |
| `CONN-BLENDER-CONNECTOR-CONTENT-R010` | `CONN-BLENDER-CONNECTOR-CONTENT-R010` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-BLENDER-CONNECTOR-CONTENT-R010` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-BLENDER-CONNECTOR-CONTENT-R025` | `CONN-BLENDER-CONNECTOR-CONTENT-R025` (a prompt that drops the approval fails the proving test) | n/a: the row changes static prompt text and one declaration; it holds no runtime state | n/a: the declaration and the prompts are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-BLENDER-CONNECTOR-CONTENT-R025` (the destructive declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration and prompt text |
