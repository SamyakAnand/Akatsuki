# Akatsuki AI

**Akatsuki** is an open, modular foundation for an AI-powered software services agency. The product direction is internal-first with a SaaS-ready architecture: a coordinated workforce of specialized agents that can help deliver web and app development, agentic AI, data analytics, ML/DL, NLP, automation, dashboards and cloud/DevOps services.

> Current status: Phase 1 foundation scaffold. This is not yet a functioning autonomous agency or production SaaS. Agent and integration catalogs are declarative; they do not execute tasks or connect to external services yet.

## Current foundation

- FastAPI application with health, agent-catalog and integration-catalog endpoints.
- Environment-backed settings and example environment file.
- Declarative service-agent catalog spanning engineering, data, AI, automation, quality and operations.
- Integration catalog for WhatsApp, Telegram, Instagram, Facebook, LinkedIn, Substack, GitHub, OpenAI, Gemini, Hermes, n8n and Obsidian.
- Architecture, phased roadmap and initial threat model.
- Starter tests and Python packaging configuration.

Every integration is marked `planned` until credentials, callbacks and end-to-end tests prove it is connected.

## Run locally

Requires Python 3.11 or newer.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
uvicorn akatsuki.api.main:app --reload --host 127.0.0.1 --port 8766
```

Open http://127.0.0.1:8766/docs for the API explorer.

Endpoints:
- `GET /health`
- `GET /api/v1/agents`
- `GET /api/v1/integrations`

## Project direction

1. Platform core: users, tenants, permissions, PostgreSQL, audit log and durable job queue.
2. Agent runtime: model-provider adapters, LangGraph orchestration, evaluation, sandboxed workers and approvals.
3. Service factories: reusable workflows for websites, apps, AI/RAG, analytics, ML/DL/NLP, automation and dashboards.
4. CRM and integrations: messaging, social, GitHub, n8n, Obsidian and publishing workflows.
5. Delivery operations: CI/CD, deployment adapters, monitoring, backups and rollback.
6. SaaS readiness: tenant isolation, billing, quotas, client portal and operational controls.

See [architecture](docs/architecture/overview.md), [roadmap](docs/roadmap/phases.md) and [threat model](docs/security/threat-model.md).

## Security and deployment

- Never commit secrets, OAuth tokens, customer data or local `.env` files.
- Do not expose the development server publicly.
- Require human approval before sending messages, publishing content, billing, destructive repository actions or production deployment.
- Execute generated code only in disposable, resource-limited sandboxes.
- Free cloud tiers are optional and subject to quotas and provider terms; unlimited free production hosting is not promised.

## License

All rights reserved unless a separate license is added to this repository.
