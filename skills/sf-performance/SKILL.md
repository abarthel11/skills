---
name: sf-performance
description: 'Investigate Salesforce governor limits, large data volumes, SOQL selectivity, CPU, DML, async scale, LWC performance and integration throughput.'
---

# SF Performance

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Inspect workload, actual measurements/logs available, data shape, API version, org limits, existing queries and transaction boundaries. Separate hypotheses from measured bottlenecks.
- Use Nebula diagnostics and approved profiling with sanitized data; evaluate CPU/heap, query count/selectivity, DML/locks/skew, batching, async queues, latency and event/API quotas. Verify current limits in official docs and target org.
- Prefer bulkified selectors, collections/maps, meaningful selectivity, narrow fields, controlled pagination and Unit of Work; avoid SOQL/DML/callouts per record, repeated work and unbounded caches. Use appropriate LDS/wire caching and debounce/search/pagination in LWC. Consider async and middleware only when justified.
- Propose minimal changes and measurable before/after checks, tests with realistic bulk shapes, security/consistency implications and rollback. Do not claim performance gains without evidence; never load-test production without authorization.
