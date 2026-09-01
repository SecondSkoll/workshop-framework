---
name: diataxis-tutorials
description: >-
  Write, rewrite, assess, or review learning-oriented tutorials and getting-started
  lessons using the Diataxis framework. Use when documentation must guide a learner
  through a safe, concrete, end-to-end experience that builds confidence through
  doing, visible results, and reliable success; not for task recipes or reference.
metadata:
  framework: diataxis
  quadrant: tutorial
  source: https://diataxis.fr/tutorials/
---
# Diataxis Tutorials

Create a **learning-oriented lesson**. The tutorial's success is the learner's meaningful, successful experience—not merely the artifact they produce.

Retain the invoking agent's scope, factual-accuracy rules, file boundaries, validation requirements, and output contract.

## 1. Confirm that a tutorial is the right form

Use this skill when the reader needs to acquire confidence, familiarity, or foundational skills through guided practice.

A tutorial must have:

- a defined learner and realistic starting point;
- one meaningful, achievable end state;
- an end-to-end path chosen by the author;
- concrete actions through which learning can occur;
- enough support that a learner can succeed without exercising expert judgement.

Do not use a tutorial merely because content contains numbered steps. If the reader already knows the domain and needs to complete a particular real-world task, write a how-to guide. If the reader needs facts or conceptual understanding, write reference or explanation.

## 2. Design the learning experience first

Before drafting, determine internally (and report only when the output contract requires it):

1. **Learner:** what can safely be assumed?
2. **Outcome:** what meaningful result will the learner create or observe?
3. **Experience:** which essential tools, concepts, and actions will they encounter?
4. **Environment:** what supported setup makes the path reproducible?
5. **Success evidence:** what visible result confirms each important step?

Choose one reliable route. Remove optional branches, advanced variants, production hardening, and exhaustive configuration. Link to other quadrants when those details matter.

Make the path:

- **Meaningful:** the learner understands the destination and values the result.
- **Successful:** the steps work from the declared starting point.
- **Logical:** each action prepares for the next.
- **Usefully complete:** the experience includes the essential encounters needed for its learning aim.

## 3. Write as a present but unseen tutor

- Open with what **we will build, do, or observe**, not an unverifiable promise about what the reader “will learn.”
- Guide with unambiguous, ordered, concrete actions: “First…”, “Now…”, “Next…”.
- Deliver a visible, meaningful result early and continue providing results often.
- Maintain a narrative of expectations: show representative output, describe state changes, and flag likely surprises.
- Prompt observation with “Notice…”, “Let’s check…”, or “You should see…”. Connect action to effect without pausing for a lecture.
- Use first-person plural where it supports companionship: “We will…”, “Now we can…”.
- End by naming the concrete achievement and suggesting a next tutorial or independent task.

Keep steps small enough that failures are easy to locate. Prefer actions that are safe to repeat or reset.

## 4. Protect the learner's flow

Minimize cognitive load:

- introduce only the prerequisite needed at that moment;
- use consistent names, paths, values, and tools;
- avoid unexplained jumps and context switching;
- provide copyable commands and complete small examples;
- separate required action from expected result;
- offer brief recovery guidance only for likely, bounded failures.

Ruthlessly minimize explanation. A sentence such as “We use HTTPS here because it protects data in transit” can orient the learner; a discussion of protocols belongs in explanation. Link to reference for exhaustive options and to how-to guides for real-world variants.

## 5. Express tutorial qualities

The finished tutorial should be:

- **Guided:** the author owns the route and the learner can follow it without choosing among alternatives.
- **Concrete:** it moves from specific action to observable result.
- **Encouraging:** frequent success builds confidence without hype or condescension.
- **Reliable:** declared prerequisites, commands, outputs, and cleanup are tested together.
- **Progressive:** each step builds naturally on established state.
- **Focused:** every detail supports the learning experience.
- **Safe:** examples avoid secrets, destructive defaults, and unexplained risk.

## 6. Avoid quadrant drift

Remove or relocate:

- multiple equivalent approaches or broad decision trees;
- catalogues of every command, option, or API member;
- lengthy architecture, history, rationale, or trade-off discussions;
- procedures aimed at competent users solving a production problem;
- claims that following steps guarantees comprehension or mastery.

A short aside is acceptable only when it keeps the learner oriented or safe. Otherwise, cross-link to the appropriate how-to, reference, or explanation page.

When reviewing mixed content, identify its dominant reader need. Preserve the tutorial path, move substantial task recipes, catalogues, or conceptual discussions to their proper quadrants, and replace them with purposeful links. Do not split brief supporting material that is necessary for learner flow.

## 7. Validate the complete journey

Run the tutorial from its declared starting state in a clean, supported environment when practical. Confirm:

- prerequisites are sufficient and appear before use;
- every action is executable as written and in order;
- expected results match actual results;
- hidden state, credentials, and prior knowledge are not assumed;
- repetition, reset, and cleanup behave as documented;
- links send optional detail to the correct quadrant;
- the final outcome is meaningful and visibly complete.

Tutorial validation is end-to-end. Checking isolated commands is insufficient because state and narrative errors cascade through the lesson. If execution is impossible, label the tutorial as statically reviewed rather than tested.

## 8. Review an existing tutorial

When asked to assess or review, report each consequential issue with the exact section, evidence, learner impact, and a specific remedy. Check the learner and outcome, route reliability, observable results, hidden assumptions, cognitive load, and quadrant drift. Recommend **retain**, **rewrite**, **move**, **split**, **link**, or **remove**, and distinguish tested behavior from static inspection.