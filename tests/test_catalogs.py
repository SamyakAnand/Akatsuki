from akatsuki.agents.registry import list_agents
from akatsuki.integrations.registry import list_integrations


def test_agent_catalog_has_unique_ids():
    agents = list_agents()
    ids = [agent["id"] for agent in agents]
    assert len(ids) == len(set(ids))
    assert len(agents) >= 10


def test_integrations_are_explicitly_planned():
    items = list_integrations()
    ids = [item["id"] for item in items]
    assert len(ids) == len(set(ids))
    assert all(item["status"] == "planned" for item in items)
