# CONN-BLENDER-CONNECTOR — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R001 description`. Order is producer first.

- [x] T001 [US1] CONN-BLENDER-CONNECTOR-R001 Declare the mcp-for-blender stdio upstream.
- [x] T002 [US1] CONN-BLENDER-CONNECTOR-R002 Serve the full proxied surface; the initial list holds it all.
- [x] T003 [US1] CONN-BLENDER-CONNECTOR-R003 Probe the upstream for MCP support.
- [x] T004 [US1] CONN-BLENDER-CONNECTOR-R004 Behavior: an absent upstream degrades, the server stays up.
- [x] T005 [US1] CONN-BLENDER-CONNECTOR-R005 Behavior: an operator overlay switches the upstream to a remote endpoint.
- [x] T006 [US1] CONN-BLENDER-CONNECTOR-R006 A connector-native readiness tool.
- [x] T007 [US1] CONN-BLENDER-CONNECTOR-R007 Behavior: a drifted upstream reports drifted.
- [x] T008 [US1] CONN-BLENDER-CONNECTOR-R008 Wiring: the connector registers once and the fleet loads the blender group.
- [x] T009 [US1] CONN-BLENDER-CONNECTOR-R009 Acceptance: phase 1 proves the connector end to end.
- [x] T010 [US1] CONN-BLENDER-CONNECTOR-R010 Acceptance: phase 2 proves the content tier and the live surface.
- [ ] T011 [US5] CONN-BLENDER-CONNECTOR-R011 Publish the connector image.
- [ ] T012 [US5] CONN-BLENDER-CONNECTOR-R012 Publish the Blender image with a pinned application and add-on.
- [ ] T013 [US5] CONN-BLENDER-CONNECTOR-R013 Select the display: a GPU-driven X server first, software otherwise.
- [ ] T014 [US5] CONN-BLENDER-CONNECTOR-R014 The start-up script installs the add-on, selects the render device and runs as a non-root user.
- [ ] T015 [US5] CONN-BLENDER-CONNECTOR-R015 Every add-on integration is enabled from configuration and mounted secrets, off when its key is missing.
- [ ] T016 [US5] CONN-BLENDER-CONNECTOR-R016 Ship a compose bundle that runs both containers, with the GPU optional.
- [ ] T017 [US5] CONN-BLENDER-CONNECTOR-R017 An optional watch-and-drive session, off by default and never public.
- [ ] T018 [US5] CONN-BLENDER-CONNECTOR-R018 A CI smoke job runs both images and proves the scene round trip without a GPU.
- [ ] T019 [US5] CONN-BLENDER-CONNECTOR-R019 The deployment guide documents the images, the compose bundle, secrets and the viewer.
- [x] T020 [US5] CONN-BLENDER-CONNECTOR-R020 The connector runs on the current SDK line.
- [x] T021 [US5] CONN-BLENDER-CONNECTOR-R021 The add-on socket risk is documented.
- [x] T022 [US1] CONN-BLENDER-CONNECTOR-R022 Serve the scion-sdk 0.16 line: move the pin, relock, and bind the test.
- [ ] T023 [US1] CONN-BLENDER-CONNECTOR-R023 Scene frame anchors serve as one bounded typed read: the native tool, the fixed read script and the bound tests.
- [ ] T024 [US1] CONN-BLENDER-CONNECTOR-R024 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T025 [US1] CONN-BLENDER-CONNECTOR-R025 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
- [ ] T026 [US1] CONN-BLENDER-CONNECTOR-R026 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T027 [US1] CONN-BLENDER-CONNECTOR-R027 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
