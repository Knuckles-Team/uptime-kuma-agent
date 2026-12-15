# CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R001` | `tests/test_service_health.py::test_served_health_contract` | `tests/test_service_health.py` exercises the served tool with a synthetic provider, checks the contract and tests refusal. |
| T-002 | `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R002` | `tests/test_service_health.py::test_served_health_contract` | Test: `tests/test_service_health.py::test_served_health_contract` (L3). |

## Negative and boundary cases

A vendor outage, an unreachable monitor or an unauthorised health read returns the SDK typed error and never a partial health result; the refusal cases are exercised inside the served-tool test.

## Quality and release proof

Run `uv run pytest tests/test_service_health.py tests/test_service_link_edge.py` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003`: `tests/test_service_link_edge.py::test_the_emitted_key_is_the_contracts_own_key` — serves recorded records through the real sync runner and asserts the key node and the edge match the contract key for each spelling; `test_an_unusable_key_refuses_one_edge_and_not_the_run` asserts one per-edge refusal with a completed run.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003` | `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003` (a value that is no key refuses one edge) | n/a: the key is a pure function of the record value and the contract, so it needs no other service | n/a: each record is read and mapped on its own | `CONN-UPTIME-KUMA-AGENT-SERVICE-HEALTH-R003` (a refused edge leaves the record and its other edges in the batch) | n/a: the key node id is a pure function of the contract and the key, so a replay lands the same node | n/a: the sync budget of the SDK bounds the run | n/a: the row reads records with the existing credential | n/a: the edge is added in the same release as the SDK 0.17 move |
