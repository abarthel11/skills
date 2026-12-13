---
name: sf-data
description: 'Design Salesforce data models, SOQL/SOSL queries, selectors, DML, bulk operations, migrations and large data volume patterns.'
---

# SF Data

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Inspect schema, relationships, sharing, records/volume assumptions and existing selectors. Prefer native schema and meaningful external IDs/unique constraints. Evaluate indexing/selectivity, skew, ownership, retention and query plan where evidence available; do not invent metrics.
- Centralize reusable queries in object-specific FFLib selectors and use explicit supported data access modes. Use static queries/schema tokens and bind variables; whitelist dynamic fields/order and avoid injection. Select only necessary fields with predictable pagination and ordering.
- Bulkify collection processing; use Unit of Work for coordinated DML, choose all-or-none vs partial results deliberately and check errors. Consider locking, transaction ordering, duplicate protection, external IDs and recovery. Use Bulk API for suitable external volumes.
- Unit-test transformations/business rules, integration-test selectors using actual test records, meaningful assertions of filtering, ordering, limits, empty results and security. Test bulk and boundary behaviors.
- For migration/data changes produce mapping, dry-run/backup, data reconciliation, access controls, approved maintenance/bypass plan and rollback; never run live bulk/destructive operations without permission.
