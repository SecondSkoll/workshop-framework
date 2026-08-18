---
name: documentation-quality
description: >-
  Assess, plan, write, or review technical documentation using Diataxis
  (diataxis.fr) and shared standards for factual accuracy, audience journeys,
  accessibility, evidence, validation, and minimal changes. Use for substantive
  documentation work; not for documentation-tool configuration alone.
metadata:
  audience: technical-documentation-agents
  workflow: diataxis-assess-plan-write-review
---
# Documentation Quality

Apply this skill to substantive documentation assessment, planning, writing, and review. Retain the invoking agent's role, file boundaries, output format, and verdict rules.

Load and apply `diataxis-documentation` with this skill. Diataxis determines each topic's reader need, page form, and documentation information architecture; the remaining sections set the evidence, accuracy, accessibility, and validation standards that every quadrant must meet.

## 1. Establish scope and audience

Identify only the audiences and user journeys relevant to the task. Common lenses are:

- Evaluator: understands purpose, suitability, limitations, and support status.
- New user: satisfies prerequisites, installs the product, and completes the primary workflow.
- Experienced user: finds configuration, advanced workflows, recovery guidance, and reference material.
- Maintainer: verifies that documentation reflects current behavior and can be kept current.

For each in-scope journey, determine its status:

- **Verified**: executed successfully in the relevant environment.
- **Documented only**: instructions exist and are statically consistent, but were not executed.
- **Partial**: some steps or evidence are missing or fail.
- **Missing**: the journey is not adequately documented.

Do not penalize a project for audiences or journeys outside its declared scope.

## 2. Use a source-of-truth hierarchy

Ground every factual claim in this order:

1. Current repository behavior, source, schemas, tests, and configuration.
2. Version-matched authoritative upstream documentation.
3. Clearly labeled inference when direct verification is impossible.

Never treat prose, examples, generated output, or an implementation summary as authoritative when they conflict with current behavior. Verify version-sensitive claims against the version actually declared by the project.

Distinguish:

- **Observed**: directly read or executed.
- **Supported**: established by authoritative source or configuration.
- **Inferred**: reasoned but not directly verified.
- **Unverified**: could not be checked; state why.

## 3. Evaluate Diataxis content and information architecture

For every in-scope documentation set, identify the primary reader need and intended Diataxis quadrant for each substantial page or section: **Tutorials**, **How-to guides**, **Reference**, or **Explanation**.

Evaluate both levels:

- **Topic level:** content is purpose-pure for its assigned quadrant, with only the task, facts, rationale, and guidance appropriate to that reader need.
- **Information-architecture level:** landing pages, navigation, labels, indexes, and cross-links let readers find the relevant quadrant and move intentionally between related content.

Record mixed-purpose pages, misplaced content, missing reader journeys, ambiguous labels, unnecessary duplication, and cross-quadrant dead ends as evidence-based findings. Do not require every quadrant when the project scope does not warrant it; identify the unmet reader need instead.

## 4. Evaluate documentation quality

### Accuracy

Check that commands, paths, API names, signatures, configuration keys, defaults, outputs, prerequisites, limitations, and links match current behavior.

### Completeness

For each relevant journey, look for:

- Purpose and expected outcome
- Prerequisites and installation
- Ordered steps for the primary workflow
- Verification or expected results
- Configuration and supported options
- Common failures, recovery, and troubleshooting
- Security-sensitive guidance and limitations
- Navigation to deeper or related material

Do not require every topic in every document. Place information where its audience is likely to seek it.

### Usability

Require task-oriented headings, defined terminology, ordered procedures, copyable examples, meaningful expected outcomes, and concise troubleshooting. Introduce concepts before use and avoid contradictions or needless duplication.

### Accessibility

Prefer semantic structure and text-first explanations:

- Logical heading hierarchy
- Descriptive link text and labels
- Meaningful alternative text for informative images
- Tables with understandable headers and simple structure
- No reliance solely on color, visual position, screenshots, hover, or pointer input
- Code blocks identified and explained in surrounding text
- Plain language and expanded abbreviations where needed

Do not claim accessibility compliance from informal inspection alone. Record automated and manual checks separately.

## 5. Make minimal, grounded changes

- Preserve accurate content, useful examples, established voice, and working navigation.
- Change only what is inaccurate, missing, unsafe, inaccessible, or required by the task.
- Avoid broad rewrites, framework migrations, or stylistic churn without an evidence-based need.
- Keep terminology, commands, paths, and configuration names consistent across affected documents.
- For created, split, moved, or substantially rewritten content, state its Diataxis quadrant and intended navigation location. Preserve inbound links or plan redirects where relevant.
- Never invent features, outputs, support guarantees, prerequisites, or validation results.
- Never include real credentials, tokens, private URLs, or sensitive data in examples.

## 6. Select validation by change type

| Change | Minimum useful validation |
|--------|---------------------------|
| Prose or terminology | Compare against source/configuration; inspect rendered structure when available |
| Local links or navigation | Resolve target paths and anchors; build navigation when tooling exists |
| External links | Check authoritative target and version relevance when network access is permitted |
| Commands or procedures | Execute the shortest safe representative path, or label as documented-only |
| Configuration reference | Compare names, types, defaults, and examples with schema/source |
| Code examples | Run or compile where practical; otherwise perform static consistency checks |
| Images or UI instructions | Check alternatives and ensure instructions do not depend only on visual cues |
| Generated documentation content | Inspect representative rendered content; use a tooling skill for builds and warning handling |
| Diataxis content or navigation | Confirm the assigned quadrant matches reader need; inspect visible quadrant labels, navigation, and cross-quadrant links |

Use project-provided checks first. Do not run destructive, publishing, deployment, costly, or credential-requiring operations merely to validate documentation. State constraints precisely.

## 7. Record evidence efficiently

For every consequential defect, record:

- Exact file and line, heading, or section
- Conflicting or missing behavior
- Authoritative source or command result
- Affected audience and user consequence

Consolidate repeated symptoms under one root-cause finding. Do not report personal style preferences as defects.

## 8. Prioritize findings

- **Critical**: unsafe guidance, data loss, credential exposure, or a primary workflow unusable for most users.
- **High**: materially false or missing guidance blocks a primary journey.
- **Medium**: ambiguity, incompleteness, inconsistency, or missing validation is likely to cause failure or substantial confusion.
- **Low**: localized clarity, formatting, or discoverability issue with a practical workaround.

Prioritize by user impact, frequency, risk, and effort. Recommendations must name the file and section-level action plus an observable acceptance check.

## 9. Avoid these anti-patterns

- Restating documents instead of assessing or improving them
- Claiming a workflow works because its command looks plausible
- Treating all missing topics as equally important
- Rewriting correct sections for tone alone
- Adding examples that are not validated or version-aligned
- Hiding uncertainty or baseline failures
- Duplicating a finding across quality, completeness, and accessibility sections
- Mixing tutorial, how-to, reference, and explanation purposes without a deliberate split or clear boundary
- Treating documentation navigation as separate from documentation quality
- Expanding scope to application changes or tooling migrations without explicit approval
