---
name: diataxis-documentation
description: >-
  Plan, write, assess, review, or reorganize technical documentation with the
  Diataxis framework (diataxis.fr). Use to classify content as tutorials,
  how-to guides, reference, or explanation; keep each topic purpose-pure; and
  organize navigation and documentation trees around the four quadrants.
metadata:
  framework: diataxis
  source: https://diataxis.fr/
  audience: technical-documentation-agents
---
# Diataxis Documentation

Apply this skill to all substantive documentation planning, writing, assessment, review, and documentation-information-architecture work. Retain the invoking agent's role, approved file boundaries, validation rules, and output contract.

## 1. Classify the reader need before changing content

Assign every substantial document, section, or proposed topic to one primary Diataxis quadrant. Do not use the document format, its filename, or the writer's preferred style as a substitute for reader need.

| Quadrant | Reader need | Form | Primary test |
|----------|-------------|------|--------------|
| Tutorial | Learning through a guided experience | Lesson | Can a beginner achieve a meaningful, defined outcome by following it? |
| How-to guide | Accomplishing a specific real-world task | Recipe | Can a reader who knows the basics solve this task efficiently? |
| Reference | Looking up exact facts | Accurate description | Can a reader find complete, precise, version-aligned facts without interpretation? |
| Explanation | Understanding context, concepts, or trade-offs | Discussion | Does it explain why and connect concepts without becoming a procedure? |

If a topic serves more than one primary need, split it into linked pages or clearly separated sections only when the repository's established structure makes that appropriate. Do not force every short page into four documents.

## 2. Write purpose-pure documentation

### Tutorials — learning-oriented lessons

- Target a defined beginner or learner starting point and a meaningful end state.
- Use a safe, supported, end-to-end path with explicit ordered steps and expected results.
- Explain only the concepts needed at the moment they are needed; avoid exhaustive option coverage and production edge cases.
- Keep the learner on rails. Link to how-to guides for variants, reference for details, and explanation for deeper context.

### How-to guides — goal-oriented recipes

- Start from a specific task or problem and state prerequisites concisely.
- Provide the shortest safe sequence that solves it, with choices only where they affect the outcome.
- Include verification, recovery, and troubleshooting only when they help complete the stated task.
- Do not teach fundamentals or enumerate the whole interface; link to a tutorial or reference instead.

### Reference — information-oriented description

- Describe the system accurately, completely within its scope, and in a stable, predictable structure that mirrors the product.
- State names, syntax, types, defaults, valid values, behavior, constraints, errors, and version-specific differences from verified sources.
- Use neutral, concise language. Examples may illustrate facts but must not become a guided workflow.
- Do not include persuasion, broad rationale, or a task narrative; link to explanations and how-to guides.

### Explanation — understanding-oriented discussion

- Explain background, relationships, design choices, alternatives, consequences, and limitations.
- Answer “why?” and “what does this mean?” rather than directing the reader through a task.
- Clearly separate facts from interpretation and link to reference for normative details.
- Do not turn an explanation into an ordered procedure or a complete reference catalogue.

## 3. Organize information architecture by quadrant

- Make the four quadrants visible in the documentation landing page, navigation, indexes, and cross-links when the documentation set is large enough to need them.
- Use clear reader-need labels such as **Tutorials**, **How-to guides**, **Reference**, and **Explanation**. Do not hide a quadrant behind ambiguous collections such as “Guides” unless its purpose is explicit and consistently subdivided.
- Place a topic in the quadrant matching its primary reader intent, not merely the implementation subsystem or authoring history.
- Keep product or subsystem navigation inside each quadrant where it improves findability; do not create duplicate competing trees.
- Provide intentional cross-links between related quadrants: tutorial → next practical how-to/reference; how-to → prerequisite tutorial/reference; reference → relevant how-to/explanation; explanation → reference and applicable tasks.
- When a full restructuring is not in scope, avoid opportunistic navigation churn. Record the structural gap, propose the smallest viable migration, and preserve working links with redirects when the tooling supports them.

## 4. Assess and review with Diataxis evidence

For each in-scope content set, record:

- The intended audience, reader goal, and assigned quadrant.
- Mixed-purpose content, missing quadrant coverage, ambiguous labels, duplicate content, dead ends, or navigation that impedes a reader journey.
- Evidence for the classification and impact on the affected reader journey.
- A specific remedy: retain, split, move, relabel, link, create, or retire content.

Treat a material quadrant mismatch or navigation barrier as a quality finding. Severity follows user impact: a broken primary task or false reference is high; a discoverability or conceptual gap that has a practical workaround is normally medium or low.

Do not penalize intentionally out-of-scope quadrants. A small project may correctly have only a tutorial and concise reference; state the scope and missing reader needs rather than demanding artificial pages.

## 5. Plan, implement, and validate deliberately

- Include the intended quadrant and information-architecture location for every created, split, moved, or substantially rewritten page.
- Preserve facts, links, anchors, and working navigation while reorganizing. Plan redirects or inbound-link updates before moving published content.
- Validate page-level purpose purity, local navigation, cross-quadrant links, heading structure, and any generated table of contents or sidebar.
- Base factual content on repository behavior and version-matched authoritative sources. Diataxis governs reader need and structure; it does not lower accuracy, accessibility, security, or validation standards.
- Cite [Diataxis](https://diataxis.fr/) in plans, assessments, or reports only when the framework materially informs a classification or structural recommendation; do not add framework references to end-user documentation by default.

## 6. Avoid these anti-patterns

- Calling every procedural page a “guide” without identifying whether it teaches or solves a task.
- Combining a beginner lesson, operational recipe, API catalogue, and rationale on one page without clear separation.
- Filing pages solely by product component while obscuring the reader need.
- Duplicating reference details in tutorials or how-to guides instead of linking to the canonical reference.
- Reorganizing a small, coherent documentation set into four empty top-level sections.
- Treating Diataxis as a style guide or using it to justify unneeded rewrites.