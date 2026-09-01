---
name: diataxis-how-to-guides
description: >-
  Write, rewrite, assess, or review goal-oriented how-to guides using the Diataxis
  framework. Use when a competent reader needs an adaptable, executable solution
  to a specific real-world task or problem, with concise prerequisites, logical
  actions, verification, and relevant recovery. Applies to configuration,
  deployment, migration, troubleshooting, operations, and runbooks; not lessons
  or API catalogues.
metadata:
  framework: diataxis
  quadrant: how-to
  source: https://diataxis.fr/how-to-guides/
---
# Diataxis How-to Guides

Create **goal-oriented directions** that help an already-competent reader accomplish a specific real-world task correctly and safely.

Retain the invoking agent's scope, factual-accuracy rules, file boundaries, validation requirements, and output contract.

## 1. Confirm that a how-to guide is the right form

Use this skill when the reader:

- has a concrete goal or problem;
- knows the relevant fundamentals;
- is working rather than studying;
- needs an executable approach that can be adapted to their situation.

Define the guide by the reader's project, not by a feature or interface. “How to rotate production credentials” addresses a human need; “Using the credential button” merely describes machinery.

Do not use a how-to guide to teach a beginner from first principles, catalogue an interface, or explore why a design exists. Route those needs to tutorials, reference, or explanation.

## 2. Frame one practical outcome

Before drafting, determine internally (and report only when the output contract requires it):

1. **Goal:** what result does the reader need?
2. **Situation:** under what conditions does this approach apply?
3. **Assumed competence:** what knowledge is not taught here?
4. **Prerequisites:** what state, access, inputs, or tools are required?
5. **Completion test:** how does the reader know the task succeeded?

Title the page precisely as **How to _verb_ _object/context_**. Avoid noun-only or ambiguous gerund titles.

Start with “This guide shows you how to…” and a concise applicability statement. Do not add a broad conceptual introduction.

## 3. Provide an executable, logical route

- Organize instructions around the reader's activity and thinking, even when the task crosses multiple tools or components.
- Put actions in the order that produces smooth progress and minimizes context switching.
- Use direct imperatives for required actions.
- Use conditional imperatives for meaningful variants: “If you use an external identity provider, configure…”.
- Explain choices only enough for the reader to select the correct branch.
- Include commands, values, paths, and examples at the point of use.
- State consequential side effects, risks, and irreversible operations before the relevant action.
- Finish with an observable verification of the stated goal.

A real-world solution may fork, overlap, or require judgement. Do not force it into artificial linearity. Keep branches purposeful and bounded.

## 4. Optimize for practical flow

Practical usability matters more than completeness:

- begin and end at meaningful points in an existing workflow;
- omit basic operations a competent reader can reasonably infer;
- keep prerequisites concise and link to foundational tutorials;
- avoid making the reader hold unresolved information across many steps;
- group related work to reduce tool and context switching;
- include troubleshooting or rollback only when it helps complete or safely recover from this task;
- link to reference for exhaustive parameters, defaults, and option lists.

The guide need not construct an entire learning environment. It should join cleanly to the reader's own work.

## 5. Express how-to qualities

The finished guide should be:

- **Goal-focused:** every section contributes to one practical outcome.
- **User-centered:** the reader's problem determines scope and order, not the product's component tree.
- **Executable:** directions name concrete actions and necessary decisions.
- **Adaptable:** relevant conditions help competent readers apply the approach to realistic variants.
- **Concise:** teaching, broad discussion, and exhaustive facts do not interrupt action.
- **Flowing:** the sequence anticipates what the reader needs next.
- **Safe:** prerequisites, warnings, verification, and recovery are proportionate to risk.

## 6. Avoid quadrant drift

Remove or relocate:

- foundational teaching and hand-held learning exercises;
- long explanations of history, architecture, rationale, or trade-offs;
- exhaustive lists of commands, options, fields, or API members;
- feature-led tours without a real user goal;
- unrelated “helpful” tasks added for completeness;
- mechanical procedures disconnected from a meaningful real-world goal.

Use links rather than embedding another quadrant. Keep only the facts and rationale needed to make the current decision or action safe.

When reviewing mixed content, identify its dominant reader goal. Preserve the executable task, move substantial teaching, catalogue, or conceptual material to its proper quadrant, and replace it with purposeful links. Keep only supporting context required to act safely.

## 7. Validate against the task

Execute the shortest safe representative route when practical. Confirm:

- the title and introduction identify the exact task;
- assumptions and prerequisites are accurate;
- actions work in the stated environment and logical order;
- conditional branches have clear triggers and rejoin points;
- warnings precede risks;
- the completion check proves the intended outcome, not merely that a command ran;
- rollback or recovery works where failure has meaningful consequences;
- links provide deeper learning, facts, and rationale without blocking the task.

If variants cannot all be executed, distinguish tested paths from statically reviewed or unverified paths.

## 8. Review an existing how-to guide

When asked to assess or review, report each consequential issue with the exact section, evidence, task impact, and a specific remedy. Check goal specificity, assumed competence, sequence and branching, practical flow, risk placement, verification, recovery, and quadrant drift. Recommend **retain**, **rewrite**, **move**, **split**, **link**, or **remove**, and identify which paths were executed versus statically inspected.