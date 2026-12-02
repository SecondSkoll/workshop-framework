---
name: test-minimisation
description: >-
  Minimise, rationalise, and consolidate test suites. Use when reducing test
  count, removing redundant or overlapping tests, merging duplicate coverage,
  auditing a test suite for bloat, or deciding whether tests should be kept,
  merged, or deleted. Not for writing new tests from scratch.
metadata:
  scope: test-suite-hygiene
---
# Test Minimisation, Rationalisation, and Consolidation

Goal: the smallest test suite that fully covers the contract of the code
under test. Every test must earn its place by verifying behaviour that no
other test verifies.

## 1. Principles

- **Coverage of behaviour, not of code.** The suite exists to catch regressions
  in observable contracts, not to execute every line.
- **One test, one distinct behaviour.** If two tests can fail for the same
  reason, one of them is redundant.
- **Delete with confidence.** A test that cannot fail for a reason no other
  test covers is dead weight: slow, brittle, and noisy.
- **Consolidate by behaviour, not by function.** Group tests around a unit of
  behaviour; split only when a failure would demand a different fix.

## 2. Classification: keep, merge, or delete

For each test, determine its **failure reason** — the distinct bug or contract
violation it detects. Then:

| Situation | Action |
|---|---|
| Failure reason covered by another test | **Delete** |
| Same target, same failure reason, different inputs | **Merge** into one test with multiple inputs |
| Same target, different failure reason | **Keep** both |
| Tests the framework/library, not our code | **Delete** |
| Tests implementation details (private methods, internal state) | **Delete or rewrite** against public behaviour |
| Overlapping tests of the same behaviour at different layers | **Keep the layer closest to the unit under test; delete the rest** |
| Duplicated setup for one assertion each | **Consolidate** into one test with multiple assertions |

## 3. Rationalisation targets

Look for and eliminate:

- **Copy-paste tests** differing only in literal values → parameterise.
- **Redundant round-trips** (e.g. testing a serialiser and separately testing
  a wrapper that only calls the serialiser).
- **Assertion-free tests** that only execute code ("smoke" tests with no
  checks) → delete or give them real assertions.
- **Testing the standard library or third-party code** through our wrappers
  without adding logic → delete.
- **Exhaustive permutation tests** where a few representative cases cover the
  same contract → cut to representatives plus boundary cases.
- **Multiple tests of the same branch** reached via different inputs that
  exercise identical code paths → merge.

## 4. Consolidation patterns

- **Parameterisation:** merge same-shape tests into a single parameterised
  test. One row per distinct input class: happy path, boundary, failure.
- **Fixture sharing:** hoist duplicated setup into shared fixtures; do not
  duplicate arrange-act blocks across tests.
- **Class grouping:** tests for one unit go in one class/module; one test
  method per failure reason, not per input value.
- **Table-driven tests:** for pure functions, drive one test from an input/
  expected-output table. Delete the per-case tests it replaces.

## 5. Procedure

1. **Inventory:** list all tests for the target module with their failure
   reasons.
2. **Map:** build the matrix of test → failure reason → behaviour covered.
3. **Mark:** each test as keep / merge / delete per the table above.
4. **Consolidate:** apply merges via parameterisation or table-driven form.
5. **Verify:** run the suite before and after. Coverage must not drop; the
   suite must still fail when a contract is broken (spot-check by temporarily
   breaking a behaviour).
6. **Report:** state tests deleted, merged, and kept, with the rationale.

## 6. Guardrails

- Never delete a test for a documented bug/regression guard (regression tests
  pin specific historical failures).
- Never reduce coverage of public error paths to shrink the suite.
- Do not merge tests across different failure reasons to hit a quota; the
  metric is distinct failure reasons covered, not test count.
- If a test's purpose cannot be stated, that is a signal to delete it — after
  confirming no unique failure reason is lost.
