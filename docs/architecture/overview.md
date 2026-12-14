# Akatsuki architecture

## Product boundary
Build the internal AI services operating system first, while keeping tenant-aware boundaries for a later SaaS edition. This repository is not production-ready and must not receive untrusted public traffic.

## Layers
1. Experience: Doom-themed Next.js command center, client portal and CRM.
2. API: FastAPI with versioned REST endpoints.
3. Orchestration: LangGraph workflows, typed task contracts and human approval gates.
4. Execution: isolated workers with tool permissions, timeouts, cancellation and audit events. Hermes is an optional runtime adapter, not the security boundary.
5. Integrations: messaging, social platforms, GitHub, model providers, n8n and Obsidian adapters.
6. Data: PostgreSQL, pgvector, Redis and artifact storage.
7. Delivery: Docker, CI and deployment adapters targeting free tiers where viable.

## Service departments
Agentic AI, web development, apps, data analytics and BI, ML, DL, NLP and multimodal AI, automation, dashboards, enterprise software, cloud and DevOps, and technical consulting.

## Security principles
- Never commit API keys, OAuth tokens, customer data or local environment files.
- Tenant isolation is mandatory before a public client portal.
- Use least-privilege OAuth scopes and per-integration credentials.
- Treat messages, uploads and retrieved documents as untrusted data.
- Require human approval for sending messages, publishing, billing, destructive Git actions and production deployment.
- Run generated code in disposable, resource-limited sandboxes.
- Audit consequential actions with actor, tenant, tool, approval and outcome.

## Free-first deployment
Local development and self-hosting are the baseline. Cloud free tiers have quotas, sleep policies and changing terms. Never promise unlimited or perpetual free hosting.
