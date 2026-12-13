---
name: sf-devops
description: 'Configure Salesforce CI/CD, scratch orgs, sandboxes, packaging, dependency validation, safe deployment and rollback.'
---

# SF DevOps

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Inspect branch strategy, package directories, dependency/package versions, CLI/CI, org type and target. Identify exact org alias/identity without exposing tokens. Prefer current sf CLI commands and official docs; avoid legacy sfdx commands where replacements supported.
- Use reproducible dependency/runtime versions, least-privilege CI auth/secret store, git source of truth, protected branches and checks. Run lint/format, Jest, Apex tests, Code Analyzer, metadata dependency and destructive-change review.
- Build minimal deployment scope/manifest; validate against authorized target org with appropriate test level before deployment. Distinguish source edit, dry-run/validation and live deploy. No production changes, destructive deployment, package install, flow activation or credential grant without explicit target/action authorization.
- Plan rollback from reviewed source history plus data recovery where needed; metadata rollback does not reverse data changes. Document manual steps, setting initialization, auth and post-deploy smoke tests/Nebula monitoring. Report exact results and failures.
- Source: https://developer.salesforce.com/docs/platform/salesforce-code-analyzer/guide/analyze.html . Verify current CLI help for deployment commands.
