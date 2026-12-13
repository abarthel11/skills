# Skills

A version-controlled collection of reusable AI agent skills for ChatGPT, Codex, and other compatible tools.

Each skill is self-contained and describes a specific task, workflow, or domain. Store only the instructions and supporting resources necessary to reuse that skill.

## Structure

```text
skills/
├── README.md
├── .gitignore
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md
│       ├── scripts/       # optional
│       ├── references/    # optional
│       └── assets/        # optional
└── templates/
    ├── SKILL.md
    ├── scripts/
    ├── references/
    └── assets/
```

## Add a skill

1. Copy the [template](templates/) into a new folder under `skills/`.
2. Name the folder using lowercase letters, digits, and hyphens (for example, `review-apex-code`).
3. Replace the placeholders in `SKILL.md`, including its YAML frontmatter.
4. Include only relevant scripts, references, and assets; remove unused directories.
5. Test the skill against representative prompts and verify its outputs.
6. Commit the skill and its changes to this repository.

The `name` field identifies the skill. The `description` field explains what it does and the requests that should trigger it.

## Reuse a skill

Browse the [skill collection](skills/). Copy the complete skill folder into your compatible skill manager or provide its `SKILL.md` and referenced resources to an agent. Storing a skill here does not automatically install it into ChatGPT or Codex.

## Conventions

- Keep the main instructions short, actionable, and self-contained.
- Link to reference files relative to the skill folder; load them only when necessary.
- Include scripts for repeatable tasks and document how to run and verify them.
- Keep credentials, private customer data, API keys, and environment-specific secrets out of Git.
- Review untrusted instructions or scripts before using them; a skill never overrides the user's permissions or higher-priority instructions.

## Skill index

| Skill | Description |
| --- | --- |
| [readme-generator](skills/readme-generator/SKILL.md) | Generate, refresh, or audit repository READMEs from source code and configuration. |
| [brainstorm](skills/brainstorm/SKILL.md) | Research technical decisions using repository evidence, current docs, and community experience. |
| [skill-sync](skills/skill-sync/SKILL.md) | Compare, back up, import, and reconcile personal skill versions safely. |
| [docs](skills/docs/SKILL.md) | Scaffold, build, preview, and optionally publish static project documentation sites. |

### Salesforce development toolkit

Use [sf-development](skills/sf-development/SKILL.md) to coordinate specialist skills and shared engineering standards.

| Skill | Description |
| --- | --- |
| [sf-development](skills/sf-development/SKILL.md) | Coordinate Salesforce engineering standards and specialist workflows. |
| [sf-project](skills/sf-project/SKILL.md) | Initialize Salesforce DX projects and tooling. |
| [sf-fflib](skills/sf-fflib/SKILL.md) | Configure FFLib architecture, factories, facades and ApexMocks. |
| [sf-lwc](skills/sf-lwc/SKILL.md) | Build maintainable Lightning Web Components and utilities. |
| [sf-apex](skills/sf-apex/SKILL.md) | Develop clean, reusable and testable Apex. |
| [sf-metadata](skills/sf-metadata/SKILL.md) | Design and manage Salesforce metadata. |
| [sf-integration](skills/sf-integration/SKILL.md) | Design external integrations and reusable HTTP clients. |
| [sf-auth](skills/sf-auth/SKILL.md) | Manage OAuth, External Client Apps and credentials. |
| [sf-events](skills/sf-events/SKILL.md) | Design Platform Events, CDC and Pub/Sub integrations. |
| [sf-async](skills/sf-async/SKILL.md) | Build scalable asynchronous processing. |
| [sf-automation](skills/sf-automation/SKILL.md) | Coordinate automation and shared bypass policy. |
| [sf-flow](skills/sf-flow/SKILL.md) | Develop and validate Salesforce Flows. |
| [sf-data](skills/sf-data/SKILL.md) | Design data models, selectors and queries. |
| [sf-security](skills/sf-security/SKILL.md) | Review Salesforce application security. |
| [sf-testing](skills/sf-testing/SKILL.md) | Create unit, integration and Jest tests. |
| [sf-review](skills/sf-review/SKILL.md) | Review code, standards and technical debt. |
| [sf-performance](skills/sf-performance/SKILL.md) | Investigate Salesforce limits and performance. |
| [sf-devops](skills/sf-devops/SKILL.md) | Configure validation, CI/CD and deployments. |
| [sf-release-prep](skills/sf-release-prep/SKILL.md) | Assess upcoming seasonal release impacts and opportunities. |
| [sf-release-execute](skills/sf-release-execute/SKILL.md) | Execute approved compatible API and metadata upgrades. |

## Skill synchronization

The [Skill Sync](skills/skill-sync/SKILL.md) workflow uses a versioned [baseline](.skill-sync/state.json) to detect changes and conflicts. Start with a read-only status check. Never commit credentials or confidential skill content to this public repository, and never automatically propagate deletions.
