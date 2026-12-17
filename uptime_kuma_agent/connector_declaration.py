"""What Uptime Kuma provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration(
    title="Uptime Kuma",
    capabilities=(CapabilityClaim(id="telemetry", tool="uptime_kuma_get_monitors"),),
    dashboard=DashboardCard(
        widget_type="uptime_kuma",
        name="Uptime Kuma",
        category="Observability",
        icon="activity",
        env_prefix="UPTIME_KUMA",
    ),
)
