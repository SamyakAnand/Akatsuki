# Initial threat model

| Threat | Required control |
|---|---|
| Prompt injection in messages and files | Treat content as data; tool allowlists; no privilege escalation |
| Cross-client data leakage | Tenant-scoped queries and authorization tests |
| Secret leakage | Secret store or environment; log redaction; rotation |
| Unsafe generated code | Disposable sandbox with resource limits and no host secrets |
| Unauthorized messages or deployments | Explicit approval, scoped tokens and audit trail |
| Webhook spoofing or replay | Signature verification, timestamps and idempotency |
| Cost or quota abuse | Budgets, rate limits, metering and kill switches |
| Supply-chain compromise | Dependency pinning, scanning and protected CI |

This is an initial checklist, not a security certification.
