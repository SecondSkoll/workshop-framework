---
name: diataxis-reference
description: >-
  Write, generate, rewrite, assess, or review information-oriented technical
  reference using the Diataxis framework. Use for APIs, CLIs, configuration,
  schemas, functions, classes, protocols, errors, and other exact descriptions
  that must be authoritative, complete within scope, neutral, and easy to consult;
  not for lessons, task recipes, or design rationale.
metadata:
  framework: diataxis
  quadrant: reference
  source: https://diataxis.fr/reference/
---
# Diataxis Reference

Create an **information-oriented technical description** that gives readers truth and certainty while they work. Reference is consulted, not read as a lesson or narrative.

Retain the invoking agent's scope, source-of-truth hierarchy, file boundaries, validation requirements, and output contract.

## 1. Confirm that reference is the right form

Use this skill when the reader needs to look up exact facts about machinery such as:

- APIs, classes, functions, methods, and types;
- commands, subcommands, flags, arguments, and exit statuses;
- configuration keys, schemas, environment variables, and defaults;
- protocols, resources, fields, events, errors, limits, and compatibility.

Reference answers “What is this, and exactly how does it behave?” It does not lead a learning journey, solve one user project, or discuss why the system was designed this way.

Define a precise scope and authoritative source before writing. If implementation, schema, tests, generated metadata, and existing prose disagree, investigate rather than silently choosing the prose.

## 2. Model the machinery faithfully

Structure the documentation so readers can map it to the product:

- preserve canonical names and hierarchy;
- group entities by stable product concepts;
- use one predictable entry pattern for equivalent entities;
- expose relationships, inheritance, precedence, and lifecycle where factual;
- identify version, platform, feature-state, and compatibility boundaries.

Do not mirror incidental source-file layout when it would obscure the product's logical structure. Do not reorganize facts around a task narrative.

## 3. Use a complete entry contract

For each applicable entity, document consistently:

- canonical name and concise purpose;
- syntax, signature, or declaration;
- parameters, arguments, fields, or options;
- types, units, formats, valid values, and constraints;
- required/optional status and defaults;
- return value, output, state change, or side effect;
- errors, exceptions, exit codes, and failure conditions;
- permissions, security implications, limits, and warnings;
- availability, version changes, deprecations, and compatibility;
- short examples that illustrate the described facts.

Use only fields relevant to the reference domain. Completeness means complete within the declared scope, not filling a template with invented or empty details.

## 4. Write neutral technical description

- State facts directly, precisely, and succinctly.
- Use consistent terminology and sentence patterns.
- Distinguish normative requirements (“must”), recommendations (“should”), and possibilities (“can”) accurately.
- Quantify limits and behavior instead of using vague terms such as “large,” “fast,” or “usually.”
- State uncertainty or implementation dependence explicitly.
- Put warnings beside the fact that creates the risk.
- Use tables and definition lists when they improve scanning, but do not hide complex behavior in oversized tables.

Examples should clarify syntax, shape, or behavior. Keep them short and self-contained; do not turn them into a multi-step tutorial or recipe.

## 5. Express reference qualities

The finished reference should be:

- **Authoritative:** every claim is grounded in current, version-matched sources.
- **Accurate:** names, types, defaults, constraints, and behavior match the machinery.
- **Complete within scope:** no consequential member or property is silently omitted.
- **Neutral:** description is free from persuasion, opinion, and unexplained interpretation.
- **Consistent:** equivalent things use the same organization, vocabulary, and level of detail.
- **Predictable:** readers can anticipate where a fact will appear.
- **Scannable:** exact information is easy to locate and compare.
- **Austere:** prose serves precision rather than narrative flourish.

## 6. Avoid quadrant drift

Remove or relocate:

- end-to-end lessons and assumed learner journeys;
- task recipes organized around a user's project;
- broad rationale, history, analogies, opinions, and trade-off discussions;
- marketing claims and unsupported qualitative judgements;
- examples that introduce many unrelated concepts;
- duplicated facts that should have one canonical entry.

A brief usage note is acceptable when needed to describe correct operation. Link to a how-to guide for a complete task, a tutorial for learning, or explanation for rationale.

When reviewing mixed content, preserve canonical technical facts, move substantial lessons, recipes, or rationale to their proper quadrants, and replace them with purposeful links. Do not fragment a brief note that is necessary to describe correct behavior or safe operation.

## 7. Validate systematically

Compare every consequential fact against current source, schemas, tests, generated metadata, or version-matched authoritative documentation. Check:

- inventory completeness;
- spelling and casing of identifiers;
- signatures, types, required fields, and defaults;
- allowed values, precedence, side effects, and lifecycle;
- errors, limits, permissions, and compatibility;
- examples against parsers, compilers, or safe representative execution;
- anchors, indexes, navigation, and cross-links;
- consistency across equivalent entries.

Generated reference is not automatically sufficient or correct. Inspect generation inputs and representative rendered entries, and supplement facts the generator cannot infer. Clearly mark facts that could not be verified.

## 8. Review existing reference

When asked to assess or review, report each consequential issue with the exact entry or section, source-of-truth evidence, reader impact, and a specific remedy. Check inventory coverage, accuracy, source authority, version alignment, entry consistency, findability, examples, and quadrant drift. Recommend **retain**, **correct**, **generate**, **move**, **split**, **link**, or **remove**, and explicitly identify unverifiable claims and missing members.