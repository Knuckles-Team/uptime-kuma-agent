# Uptime Kuma

[Pages](https://knuckles-team.github.io/uptime-kuma-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=uptime-kuma-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/uptime-kuma-agent)](https://pypi.org/project/uptime-kuma-agent/) [![License](https://img.shields.io/pypi/l/uptime-kuma-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/uptime-kuma-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/uptime-kuma-agent/actions/workflows/connector.yml)

Check and manage the monitors, status pages, maintenance windows and notifications of an Uptime Kuma server.

## What you can ask

- Which of my monitors are down right now?
- Pause the website monitor for the next maintenance window and post an incident on the public status page.
- What was the average ping and certificate expiry for the API monitor this week?

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Uptime Kuma tools")`. Arbora serves this connector as the fleet server `uptime-kuma-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `uptime-kuma-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install uptime-kuma-agent
UPTIME_KUMA_URL=https://uptime.example.com UPTIME_KUMA_USERNAME=admin UPTIME_KUMA_PASSWORD=<your-password> uptime-kuma-agent --transport stdio
```

## Example

Returns every monitor with its settings; nothing on the server changes.

```python
act(
    op="fleet.call",
    params={
        "server": "uptime-kuma-agent",
        "tool": "uptime_kuma_get_monitors",
        "arguments": {},
    },
)
```

## Tools by purpose

90 tools; 37 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Connection and login | Connect to the server, sign in or out with a password or token, run first-time setup and read server info. | `uptime_kuma_connect`, `uptime_kuma_disconnect`, `uptime_kuma_login`, `uptime_kuma_login_by_token`, `uptime_kuma_logout`, `uptime_kuma_setup` |
| Monitors | List, read, add, edit, pause, resume and delete monitors. | `uptime_kuma_add_monitor`, `uptime_kuma_delete_monitor`, `uptime_kuma_edit_monitor`, `uptime_kuma_pause_monitor`, `uptime_kuma_resume_monitor` |
| Status and history | See whether services are up, read heartbeats, uptime, average ping and certificate details, or wait for an event. | none |
| History clean-up | Clear the stored events, heartbeats or statistics. | `uptime_kuma_clear_events`, `uptime_kuma_clear_heartbeats`, `uptime_kuma_clear_statistics` |
| Tags | Create, read, edit and delete tags and attach them to monitors. | `uptime_kuma_add_monitor_tag`, `uptime_kuma_add_tag`, `uptime_kuma_delete_monitor_tag`, `uptime_kuma_delete_tag`, `uptime_kuma_edit_tag` |
| Notifications | Add, edit, test and delete notification channels. | `uptime_kuma_add_notification`, `uptime_kuma_delete_notification`, `uptime_kuma_edit_notification`, `uptime_kuma_test_notification` |
| Maintenance windows | Schedule, edit, pause, resume and delete maintenance windows and link them to monitors and status pages. | `uptime_kuma_add_maintenance`, `uptime_kuma_add_monitor_maintenance`, `uptime_kuma_add_status_page_maintenance`, `uptime_kuma_delete_maintenance`, `uptime_kuma_edit_maintenance`, `uptime_kuma_pause_maintenance`, `uptime_kuma_resume_maintenance` |
| Status pages | Create, read, save and delete status pages and post or unpin incidents. | `uptime_kuma_add_status_page`, `uptime_kuma_delete_status_page`, `uptime_kuma_post_incident`, `uptime_kuma_save_status_page`, `uptime_kuma_unpin_incident` |
| Docker hosts, proxies and browser | Manage Docker hosts and proxies and test the browser used for checks. | `uptime_kuma_add_docker_host`, `uptime_kuma_add_proxy`, `uptime_kuma_delete_docker_host`, `uptime_kuma_delete_proxy`, `uptime_kuma_edit_docker_host`, `uptime_kuma_edit_proxy` |
| API keys | Create, read, enable, disable and delete API keys. | `uptime_kuma_add_api_key`, `uptime_kuma_delete_api_key`, `uptime_kuma_disable_api_key`, `uptime_kuma_enable_api_key` |
| Account security | Change the password, check or set up two-factor sign-in and verify a token. | `uptime_kuma_change_password`, `uptime_kuma_disable_2fa`, `uptime_kuma_prepare_2fa`, `uptime_kuma_save_2fa` |
| Settings and database | Read and change server settings, check or shrink the database size and upload a backup. | `uptime_kuma_set_settings`, `uptime_kuma_shrink_database`, `uptime_kuma_upload_backup` |
| Knowledge graph | Load the monitors into the knowledge graph as typed nodes. | `uptime_ingest_monitors` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `UPTIME_KUMA_URL` | yes | Base URL of your Uptime Kuma server (default http://localhost:3001). |
| `UPTIME_KUMA_USERNAME` | yes | User name to sign in with, unless you give a token instead. |
| `UPTIME_KUMA_PASSWORD` | yes | Password for that user, unless you give a token instead. |
| `UPTIME_KUMA_TOKEN` | no | A sign-in token to use instead of the user name and password. |
| `UPTIME_KUMA_TIMEOUT` | no | Seconds to wait for the server to answer (default 120). |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
