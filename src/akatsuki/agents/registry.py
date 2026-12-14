"""Declarative catalog of service agents; execution adapters come in later phases."""
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class AgentSpec:
    id: str
    name: str
    department: str
    description: str
    capabilities: tuple[str, ...]


AGENTS = (
    AgentSpec("intake", "Client Intake", "operations", "Structures client requirements.", ("requirements", "scope", "acceptance-criteria")),
    AgentSpec("architect", "Solution Architect", "engineering", "Proposes reviewable technical architecture.", ("architecture", "estimation")),
    AgentSpec("web-dev", "Web Developer", "engineering", "Plans and builds web applications.", ("frontend", "backend", "api")),
    AgentSpec("app-dev", "Application Developer", "engineering", "Plans mobile, desktop and internal apps.", ("mobile", "desktop")),
    AgentSpec("data-analyst", "Data Analyst", "data", "Profiles, cleans and analyzes data.", ("sql", "python", "eda", "bi")),
    AgentSpec("ml-engineer", "ML Engineer", "data", "Builds and evaluates ML solutions.", ("ml", "forecasting")),
    AgentSpec("dl-nlp", "Deep Learning and NLP Engineer", "ai", "Builds DL, NLP and multimodal systems.", ("dl", "nlp", "ocr", "vision", "speech")),
    AgentSpec("agent-engineer", "Agentic AI Engineer", "ai", "Designs LLM, RAG and agent systems.", ("llm", "rag", "agents", "mcp")),
    AgentSpec("automation", "Automation Engineer", "automation", "Designs API and workflow automation.", ("n8n", "webhooks", "integrations")),
    AgentSpec("qa", "Quality Engineer", "quality", "Defines and runs quality checks.", ("testing", "security-review")),
    AgentSpec("devops", "Cloud and DevOps Engineer", "operations", "Plans deployments and monitoring.", ("docker", "ci-cd", "deployment")),
    AgentSpec("project-manager", "Project Manager", "operations", "Coordinates milestones and approvals.", ("planning", "tracking")),
)


def list_agents() -> list[dict[str, object]]:
    return [asdict(agent) for agent in AGENTS]
