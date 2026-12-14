# Delivery roadmap

## Phase 1 — foundation (current)
Python package, environment settings, health API, agent and integration catalogs, architecture and security documentation, starter tests.

## Phase 2 — platform core
PostgreSQL migrations, users, tenants, RBAC, audit log, Redis-backed queue, retries, idempotency, cancellation, project and artifact records.

## Phase 3 — agent runtime
OpenAI, Gemini and local-model provider interfaces; LangGraph orchestration; evaluation and traces; sandboxed workers; approval gates.

## Phase 4 — service factories
Web/app, AI/RAG, data/BI, ML/DL/NLP, automation and dashboard templates; requirements-to-plan, scaffold, test and delivery workflows.

## Phase 5 — CRM and integrations
WhatsApp, Telegram, Meta, LinkedIn, GitHub and n8n adapters; Obsidian sync; Substack workflow subject to supported access; consent and webhook security.

## Phase 6 — delivery operations
Docker, CI/CD, deployment adapters, secrets, monitoring, backups and rollback.

## Phase 7 — SaaS readiness
Tenant isolation tests, billing, usage metering, quotas, client portal, support, retention/export/deletion and incident response.

## Release gates
Each phase requires automated tests, threat-model review and rollback documentation. An integration remains planned until credentials, callbacks and end-to-end tests verify it.
