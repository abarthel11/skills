---
name: sf-auth
description: 'Design and configure Salesforce integration authentication, OAuth, External Client Apps, Named and External Credentials, permissions and secure token handling.'
---

# SF Auth

## Shared engineering contract

- Inspect the target repository, project instructions, package directories, installed frameworks, API versions and target org capabilities. Verify current official Salesforce documentation and upstream FFLib/Nebula Logger docs when relevant; respect the project's compatibility and do not blindly upgrade. Use Brainstorm for material architectural choices.
- Prioritize maintainability and reuse: search existing domain-specific utilities/services/selectors first, then appropriate general utilities; extend rather than duplicate. Prefer domain-specific modules for new reusable logic. Keep LWC main JS thin, component-only logic in helper.js, shared logic in API module LWCs. Keep Apex clean, focused, bulk-safe and FFLib-oriented; avoid magic strings, numbers and other values: reusable fixed values in XyzCons, class-local fixed values declared at the top, configurable values in appropriate metadata and UI messages in Custom Labels. Never store secrets in constants or source.
- Prefer FFLib Apex Common + ApexMocks and Nebula Logger. Use the installed compatible versions; do not introduce dependencies or migrate architecture silently. Use explicit security/data access choices, least privilege, meaningful errors and no sensitive logs.
- Write unit tests by default with isolated dependencies (ApexMocks for Apex; Jest for LWC). Selectors and trigger handlers use integration tests; trigger handler happy path via actual DML is mandatory, with relevant bulk/negative/bypass cases. Every Apex test has at least one meaningful Assert.xxx assertion (ApexMocks verification supplements it).
- Refactor debt within the changed scope safely; report unrelated debt separately. Preserve existing conventions and files; avoid destructive edits, unauthorized installs, live org changes, production deployment or public disclosure. Explicitly identify target org; validate in authorized environment, document failed/unavailable checks and rollback. Never pretend a test or deployment ran.
- Load relevant detailed standards from sf-development/references if accessible: resolve the installed skill by exact frontmatter name or sibling GitHub skill folder, not a hardcoded storage ID. If unavailable, use this contract and the specialist instructions; do not block or invent missing content.

- Determine inbound vs outbound, user-delegated vs machine-to-machine, provider supported grants, org/edition and integration-user constraints. Read current Salesforce authentication and provider docs; avoid deprecated flows.
- Outbound: prefer modern Named Credential endpoint and External Credential authentication, per-user or named principal according to need; grant principal access via least-privilege permission sets. Verify package/metadata support and provisioning steps for encrypted tokens/secrets that cannot be deployed.
- Inbound: prefer External Client Apps for new OAuth clients (new Connected App creation restricted beginning Spring 26); preserve existing supported Connected Apps, plan migration explicitly. Choose supported flow based on trust model; avoid broad scopes, passwords or hardcoded tokens. Verify tenant URLs, OAuth policies, integration user access, rotation/revocation.
- Never solicit raw credentials in chat, log tokens, commit secrets, place them in Custom Metadata or expose them to client JS. Use approved secure auth/config surfaces and placeholders. Separate metadata generation from live credential provisioning and authorization.
- Validate permissions, success/failure/expiration/rotation behavior in authorized sandbox, document exact setup and revocation steps. No changes to live auth policies without approval.
- Sources: https://developer.salesforce.com/docs/platform/named-credentials/guide/get-started.html and https://developer.salesforce.com/docs/platform/api-rest/guide/intro-oauth-and-connected-apps.html .
