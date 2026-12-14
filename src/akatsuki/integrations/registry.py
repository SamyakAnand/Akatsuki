"""Integration catalog. Planned means no live adapter or credentials are configured."""
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class IntegrationSpec:
    id: str
    category: str
    purpose: str
    status: str = "planned"


INTEGRATIONS = (
    IntegrationSpec("whatsapp", "messaging", "WhatsApp Business Cloud API"),
    IntegrationSpec("telegram", "messaging", "Telegram Bot API"),
    IntegrationSpec("instagram", "social", "Instagram professional account APIs"),
    IntegrationSpec("facebook", "social", "Meta Pages and messaging APIs"),
    IntegrationSpec("linkedin", "social", "LinkedIn authorized APIs"),
    IntegrationSpec("substack", "publishing", "Newsletter workflow; access to be verified"),
    IntegrationSpec("github", "engineering", "Repositories, issues, pull requests and CI"),
    IntegrationSpec("openai", "models", "OpenAI model provider"),
    IntegrationSpec("gemini", "models", "Google Gemini model provider"),
    IntegrationSpec("hermes", "agents", "Agent runtime adapter"),
    IntegrationSpec("n8n", "automation", "Workflow orchestration"),
    IntegrationSpec("obsidian", "knowledge", "Local knowledge vault"),
)


def list_integrations() -> list[dict[str, str]]:
    return [asdict(item) for item in INTEGRATIONS]
