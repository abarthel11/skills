---
name: sf-development
description: 'Coordinate Salesforce architecture, development and delivery. Use for cross-cutting Salesforce features, implementations, design decisions, projects, and orchestrating specialist skills.'
---

# SF Development

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

## Workflow
1. Establish scope, repository/revision, intended org, business outcomes, scale, security, release and constraints. Distinguish brainstorm/design, implementation, review and deployment. Read only in design mode.
2. Route to relevant specialist skills by name; load their instructions if available. Do not claim a separate agent/tool was invoked when only reading instructions.
3. Research current official documentation, release changes and framework compatibility. Choose native capability where appropriate; prefer FFLib for Apex architecture and Nebula for observability.
4. Propose a minimal maintainable design with explicit data/transaction boundaries, dependencies, reuse opportunities, tests and org configuration.
5. Implement only authorized scope. Run appropriate checks; separate deployment from source authoring. Document findings, files changed, commands, results, caveats and follow-ups. Use docs/readme-generator where applicable.

## Specialist routing
| Intent | Skill |
|---|---|
| Project scaffold, structure, tooling | sf-project |
| FFLib setup, factories, facades, mocks | sf-fflib |
| LWC and reusable JS utilities | sf-lwc |
| Apex classes, services, selectors, domains | sf-apex |
| Objects, fields, settings, labels, permissions metadata | sf-metadata |
| External integration design/client | sf-integration |
| OAuth, credentials, inbound clients | sf-auth |
| Platform Events, CDC, Pub/Sub | sf-events |
| Queueable, Batch, Scheduled Apex | sf-async |
| Trigger/flow bypass, recursion and ordering | sf-automation |
| Declarative flows | sf-flow |
| SOQL, DML, data modeling | sf-data |
| Security and permission reviews | sf-security |
| Tests, fixtures and mocks | sf-testing |
| Quality audit and technical debt | sf-review |
| Limits, scale and profiling | sf-performance |
| CI/CD, validation and deployments | sf-devops |
| Upcoming release assessment | sf-release-prep |
| Approved seasonal upgrade execution | sf-release-execute |

## Detailed standards
Read the relevant reference files before implementing:
- [Architecture and clean code](references/architecture.md)
- [LWC, reuse, constants and naming](references/code-standards.md)
- [Logging, error handling and configuration](references/operations.md)
- [Testing and quality](references/testing.md)
- [Automation and integrations](references/automation-integration.md)
- [Deployment and release management](references/release-deployment.md)
