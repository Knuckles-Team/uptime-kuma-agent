"""What Uptime Kuma provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Check and manage the monitors, status pages, maintenance windows and notifications "
        "of an Uptime Kuma server."
    ),
    asks=(
        "Which of my monitors are down right now?",
        "Pause the website monitor for the next maintenance window and post an incident on the public status page.",
        "What was the average ping and certificate expiry for the API monitor this week?",
    ),
    example=ProfileExample(
        tool="uptime_kuma_get_monitors",
        arguments={},
        text="Returns every monitor with its settings; nothing on the server changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Connection and login",
            can_do="Connect to the server, sign in or out with a password or token, run first-time setup and read server info.",
            tools=(
                "uptime_kuma_connect",
                "uptime_kuma_disconnect",
                "uptime_kuma_login",
                "uptime_kuma_login_by_token",
                "uptime_kuma_logout",
                "uptime_kuma_need_setup",
                "uptime_kuma_setup",
                "uptime_kuma_info",
            ),
        ),
        ProfilePurpose(
            purpose="Monitors",
            can_do="List, read, add, edit, pause, resume and delete monitors.",
            tools=(
                "uptime_kuma_get_monitors",
                "uptime_kuma_get_monitor",
                "uptime_kuma_add_monitor",
                "uptime_kuma_edit_monitor",
                "uptime_kuma_pause_monitor",
                "uptime_kuma_resume_monitor",
                "uptime_kuma_delete_monitor",
                "uptime_kuma_get_game_list",
            ),
        ),
        ProfilePurpose(
            purpose="Status and history",
            can_do="See whether services are up, read heartbeats, uptime, average ping and certificate details, or wait for an event.",
            tools=(
                "uptime_kuma_service_health",
                "uptime_kuma_get_monitor_status",
                "uptime_kuma_get_monitor_beats",
                "uptime_kuma_get_heartbeats",
                "uptime_kuma_get_important_heartbeats",
                "uptime_kuma_avg_ping",
                "uptime_kuma_uptime",
                "uptime_kuma_cert_info",
                "uptime_kuma_wait_for_event",
            ),
        ),
        ProfilePurpose(
            purpose="History clean-up",
            can_do="Clear the stored events, heartbeats or statistics.",
            tools=(
                "uptime_kuma_clear_events",
                "uptime_kuma_clear_heartbeats",
                "uptime_kuma_clear_statistics",
            ),
        ),
        ProfilePurpose(
            purpose="Tags",
            can_do="Create, read, edit and delete tags and attach them to monitors.",
            tools=("uptime_kuma_*_tag", "uptime_kuma_get_tags"),
        ),
        ProfilePurpose(
            purpose="Notifications",
            can_do="Add, edit, test and delete notification channels.",
            tools=(
                "uptime_kuma_*_notification",
                "uptime_kuma_get_notifications",
                "uptime_kuma_check_apprise",
            ),
        ),
        ProfilePurpose(
            purpose="Maintenance windows",
            can_do="Schedule, edit, pause, resume and delete maintenance windows and link them to monitors and status pages.",
            tools=("uptime_kuma_*maintenance*",),
        ),
        ProfilePurpose(
            purpose="Status pages",
            can_do="Create, read, save and delete status pages and post or unpin incidents.",
            tools=(
                "uptime_kuma_add_status_page",
                "uptime_kuma_delete_status_page",
                "uptime_kuma_get_status_page",
                "uptime_kuma_get_status_pages",
                "uptime_kuma_save_status_page",
                "uptime_kuma_post_incident",
                "uptime_kuma_unpin_incident",
            ),
        ),
        ProfilePurpose(
            purpose="Docker hosts, proxies and browser",
            can_do="Manage Docker hosts and proxies and test the browser used for checks.",
            tools=(
                "uptime_kuma_*_docker_host*",
                "uptime_kuma_*_proxy",
                "uptime_kuma_get_proxies",
                "uptime_kuma_test_chrome",
            ),
        ),
        ProfilePurpose(
            purpose="API keys",
            can_do="Create, read, enable, disable and delete API keys.",
            tools=("uptime_kuma_*_api_key*",),
        ),
        ProfilePurpose(
            purpose="Account security",
            can_do="Change the password, check or set up two-factor sign-in and verify a token.",
            tools=(
                "uptime_kuma_change_password",
                "uptime_kuma_disable_2fa",
                "uptime_kuma_prepare_2fa",
                "uptime_kuma_save_2fa",
                "uptime_kuma_twofa_status",
                "uptime_kuma_verify_token",
            ),
        ),
        ProfilePurpose(
            purpose="Settings and database",
            can_do="Read and change server settings, check or shrink the database size and upload a backup.",
            tools=(
                "uptime_kuma_get_settings",
                "uptime_kuma_set_settings",
                "uptime_kuma_get_database_size",
                "uptime_kuma_shrink_database",
                "uptime_kuma_upload_backup",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load the monitors into the knowledge graph as typed nodes.",
            tools=("uptime_ingest_monitors",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="UPTIME_KUMA_URL",
            required=True,
            meaning="Base URL of your Uptime Kuma server (default http://localhost:3001).",
            example="https://uptime.example.com",
        ),
        ProfileSetting(
            name="UPTIME_KUMA_USERNAME",
            required=True,
            meaning="User name to sign in with, unless you give a token instead.",
            example="admin",
        ),
        ProfileSetting(
            name="UPTIME_KUMA_PASSWORD",
            required=True,
            meaning="Password for that user, unless you give a token instead.",
            example="<your-password>",
        ),
        ProfileSetting(
            name="UPTIME_KUMA_TOKEN",
            required=False,
            meaning="A sign-in token to use instead of the user name and password.",
            example="<your-token>",
        ),
        ProfileSetting(
            name="UPTIME_KUMA_TIMEOUT",
            required=False,
            meaning="Seconds to wait for the server to answer (default 120).",
            example="120",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Uptime Kuma",
    profile=PROFILE,
    capabilities=(CapabilityClaim(id="telemetry", tool="uptime_ingest_monitors"),),
    dashboard=DashboardCard(
        widget_type="uptime_kuma",
        name="Uptime Kuma",
        category="Observability",
        icon="activity",
        env_prefix="UPTIME_KUMA",
    ),
)
