---
name: sf-apex
description: 'Design, generate and refactor clean Apex classes, FFLib facades, services, domains, selectors, controllers, utilities and trigger handlers.'
---

# SF Apex

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Prefer current FFLib patterns (sf-fflib) and Clean Apex Code: SOLID, DRY, KISS, small purposeful methods, semantic names, guard clauses, shallow nesting, clear ownership, explicit security, typed exceptions, comments explaining why. Do not create unnecessary layers for trivial logic.
- Use thin entry points, service facade -> injected service implementation -> selector/domain/Unit of Work. Centralize reusable queries in selectors and DML orchestration at service boundary. Use domain-specific utilities first; inspect and extend existing useful classes before introducing duplicate functionality.
- Eliminate magic strings, numbers, dates, statuses and other fixed values; put potentially reusable values into domain-specific XyzCons classes (public static final), class-specific fixed values as private static final at top. Use enums, platform schema tokens, Custom Labels and configurable metadata when semantically better; do not extract structural syntax or dynamic runtime values. Avoid constants for secrets.
- Bulkify collection operations; no SOQL/DML or callouts in per-record loops unless explicitly bounded and justified. Respect transaction limits and data access modes; use sf-security for security assessment. Use Nebula at meaningful operation boundaries; log safe exception detail once and preserve failure.
- Generate class XML, tests and precise dependencies. Use unit tests for services/controllers/domains/utils with ApexMocks; selectors and trigger handlers integration tests as agreed. At least one meaningful Assert.xxx per test, include relevant negative/bulk/security cases.
- Preserve old APIs unless approved; report opportunities to improve code separately from risky migrations.
