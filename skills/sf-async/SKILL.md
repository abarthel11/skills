---
name: sf-async
description: 'Implement Queueable, Batch, Scheduled Apex, asynchronous Flow and scalable background processing with safe retries and transaction boundaries.'
---

# SF Async

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Choose the simplest supported async mechanism for volume, latency, chaining, callouts, transaction limits and observability. Prefer Queueable for discrete jobs, Batch for partitioned large datasets, scheduled orchestration for timed jobs; verify current constraints.
- Keep job classes thin, delegate to FFLib service facade, serialize only appropriate identifiers/data, re-query safely, avoid assuming caller security or bypass context persists. Use AllowsCallouts where required, handle DML/callout ordering and transaction boundaries.
- Avoid enqueue-per-record patterns, uncontrolled chains, duplicate jobs, unbounded retries and fragile static recursion flags. Use bounded retry and idempotent processing; persist status/recovery when necessary, respect org capacity and scheduling.
- Use Nebula Logger with job/correlation IDs and appropriate persistence strategy; never log secrets. Unit test service and job logic with ApexMocks, test async execution with Test.startTest/stopTest where applicable; integration-test operational seams as needed.
- Document scheduling, permissions, limits, failure/retry/reconciliation and cancellation/rollback. No live scheduling or jobs without authorization.
