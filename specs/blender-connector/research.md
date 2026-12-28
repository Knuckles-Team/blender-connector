# Research

Unknowns settled while building this spec.

- The wrapped upstream is the third-party `mcp-for-blender` project (formerly `blender-mcp`). Its 2.x package installs only the `mcp-for-blender` command, so the declared command is `mcp-for-blender`.
- The upstream's add-on serves its socket only in a Blender with a display; a headless run needs a virtual display, never `blender -b`.
- The served surface for a plain MCP client is ten tools; the app-extension-only tools are outside the snapshot.
- Safe mode (`BLENDER_MCP_SAFE_MODE=1`) validates scripts before they run in Blender; the connector forwards it through the environment whitelist.
- The wrapped upstream changed its licence, verified from the licence files inside the published packages: MIT up to and including release 2.4.0, GPL-3.0-or-later from release 2.4.1 on. Served upstream version: `2.3.3` (MIT), the pin of both images; the policy is `CONN-BLENDER-CONNECTOR-R024`.
- The served surface moved once under that policy, on 2026-12-27: `export_and_validate_kit` reviews the built GLB in a scene of its own, with mesh checks and an export round trip that stay inside safe mode, and the router skill gained its Absorbed skills section. The functionality keeps its name; the prompt bytes moved as this recorded cutover, so the downstream kit review sees one deliberate contract change and never a drift.
