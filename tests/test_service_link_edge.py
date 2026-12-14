"""CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003: a monitor links to the service its name carries."""

import pytest
from link_support import emit, key_nodes, link_edges, served_declaration
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.links import declaration_problem, get_contract, normalize_key

PACKAGE = "uptime_kuma_agent"
SOURCE = "uptimekuma-monitors"
CONTRACT = "service-slo-link"


def _monitor(monitor_id: int, name: object) -> dict[str, object]:
    """One record of the monitor list, in the shape the monitor API documents."""
    return {
        "id": monitor_id,
        "name": name,
        "type": "http",
        "url": "https://example.invalid/health",
        "interval": 60,
        "active": True,
    }


@pytest.mark.spec("CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003")
def test_the_source_declares_a_reference_edge_of_the_contract() -> None:
    spec = load_declaration(PACKAGE).source(SOURCE)
    assert spec is not None
    (edge,) = spec.edges
    assert (edge.contract, edge.role) == (CONTRACT, "reference")
    assert edge.relationship == get_contract(CONTRACT).reference_relationship
    assert edge.target_field == "name"
    assert declaration_problem(CONTRACT, "reference", spec.record_type) is None


@pytest.mark.spec("CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003")
@pytest.mark.parametrize(
    "raw",
    ["Billing Service", "billing-service", " BILLING_SERVICE ", "billing.service"],
)
def test_the_emitted_key_is_the_contracts_own_key(raw: str) -> None:
    report, changes = emit(PACKAGE, SOURCE, [_monitor(7, raw)])
    key = normalize_key(get_contract(CONTRACT), raw)
    assert key == "service:billing-service"
    node_id = f"linkkey:{CONTRACT}:{key}"
    assert report.state == "completed"
    assert key_nodes(changes) == {node_id: {"contract": CONTRACT, "key": key}}
    assert link_edges(changes) == {("7", "observesService", node_id)}


@pytest.mark.spec("CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003")
def test_an_unusable_key_refuses_one_edge_and_not_the_run() -> None:
    report, changes = emit(
        PACKAGE, SOURCE, [_monitor(7, "!!!"), _monitor(8, "Billing Service")]
    )
    assert report.state == "completed"
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code) == ("7", "LINK_KEY_INVALID")
    assert {source for source, _, _ in link_edges(changes)} == {"8"}


@pytest.mark.spec("CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003")
def test_the_served_resources_declare_the_edge() -> None:
    """The declaration read back from connector://resources keeps the edge."""
    spec = served_declaration(PACKAGE).source(SOURCE)
    assert spec is not None
    (edge,) = spec.edges
    assert (edge.contract, edge.role, edge.relationship) == (
        "service-slo-link",
        "reference",
        "observesService",
    )
