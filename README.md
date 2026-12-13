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

## Skill synchronization

The [Skill Sync](skills/skill-sync/SKILL.md) workflow uses a versioned [baseline](.skill-sync/state.json) to detect changes and conflicts. Start with a read-only status check. Never commit credentials or confidential skill content to this public repository, and never automatically propagate deletions.
