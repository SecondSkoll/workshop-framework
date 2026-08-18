---
name: canonical-sphinx-tooling
description: >-
  Plan, implement, diagnose, or review Canonical Sphinx Stack and Read the Docs
  tooling. Use for Sphinx adoption or upgrades, conf.py, extensions, navigation,
  documentation dependencies, builds, warnings, links, accessibility checks,
  CI, Read the Docs configuration, and Diataxis-aligned documentation navigation.
metadata:
  stack: canonical-sphinx-read-the-docs
  audience: documentation-tooling-agents
---
# Canonical Sphinx Tooling

Apply this skill only when the task involves documentation infrastructure. Retain the invoking agent's role, permissions, approved-file boundaries, package-manager policy, and output contract.

When tooling creates or changes source structure, navigation, indexes, or rendered user journeys, load and apply `diataxis-documentation`. Use it to organize documentation around Tutorials, How-to guides, Reference, and Explanation without confusing framework decisions with Sphinx implementation details.

## 1. Discover the actual toolchain

Locate and inspect relevant files before proposing or making changes:

- Documentation roots and `conf.py`
- `index.rst`, `index.md`, and navigation files
- `.readthedocs.yaml`
- `pyproject.toml`, documentation requirements, and lock files
- Makefiles, task definitions, and documentation scripts
- CI workflows that build or validate documentation
- Existing extensions, templates, static assets, redirects, and substitutions
- The current navigation and any Diataxis quadrant landing pages or indexes

Determine:

- Installed or pinned Canonical Sphinx Stack and Sphinx versions
- Supported Python versions
- Source formats such as reStructuredText and MyST Markdown
- Enabled extensions and their configuration
- Existing local and CI build entry points
- Read the Docs build environment and dependency installation path

Reproduce the reported failure or establish a baseline build when the invoking agent is allowed to execute commands. Distinguish pre-existing failures from introduced failures.

## 2. Use a stack-first decision order

Map each requirement to the first suitable option:

1. Canonical Sphinx Stack built-in behavior or supported configuration
2. Existing enabled Sphinx extension
3. Maintained extension compatible with the project's pinned versions
4. Small template or static-style override
5. Custom extension or JavaScript only when prior options cannot satisfy the requirement

Before choosing an option:

- Verify the installed version and Python constraints.
- Consult version-matched Canonical Sphinx Stack, Sphinx, extension, or Read the Docs documentation.
- Check migration notes for upgrades.
- Explain why a custom extension, template override, CSS, or JavaScript is necessary.

Do not rely on unversioned configuration recalled from memory.

## 3. Keep environments reproducible

- Preserve the repository's existing package manager and dependency strategy.
- Keep dependency declarations and lock files synchronized.
- Align local, CI, and Read the Docs dependency installation and build settings where practical.
- Avoid undeclared system packages and runtime network dependencies during a documentation build.
- Do not replace the project's build entry point unless the task requires it.
- Do not add a dependency when supported stack functionality is sufficient.

## 4. Configure Read the Docs deliberately

For `.readthedocs.yaml` changes:

- Verify the declared schema version and option names against current authoritative documentation.
- Confirm the documentation configuration path, Python version, build formats, package installation, and environment match the repository.
- Prefer reproducible installs from declared and locked dependencies.
- Keep configuration explicit and minimal.
- Treat pull-request builds as additional validation, not a substitute for local checks.
- Never trigger production publishing or alter external project administration unless explicitly authorized.

A successful local HTML build does not by itself prove Read the Docs compatibility. Report hosted-only checks separately.

## 5. Preserve accessible output

Preserve accessibility at the tooling layer:

- Prefer theme-supported semantic output over presentation-only customization.
- Verify generated navigation, landmarks, labels, and page structure after theme or template changes.
- Avoid template, CSS, or JavaScript overrides that introduce keyboard or screen-reader regressions.
- Run existing tooling-level accessibility checks and record required manual checks separately.

## 6. Preserve Diataxis-aligned navigation

When implementing documentation navigation or structural changes:

- Make quadrant labels and entry points visible where the documentation set needs them.
- Keep source trees, toctrees, menus, generated indexes, and redirects aligned with the chosen Diataxis information architecture.
- Preserve stable links when splitting or moving content between quadrants.
- Validate rendered navigation and representative cross-quadrant links, not only source markup.
- Do not introduce empty quadrant sections or restructure content solely because Sphinx can render a deeper hierarchy.

## 7. Validate from narrow to complete

Use project-provided commands first. Select checks relevant to the change:

1. Focused parser, configuration, or affected-page check
2. Clean HTML build with warnings treated as errors
3. Link checking for links, redirects, anchors, or navigation changes
4. Existing lint, spelling, or accessibility checks
5. Read the Docs configuration/schema validation
6. Inspection of representative generated pages, Diataxis quadrant navigation, cross-links, and assets for structural or theme changes

Treat introduced warnings as defects. Do not weaken warning-as-error, link, lint, spelling, or accessibility checks to obtain a pass. Suppress a warning only when it is demonstrably unavoidable, narrowly scoped, and documented.

Record:

- Exact command or check
- Environment and relevant versions
- PASS, FAIL, or NOT RUN
- Concise evidence and limitations

Never claim a check passed unless it ran successfully.

## 8. Diagnose failures systematically

Classify failures before changing configuration:

- Baseline versus introduced
- Source markup versus Sphinx configuration
- Dependency/version incompatibility
- Local versus CI versus Read the Docs environment
- Missing system package, credential, or external service
- Broken link, anchor, redirect, or navigation edge
- Theme, template, extension, or static-asset regression

If repository constraints conflict with the requested version or feature, do not force an incompatible upgrade. Report the constraint and smallest viable options.

If observed behavior disagrees with authoritative documentation, capture the exact versions, configuration, and reproducible evidence.

## 9. Keep changes focused

- Modify only documentation tooling and the minimum content structure needed to use or validate it.
- Add comments only for non-obvious compatibility constraints or workarounds.
- Do not broaden a tooling task into a content rewrite or an application change.

## 10. Report compatibility explicitly

For plans, implementations, and reviews, capture:

- Requirement-to-feature mapping
- Changed files and settings
- Stack, Sphinx, Python, extension, and Read the Docs constraints
- Migration or hosted-build implications
- Validation evidence
- Pre-existing failures and remaining manual or external checks

Use authoritative source links when they materially support a compatibility, migration, or configuration decision; do not pad reports with generic references.
