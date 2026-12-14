# Phase 2: Data foundation

## Core entities

- **Organization**: tenant boundary for an agency or customer workspace.
- **User**: identity record; authentication provider linkage is a later security task.
- **Membership**: user-to-organization relationship with a role (owner, admin, member, or viewer).
- **Project**: client engagement owned by exactly one organization.
- **AuditEvent**: append-oriented record of actor, action, resource and JSON details.

## Tenant isolation rule

Every project query must include organization_id derived from a verified authenticated membership. Never trust a tenant ID supplied by a browser request. The repository methods require the tenant scope explicitly and apply it to reads; future API routes must obtain it from authorization middleware.

## Database strategy

PostgreSQL is the intended shared deployment database. SQLite is supported for local tests and development. The engine is synchronous in this phase to keep the initial persistence layer small; async DB access can be introduced when measured concurrency needs justify it.

## Security boundary

This phase does not implement login, password storage, JWT validation, RBAC enforcement, row-level security, or public project endpoints. Do not expose tenant data over an unauthenticated API. Database migrations are the production schema path; create_all is used only by isolated tests.
