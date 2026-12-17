# CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT — The connector serves its packaged content

Owner: uptime-kuma-agent. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `uptime-kuma` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Delivery mapping

Component: uptime-kuma-agent connector
Part: conn.infra.uptime-kuma-agent — uptime-kuma-agent

Code: ../../uptime_kuma_agent/__init__.py

## User Scenarios & Testing

### User Story 1 - Default content (Priority: P1)

The fleet operator and the engine rely on this behaviour of `uptime-kuma-agent`: `pyproject.toml` declares `uptime-kuma` as the single `scion_sdk.connector` entry point. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `uptime-kuma-agent` connector built from the default branch, **When** `tests/test_default_content_surfaces.py::test_default_content_surfaces` runs, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### User Story 2 - Declare access contracts for the competency reads of uptime-kuma-agent (Priority: P1)

The fleet operator and the engine rely on this behaviour of `uptime-kuma-agent`: Subsystem: connector `uptime-kuma-agent`. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `uptime-kuma-agent` connector built from the default branch, **When** `tests/test_access_contracts.py::test_competency_contracts_certified` runs, **Then** test: `tests/test_access_contracts.py::test_competency_contracts_certified` (L2) runs the connector ontology certification and validates each recording against its contract.

### User Story 3 - Monitor list operation contract and recorded response for the cross-source mapping (Priority: P1)

The fleet operator and the engine rely on this behaviour of `uptime-kuma-agent`: Stage: connector served tool. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `uptime-kuma-agent` connector built from the default branch, **When** `tests/test_service_health.py::test_served_health_contract` runs, **Then** l3: a served-tool test in the connector returns the recorded fields, and the conformance kit run of `scion-sdk` passes.

### User Story 4 - Add access contracts for monitors and heartbeats (Priority: P2)

The fleet operator and the engine rely on this behaviour of `uptime-kuma-agent`: Subsystem: connector `uptime-kuma-agent`. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `uptime-kuma-agent` connector built from the default branch, **When** `tests/test_access_contracts.py::test_monitor_and_heartbeat_contracts` runs, **Then** test: `tests/test_access_contracts.py::test_monitor_and_heartbeat_contracts` (L2) runs the ontology certification.

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.

## Requirements

- **FR-001**: Default content. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R001`.
- **FR-002**: Declare access contracts for the competency reads of uptime-kuma-agent. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R005`.
- **FR-003**: Monitor list operation contract and recorded response for the cross-source mapping. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R003`.
- **FR-004**: Add access contracts for monitors and heartbeats. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R002`.
- **FR-005**: The packaged ontology extends only the core ontology and redeclares no core term (`CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R007`).
- **FR-006**: Uptime Kuma operator agent. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R010`.
- **FR-007**: Platform administrator agent. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R011`.
- **FR-008**: Service reliability engineer agent. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R012`.
- **FR-009**: Status page owner agent: tell users the truth about service state through status pages and alerts. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R013`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R001`.
- **SC-002**: Test: `tests/test_access_contracts.py::test_competency_contracts_certified` (L2) runs the connector ontology certification and validates each recording against its contract. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R005`.
- **SC-003**: L3: a served-tool test in the connector returns the recorded fields, and the conformance kit run of `scion-sdk` passes. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R003`.
- **SC-004**: Test: `tests/test_access_contracts.py::test_monitor_and_heartbeat_contracts` (L2) runs the ontology certification. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R002`.
- **SC-005**: The prompt `uptime-kuma-agent-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R010`.
- **SC-006**: The prompt `uptime-kuma-agent-platform-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R011`.
- **SC-007**: The prompt `uptime-kuma-agent-service-reliability-engineer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R012`.
- **SC-008**: The prompt `uptime-kuma-agent-status-page-owner` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R013`.

## Assumptions

- The `uptime-kuma-agent` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Why a new spec

Searched `specs/` of `uptime-kuma-agent` with `git grep` for the terms of this spec. No other spec of this repository owns the capability, so this spec owns it.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R001` | plan.md Production caller chain | T-001 | tests/test_default_content_surfaces.py::test_default_content_surfaces |
| FR-002 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R005` | plan.md Production caller chain | T-002 | tests/test_access_contracts.py::test_competency_contracts_certified |
| FR-003 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R003` | plan.md Production caller chain | T-003 | tests/test_service_health.py::test_served_health_contract |
| FR-004 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R002` | plan.md Production caller chain | T-004 | tests/test_access_contracts.py::test_monitor_and_heartbeat_contracts |
| FR-005 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R007` | plan.md Production caller chain | T-006 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-006 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R010` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R012` | [plan.md](plan.md) | T-009 | [test-spec.md](test-spec.md) |
| FR-009 | `CONN-UPTIME-KUMA-AGENT-CONNECTOR-CONTENT-R013` | [plan.md](plan.md) | T-010 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The packaged uptime ontology joins with the classes other fleet connectors serve through the core parents this pack extends. Each competency question joins them with the classes of at least two other fleet connectors.

### CQ-1 Which heartbeats back the health reading a served monitor carries?

Joins the HeartbeatStat samples this connector serves with the UptimeMonitor they measure and the core:Heartbeat parent the pack extends.

- Join keys: the monitor name carried by `heartbeatOf`; the monitor is the anchor and the heartbeat sample is the reference.
- OWL: `HeartbeatStat` is a sub-class of `core:Heartbeat` and `UptimeMonitor` a sub-class of `core:Monitor`; `heartbeatOf` has domain `HeartbeatStat` and range `UptimeMonitor`, so the engine derives the join inside the packaged pack.
- SHACL: every HeartbeatStat sample names exactly one UptimeMonitor through `heartbeatOf`; a sample that names no monitor joins no monitor.
- UQL: match (h:HeartbeatStat)-[:heartbeatOf]->(m:UptimeMonitor) return h.heartbeatTime, m.name, h.heartbeatStatus

### CQ-2 Which monitors carry the tags that the fleet groups its records by?

Joins the MonitorTag labels this connector serves with the UptimeMonitor they tag and the core:Tag parent the pack extends.

- Join keys: the tag label carried by `taggedWith`; the tag is the anchor and the monitor is the reference.
- OWL: `MonitorTag` is a sub-class of `core:Tag`; `taggedWith` has domain `UptimeMonitor` and range `MonitorTag`, so a record the engine tags with the same label joins over the core parent.
- SHACL: every tagged monitor names at least one tag label; a monitor tagged with an empty label emits no join edge.
- UQL: match (m:UptimeMonitor)-[:taggedWith]->(t:MonitorTag) return t.label, count(m)

### CQ-3 Which notification providers alert on the monitors a status page publishes?

Joins the Notification providers this connector serves with the UptimeMonitor they alert on and the core:StatusPage the monitors publish to.

- Join keys: the provider name carried by `notifiesVia` and the status page reached by `onStatusPage`; the monitor is the anchor of both edges.
- OWL: `Notification` is a sub-class of `core:ConfigurationItem`; `notifiesVia` has domain `UptimeMonitor` and range `Notification`, and `onStatusPage` has range `core:StatusPage`, so the provider and the page join over the monitor.
- SHACL: every monitor names the providers that alert on it and the page that publishes it; a monitor with no provider emits no alert edge.
- UQL: match (m:UptimeMonitor)-[:notifiesVia]->(n:Notification), (m)-[:onStatusPage]->(p) return n.label, p.name, m.name
