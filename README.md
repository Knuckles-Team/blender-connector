# Blender

[Pages](https://knuckles-team.github.io/blender-connector/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=blender-connector) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/blender-connector)](https://pypi.org/project/blender-connector/) [![License](https://img.shields.io/pypi/l/blender-connector)](LICENSE) [![CI](https://github.com/Knuckles-Team/blender-connector/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/blender-connector/actions/workflows/connector.yml)

Drive a running Blender session from an assistant: build scenes, edit materials and review the viewport through Blender's MCP add-on.

## What you can ask

- Is Blender running and reachable, and which version is it?
- Which Blender tool groups are available to me, and can you switch on the materials one?
- Show me the health of every Blender tool group this connector proxies.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Blender tools")`. Arbora serves this connector as the fleet server `blender-connector`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `blender-connector`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install blender-connector
blender-connector --transport stdio
```

## Example

Checks that Blender is reachable and reports whether the toolchain is ready; nothing in the scene changes.

```python
act(
    op="fleet.call",
    params={
        "server": "blender-connector",
        "tool": "handshake",
        "arguments": {},
    },
)
```

## Tools by purpose

5 tools; 3 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Check Blender | Confirm that Blender and its add-on server are running before any scene work. | none |
| Tool groups | List, show, hide and check the health of the Blender tool groups this connector proxies. | `registry_activate`, `registry_deactivate` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `BLENDER_HOST` | no | Host where the Blender add-on server listens (default localhost). |
| `BLENDER_PORT` | no | Port of the Blender add-on server (default 9876). |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
