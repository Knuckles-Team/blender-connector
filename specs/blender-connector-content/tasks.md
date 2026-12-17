# CONN-BLENDER-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R001 description`. Order is producer first.

- [x] T001 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R002 Authored app source.
- [x] T003 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R003 Generate the ontology.
- [x] T004 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R004 Generate the skill.
- [x] T005 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R005 Generate a prompt per functionality.
- [x] T006 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R006 Content generator and tool snapshot.
- [x] T007 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R007 Drift gate for generated content.
- [x] T008 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R008 Functionality `export_and_validate_kit`.
- [x] T009 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R009 Scene classes are creative works.
- [ ] T010 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R001.1 Split the upstream tools and the tool-use contracts into contiguous-run modules under the 300-line cap; the surface links, data locations and business roles stay in the aggregator; the declarations keep their order and content and the rendered `contracts.ttl` stays unchanged.
- [ ] T011 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R010 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T012 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R011 Blender Assets Specialist agent: search and import library assets into the scene.
- [ ] T013 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R012 Blender Build Scene Specialist agent: add, move and shape objects with Python executed inside Blender.
- [ ] T014 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R013 Blender Camera Lighting Specialist agent: place cameras and lights and set the world environment.
- [ ] T015 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R014 Blender Export And Validate Kit Specialist agent.
- [ ] T016 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R015 Blender Generative 3D Specialist agent: generate 3D content from text or images; these operations may cost credits.
- [ ] T017 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R016 Blender Inspect Scene Specialist agent.
- [ ] T018 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R017 Blender look-dev and lighting artist agent.
- [ ] T019 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R018 Blender Materials Specialist agent: author materials, textures and node graphs for objects.
- [ ] T020 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R019 Blender operator agent.
- [ ] T021 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R020 Blender Review Viewport Specialist agent: review the scene with viewport screenshots.
- [ ] T022 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R021 Blender Rig Animate Specialist agent: rig objects with armatures and animate actions and keyframes.
- [ ] T023 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R022 Blender scene builder agent.
- [ ] T024 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R023 Blender Session Controls Specialist agent: session maintenance: telemetry opt-out and trajectory feedback.
- [ ] T025 [US1] CONN-BLENDER-CONNECTOR-CONTENT-R024 Blender technical animator agent: rig objects and animate them, then prove the motion across the frame range.
