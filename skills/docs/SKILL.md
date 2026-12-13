---
name: docs
description: Set up, extend, or publish a project's static web documentation. Use when asked to scaffold docs/, add a documentation website, document a new or existing repository, run documentation dev/build/preview commands, or configure docs hosting such as GitHub Pages. Defaults to VitePress for greenfield projects; preserves existing documentation frameworks and project conventions.
---

# Docs

Create a maintainable documentation site grounded in the actual project. Default to Markdown-first VitePress, not a custom web app. Treat local preview, static build, and public deployment as separate operations.

## 1. Inspect and choose

- Resolve the target repository/workspace from the request and available context or connected GitHub tools. Ask only if ambiguous or inaccessible. Read repository instructions, manifests, lockfiles, workspaces, CI, README, existing docs and relevant source. Never expose secrets or private content to external searches.
- Preserve an existing docs framework and content. For new docs prefer `docs/`; use an existing monorepo convention (e.g. `apps/docs/`) when it fits. VitePress is the default for lightweight Markdown, navigation, search and static output. Consider Astro Starlight for an Astro-centered, content-heavy site, or Docusaurus for React/MDX ecosystems with explicit versioned docs requirements. Explain any departure.
- Verify current official framework docs, stable package release/dist-tag, supported Node/runtime versions and installation commands at invocation. Prefer stable releases over alpha/beta/next, respect existing version constraints, and pin reproducibly through the project lockfile. Do not invent current versions. For unusual requirements, compare alternatives briefly before choosing.

## 2. Scaffold safely

- Add only missing files; merge existing navigation, scripts, config and ignore rules rather than replacing them. Keep unrelated code unchanged. If migration or destructive changes are required, explain and ask first.
- For VitePress, adapt [the example config](assets/vitepress/config.mts) to the project's real name, pages and hosting base. Build a useful homepage (`index.md`), getting-started guide and topic pages grounded in source, such as configuration, architecture, usage, API or deployment when relevant. Link actual pages; omit unsupported features and mark unknowns. Avoid demo filler, invented commands, secrets, internal-only URLs, customer data and unapproved private implementation details. Use accessible headings, code fences and local search.
- Set up package manager and runtime based on existing manifests, lockfiles, CI and workspace structure. For a root JavaScript project, add VitePress as a dev dependency and merge root scripts `docs:dev`, `docs:build`, `docs:preview` with commands `vitepress dev docs`, `vitepress build docs`, `vitepress preview docs` (replace path if needed). For a workspace docs package, add the dependency and `dev`, `build`, `preview` scripts in that package using `vitepress dev .`, `vitepress build .`, `vitepress preview .`; add root aliases only when helpful and compatible. For non-JavaScript projects with no root manifest, use an isolated private docs package with its own lockfile and explain commands from that directory. Do not introduce a second package manager in an existing JS workspace. Use the package manager's normal install command and preserve lockfile integrity; never hand-invent a lockfile.
- Ignore `.vitepress/cache/` and `.vitepress/dist/` at the appropriate paths plus relevant dependency directories. Do not commit generated output. Add a brief README section with the actual installation and docs commands, output location, and publishing instructions. Keep existing README content.

## 3. Verify

- Inspect paths, navigation links, package scripts, asset references, config, and documentation accuracy against the repository. Install dependencies with the established manager where tools/network allow, then run the real production docs build. Run the preview or dev server and smoke-test the site when possible; stop processes afterward. Do not disable dead-link checks simply to pass builds.
- For VitePress the usual output is `<docs-root>/.vitepress/dist/`. Report exact build results and any missing permissions, dependencies, inaccessible network or untested steps. If working through GitHub API only, do not claim local builds or installations; provide exact commands or use an authorized CI check, and avoid pushing an unresolved lockfile.

## 4. Host publicly only on request

- A local server is not public hosting. Default to local docs + static output, ready to deploy. If the user explicitly requests public publishing, confirm the intended host, source branch, visibility and what may be exposed. Never change a repository's visibility or publish private material as a side effect of scaffolding. Private source repositories can still have publicly served docs; review content before deployment.
- For GitHub repositories, prefer GitHub Pages with a dedicated GitHub Actions workflow where supported. Consult current official VitePress deployment and GitHub Pages custom workflow docs before writing it. Respect existing workflows and package manager, install from the lockfile, run docs build, upload only the static output, and deploy using the Pages environment and minimal permissions (read contents for build; Pages write and OIDC ID token write for deployment). Prefer manual first deployment or an approved default-branch trigger; PR builds should not publish. Verify action versions and runner/runtime constraints from official docs. Set the VitePress base to the actual URL path (usually `/REPOSITORY/` for a GitHub project site, `/` for a root or custom-domain site); validate links with this base. Do not put credentials in config, URLs or docs. If Pages settings, plan limitations or approval prevent deployment, give precise steps. Only report a live URL as published after successful deployment is verified.
- For other hosts, provide the same static artifact and adapt build/base settings to the host; no hosting account or infrastructure changes without an explicit request.

## 5. Report

Summarize the framework and why, files added/changed, copy-paste commands to develop/build/preview, output path, build/check results and whether hosting is configured, pending or live. Link official sources consulted. Identify assumptions, scope limits and anything the user still needs to do.
