"""Initial API surface for local development."""
from fastapi import FastAPI
from akatsuki.agents.registry import list_agents
from akatsuki.core.config import get_settings
from akatsuki.integrations.registry import list_integrations

settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0")


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "akatsuki-api", "environment": settings.app_env}


@app.get(f"{settings.api_prefix}/agents", tags=["agents"])
def agents() -> dict[str, object]:
    items = list_agents()
    return {"items": items, "count": len(items)}


@app.get(f"{settings.api_prefix}/integrations", tags=["integrations"])
def integrations() -> dict[str, object]:
    items = list_integrations()
    return {"items": items, "count": len(items), "note": "Catalog only; planned entries are not live."}
