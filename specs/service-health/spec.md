# CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH — Service health access

Owner: uptime-kuma-agent. Cross-repo ID: `SCION-CONNECTOR-CONTROL-R038`.

## Purpose and user stories

A caller reads monitor health and its last observed check through one tool.

## Why a new spec

The connector-content and connector-identity specs cover packaging and naming,
not monitor health or its access contract.

## Delivery mapping

Component: uptime-kuma-agent connector
Part: conn.infra.uptime-kuma-agent — uptime-kuma-agent

Code: ../../uptime_kuma_agent/__init__.py

## User Scenarios & Testing

### User Story 1 - Service health access (Priority: P1)

The fleet operator and the engine rely on this behaviour of `uptime-kuma-agent`: Serve monitor ID, name, latest provider heartbeat status and check time through a read-only MCP operation. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `uptime-kuma-agent` connector built from the default branch, **When** `tests/test_service_health.py::test_served_health_contract` runs, **Then** `tests/test_service_health.py` exercises the served tool with a synthetic provider, checks the contract and tests refusal.

### User Story 2 - Service-health tool matches the declared UptimeMonitor contract (Priority: P1)

The fleet operator and the engine rely on this behaviour of `uptime-kuma-agent`: The served `uptime_kuma_service_health` tool returns name, status and last-check for each monitor, matching `access_contracts.ttl`. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `uptime-kuma-agent` connector built from the default branch, **When** `tests/test_service_health.py::test_served_health_contract` runs, **Then** test: `tests/test_service_health.py::test_served_health_contract` (L3).

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.

## Requirements

- **FR-001**: Service health access. Rows: `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R001`.
- **FR-002**: Service-health tool matches the declared UptimeMonitor contract. Rows: `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R002`.

## Success Criteria

- **SC-001**: `tests/test_service_health.py` exercises the served tool with a synthetic provider, checks the contract and tests refusal. Rows: `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R001`.
- **SC-002**: Test: `tests/test_service_health.py::test_served_health_contract` (L3). Rows: `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R002`.

## Assumptions

- The `uptime-kuma-agent` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R001` | plan.md Production caller chain | T-001 | tests/test_service_health.py::test_served_health_contract |
| FR-002 | `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R002` | plan.md Production caller chain | T-002 | tests/test_service_health.py::test_served_health_contract |

## Cross-connector use cases

### CQ-1 Which business services have an uptime monitor?

Joins UptimeMonitor from uptime-kuma-agent with CmdbBusinessService from servicenow-api and FactSheet from leanix-agent.

- Join keys: the shared service key `service:{name}` of the service-slo-link contract; the business service name is the anchor and the monitor name is the reference.
- OWL: `uptimekuma:observesService` is a sub-property of `core:observesService` with domain `UptimeMonitor` and range `core:LinkKey`; the engine derives the join over `hasLinkKey`.
- SHACL: each UptimeMonitor has at most one observesService; the key matches `service:[a-z0-9-]+`.
- UQL: match (s:CmdbBusinessService)-[:hasLinkKey]->(k:LinkKey)<-[:observesService]-(m:UptimeMonitor) return s.name, m.name

### CQ-2 Which monitored services have no dashboard?

Joins UptimeMonitor from uptime-kuma-agent with Dashboard from grafana-mcp and Deployment from container-manager-mcp.

- Join keys: the shared service key `service:{name}`; the deployment service name is the anchor.
- OWL: `core:observesService` is derived over the key for both observing classes; a service with no Dashboard reference is the open case.
- SHACL: a key node has a contract and a key property, both strings, and at least one anchor.
- UQL: match (p:Deployment)-[:hasLinkKey]->(k:LinkKey)<-[:observesService]-(m:UptimeMonitor) where not exists ((d:Dashboard)-[:observesService]->(k)) return p.name

### CQ-3 Which services are monitored and traced?

Joins UptimeMonitor from uptime-kuma-agent with Trace from langfuse-agent and FactSheet from leanix-agent.

- Join keys: the shared service key `service:{name}`; the fact sheet name is the anchor.
- OWL: `core:observesService` links each observing record to the same key node as the fact sheet.
- SHACL: a monitor name that is no service name emits no key edge.
- UQL: match (f:FactSheet)-[:hasLinkKey]->(k:LinkKey)<-[:observesService]-(m:UptimeMonitor), (k)<-[:observesService]-(t:Trace) return f.name, m.name, count(t)
