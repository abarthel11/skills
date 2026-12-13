---
name: sf-review
description: 'Perform Salesforce code review, security and maintainability audit, technical debt triage, architecture compliance and release readiness checks.'
---

# SF Review

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Read repository instructions, diff, relevant references, project API/framework versions and adjacent tests. Review changed paths first and wider dependencies only as needed. Review-only unless user asks for edits.
- Check FFLib facade/implementation/factories, selectors, Unit of Work and domain-handler split; thin LWC JS, helper.js/API module reuse; domain-specific utilities; XyzCons and no magic values; Clean Apex Code, naming, config/labels, Nebula logging and redaction; shared bypass consistency; permissions and version-aware security; bulk/governor/async/integration reliability.
- Check unit vs integration test policy, meaningful Assert.xxx in each Apex test, trigger handler happy path via DML, real selector query coverage, negative/bulk/security and Jest where relevant. Run available lint/Code Analyzer/tests; identify unverified checks, never fabricate.
- Report actionable findings ordered by severity, evidence/file/line, risk, minimal fix and validation. Distinguish defects, improvements and preferences; avoid arbitrary metrics or unrelated scope creep. If asked to implement, resolve targeted debt with tests, propose large migrations before changes.
