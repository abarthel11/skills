---
name: skill-name
description: "Describe the task this skill performs and the specific requests, contexts, or files that should trigger it."
---

# Skill Title

<!-- Replace all placeholders before using this skill. Delete sections that do not apply. -->

## Goal

Describe the expected outcome in one or two sentences.

## Inputs and prerequisites

- Identify the information or files required.
- Identify necessary tools, dependencies, and permissions.
- Ask only for missing information that materially affects the result.

## Workflow

1. Inspect the relevant inputs and confirm the scope.
2. Perform the task using the required tools and domain-specific guidance.
3. Handle errors or ambiguous cases without guessing important details.
4. Validate the result against the user's requirements.
5. Return the requested output and disclose relevant limitations.

## Resources

<!-- List only resources actually bundled with this skill. Keep paths relative. -->

- `scripts/`: reusable, executable helpers with documented arguments.
- `references/`: detailed domain guidance; state which requests need each file.
- `assets/`: templates or other resources used in the result.

## Quality checks

- Confirm the output addresses the user's request.
- Verify results or test bundled scripts when applicable.
- Preserve existing data and respect permissions.
- Report any incomplete work or assumptions.

## Examples

<!-- Add representative requests and their expected outcomes, including edge cases. -->

- Request: [Example user request]
  - Expected result: [What success looks like]
