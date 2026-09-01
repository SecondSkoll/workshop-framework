---
name: diataxis-explanation
description: >-
  Write, rewrite, assess, or review understanding-oriented explanation using the
  Diataxis framework. Use for conceptual guides, background, architecture,
  design rationale, relationships, history, alternatives, trade-offs, limitations,
  and bounded discussions that answer why or help readers form a mental model.
metadata:
  framework: diataxis
  quadrant: explanation
  source: https://diataxis.fr/explanation/
---
# Diataxis Explanation

Create an **understanding-oriented discussion** that deepens and broadens the reader's mental model. Explanation supports reflection; it is not the place to direct immediate work or catalogue machinery.

Retain the invoking agent's scope, factual-accuracy rules, file boundaries, validation requirements, and output contract.

## 1. Confirm that explanation is the right form

Use this skill when the reader asks:

- Why does this exist or behave this way?
- How do these concepts relate?
- What is the larger context or mental model?
- Which alternatives and trade-offs shaped the design?
- What consequences, limitations, or implications follow?

Explanation is appropriate for architecture, concepts, background, rationale, history, comparisons, and design discussion. It can influence later practice, but it does not guide a live task.

If the primary need is to learn by doing, complete a task, or look up exact facts, use a tutorial, how-to guide, or reference instead.

## 2. Bound the topic with a real question

Explanation is naturally open-ended. Before drafting, determine internally (and report only when the output contract requires it):

1. **Central question:** preferably a specific “why,” “how does this relate,” or “what does this mean” question.
2. **Reader context:** what experience or concepts can be assumed?
3. **Mental-model change:** what should become clearer after reading?
4. **Boundary:** which adjacent questions belong elsewhere?
5. **Evidence:** which repository sources or authoritative materials support factual claims?

As a heuristic, choose a title that can naturally follow “About…”, “Understanding…”, or “Why…”. Other titles are valid when they clearly signal conceptual scope. Avoid titles that promise an executable task or merely name an API entry without conceptual scope.

## 3. Build a coherent discussion

A useful structure is:

- establish the question and why it matters;
- introduce the central concept or model;
- connect it to familiar or adjacent concepts;
- explain causes, constraints, and relationships;
- examine alternatives, counterexamples, or edge conditions;
- draw consequences and limitations;
- summarize the resulting mental model and link to practical or normative material.

Organize by reasoning, not by chronological steps or product inventory. Use headings that advance the discussion.

## 4. Write for reflection and understanding

- Make implicit relationships explicit.
- Provide background, historical context, design constraints, and implications where they illuminate the question.
- Use concrete examples and analogies to clarify abstractions, then state where the analogy stops applying.
- Compare alternatives using explicit criteria and consequences.
- Distinguish verified fact, interpretation, convention, and opinion.
- Attribute design rationale when evidence exists; do not invent authorial intent.
- Define important terms and use them consistently.
- Allow nuance and multiple perspectives without abandoning a clear through-line.

Explanation may offer justified judgements. Present the reasoning and acknowledge relevant alternatives rather than disguising opinion as fact.

## 5. Express explanation qualities

The finished explanation should be:

- **Illuminating:** it reveals relationships, causes, and implications that were not obvious.
- **Connected:** it places the subject in a wider conceptual web.
- **Contextual:** it explains the forces, history, or constraints that make the topic meaningful.
- **Discursive:** ideas unfold through a coherent argument rather than a list of facts.
- **Balanced:** important alternatives, perspectives, and trade-offs receive fair treatment.
- **Honest:** facts, inference, uncertainty, and opinion remain distinguishable.
- **Bounded:** the discussion answers a defined question without absorbing every adjacent topic.
- **Reflective:** it helps the reader think differently, not merely act immediately.

## 6. Avoid quadrant drift

Remove or relocate:

- numbered procedures intended to be followed during work;
- beginner exercises whose value lies in performing them;
- exhaustive lists of parameters, fields, defaults, and errors;
- operational troubleshooting disguised as conceptual discussion;
- unsupported speculation about intent or history;
- encyclopedic tangents that do not advance the central question.

Small examples, factual summaries, or references to actions are acceptable when they support understanding. Link to tutorials for learning experiences, how-to guides for tasks, and reference for normative detail.

When reviewing mixed content, preserve the central conceptual discussion, move substantial lessons, procedures, or catalogues to their proper quadrants, and replace them with purposeful links. Keep examples only when they advance the mental model.

## 7. Validate reasoning and boundaries

Review the explanation for:

- a clear central question and useful reader context;
- factual claims grounded in current, version-matched evidence;
- sound causal reasoning without correlation/causation errors;
- analogies whose limits are explicit;
- fair comparisons using consistent criteria;
- relevant alternatives, consequences, and limitations;
- a coherent progression with no procedural or catalogue takeover;
- links to canonical reference and applicable practical guidance;
- conclusions no stronger than the evidence supports.

Explanation quality cannot be established by command execution alone. Combine source verification with review by a knowledgeable reader who can challenge the mental model, assumptions, and omitted perspectives.

## 8. Review an existing explanation

When asked to assess or review, report each consequential issue with the exact section, evidence, effect on understanding, and a specific remedy. Check the central question, reasoning, factual support, conceptual connections, balance, analogy limits, boundaries, omitted perspectives, and quadrant drift. Recommend **retain**, **rewrite**, **move**, **split**, **link**, or **remove**, and explicitly flag unsupported rationale, speculation, or conclusions stronger than the evidence.