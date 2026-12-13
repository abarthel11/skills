---
name: sf-testing
description: 'Generate, improve and review Salesforce Apex unit tests, selector/trigger integration tests, FFLib ApexMocks, Jest, Flow tests, test data factories and callout mocks.'
---

# SF Testing

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Classify tests: unit by default for Apex services, controllers, domains, utils, validators, mapping, orchestration and jobs; selectors integration against real Salesforce test records; trigger handlers integration via real DML (happy path minimum; bulk/negative/bypass where applicable). LWC and utility modules use Jest; Flow uses supported Flow tests/integration.
- Use FFLib ApexMocks with Application factories or constructor injection; stub dependencies and selector type metadata before setMock, verify relevant interactions and assert returned/state behavior. Use HttpCalloutMock for actual HTTP transport boundaries. Do not mutate production architecture merely for coverage; avoid SeeAllData and external/network dependence.
- Every Apex test contains at least one meaningful Assert.xxx (areEqual, isTrue, isNull, fail etc.) proving expected outcome, including expected exception path. ApexMocks verify does not replace Assert. Use Arrange/Act/Assert, deterministic fixtures and semantic method names; avoid vacuous assertions.
- Prefer existing domain-specific test data factories/mocks, then general ones; add build vs insert methods as appropriate. Test positive, negative, edge, restricted access and bulk cases. Use Test.startTest/stopTest for limit/async boundary only where appropriate.
- For Jest test observed DOM, events, errors/loading and public behavior; mock wire/Apex, flush promises, clean DOM and mocks. Test pure helper and utility functions directly.
- Run relevant tests, report exact command, failures, coverage and unavailable org/tooling. Salesforce baseline coverage is not the goal; proposed 90% internal target is advisory unless project policy says so. Preserve tests and improve meaningful behavior coverage.
- Sources: https://developer.salesforce.com/docs/platform/apex-dev/references/apex-dev/apex-testing-best-practices.html and https://github.com/apex-enterprise-patterns/fflib-apex-mocks .
