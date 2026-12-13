---
name: sf-flow
description: 'Design or modify Salesforce record-triggered, screen, scheduled and autolaunched Flows, metadata, fault paths and automation coordination.'
---

# SF Flow

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Inventory existing automation/order of execution, data volume, permissions and current Flow capabilities. Prefer Flow for low-density automation; consider invocable Apex for medium complexity and FFLib Apex triggers at high density. Avoid duplicating orchestration across entry points.
- Use meaningful element/variable names, descriptions, narrowly scoped entry criteria, reusable subflows where justified, bulk-safe retrieval/update patterns, no record queries/DML in loops, explicit fault paths and safe user messages. Choose before/after-save appropriate to side effects.
- Integrate shared hierarchy Custom Setting plus Custom Permission bypass (sf-automation) at entry where supported; preserve criteria, fail closed, test authorized and unauthorized cases. Verify context/security and special handling for scheduled paths/async.
- Use Nebula Logger supported Flow actions for important faults, redacted details and correlation; don't swallow failures. Use current metadata schema and supported Flow test capabilities; test success, failures, bulk, recursion, permission and bypass as applicable. Use thin invocable wrappers for Apex service logic and unit test it.
- Preserve active versions and avoid unintended activation; provide dependency, configuration, version/activation and rollback plan. No activation in a live org without authorization.
- Source: https://architect.salesforce.com/docs/architect/decision-guides/guide/record-triggered .
