---
name: sf-events
description: 'Implement Salesforce event-driven integrations using Platform Events, Change Data Capture, Pub/Sub API, subscriptions and reliable event processing.'
---

# SF Events

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Choose Platform Events for business events and CDC for record change notifications; assess external Pub/Sub versus supported UI/event consumers, latency, event limits, delivery semantics, permissions and transaction timing. Verify current org capabilities and retention.
- Define event contract, versioning, schema, correlation and idempotency keys; publish after commit when consumers require committed data, immediate only with justified semantics. Evaluate publish results and callbacks when appropriate; avoid assuming delivery exactly once.
- Build bulk-safe subscribers and FFLib service orchestration. Design persistence/checkpointing and deduplication, replay handling, retry/dead-letter/reconciliation for missed events; replay IDs are opaque and retention is finite. Avoid storing sensitive data in event payloads or logs.
- Use Nebula for safe event correlation and error visibility; distinguish publisher success from downstream processing. Unit-test publisher/transformer/service and integration-test actual event behavior where authorized. Verify bulk, duplicate and failure paths.
- Document event schema, subscription setup, quota assumptions, replay/recovery and monitoring. Source: https://developer.salesforce.com/docs/platform/pub-sub-api/guide/event-message-durability.html .
