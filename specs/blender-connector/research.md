# Research

Unknowns settled while building this spec.

- The wrapped upstream is the third-party `mcp-for-blender` project (formerly `blender-mcp`). Its 2.x package installs only the `mcp-for-blender` command, so the declared command is `mcp-for-blender`.
- The upstream's add-on serves its socket only in a Blender with a display; a headless run needs a virtual display, never `blender -b`.
- The served surface for a plain MCP client is ten tools; the app-extension-only tools are outside the snapshot.
- Safe mode (`BLENDER_MCP_SAFE_MODE=1`) validates scripts before they run in Blender; the connector forwards it through the environment whitelist.
- The wrapped upstream crossed a licence cliff, verified from its own licence files: MIT up to and including version 2.3.4 (commit 6105436), GPL-3.0-or-later from 2.4.0 on (`LICENSE-MIT`, `LICENSE`). The installed upstream is the 2.0.0 line; the served-era policy is `CONN-BLENDER-CONNECTOR-R024`.
