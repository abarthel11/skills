---
name: sf-metadata
description: 'Create and review Salesforce source metadata, objects, fields, relationships, labels, custom settings, custom metadata types, layouts and permissions.'
---

# SF Metadata

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Inspect existing objects, schema, package ownership, references, API version and Metadata API type coverage. Research current Salesforce metadata reference and source-format requirements; use exact supported XML and paired files.
- Prefer native data model and configuration: Custom Metadata Types for deployable business rules and mappings; Custom Labels for translatable text; Custom Permissions for access; hierarchy Custom Settings for operational user/profile/org overrides such as automation bypass; custom objects for runtime operational state; Named/External Credentials for secrets.
- Use meaningful PascalCase underscore API names for new metadata (Integration_Config__mdt, External_Account_Id__c, Integration_Manager); respect naming constraints/namespace and existing patterns. Populate descriptions/help text and appropriate required/default settings. Do not rename existing API names casually.
- Review relationships, external IDs, uniqueness, scale, sharing, CRUD/FLS, dependencies, record types, layouts and permission sets. Grant least privilege; avoid mass profile changes and unintended broad permissions.
- Validate dependency closure, metadata support and XML with CLI/dry-run as appropriate. For settings records that are not deployable metadata, provide explicit safe initialization instructions with defaults disabled; never export org secrets. Document manual prerequisites, destructive risks and rollback.
