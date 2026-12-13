---
name: sf-project
description: 'Initialize or modernize Salesforce DX project structure, source organization, CLI, tooling, dependencies and CI foundations.'
---

# SF Project

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Inspect sfdx-project.json, package directories, manifests, namespace, packaging, source tracking, project instructions and lockfiles. Preserve existing tooling and layout unless migration is approved.
- For greenfield use current sf CLI project generation, source format, least-privilege org authentication, git ignores for auth/config caches and reproducible JS tooling.
- Prefer logical Apex subfolders (application, controllers, services/domain, domains, selectors, triggerHandlers, integrations/common and per provider, utilities, constants, configuration, exceptions, automation, async, tests/unit, tests/integration, tests/mocks, tests/factories). Verify CLI source round-trip, packaging, retrieval and deployment before choosing nested layout; use compatible package directories or flat classes if required. LWC bundles stay directly under lwc.
- Prefer version-pinned FFLib Apex Common, ApexMocks and Nebula Logger following sf-fflib and verified upstream installation docs. Inventory installed packages/source and dependency order; never deploy or install into an org without authorization.
- Configure ESLint, Prettier Apex/XML, Jest, Code Analyzer and CI checks as appropriate, respecting existing manager/lockfile; use docs and readme-generator for commands and structure. Establish nonproduction development and validation path.
- Deliver scaffold/config diff, dependencies and versions, install/validation commands, permission/setup steps, and project-specific exceptions.
