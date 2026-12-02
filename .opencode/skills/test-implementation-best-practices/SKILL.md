---
name: test-implementation-best-practices
description: >-
  Write high-quality tests: structure, naming, assertions, isolation, and
  maintainability. Use when creating new tests, reviewing test code, or
  setting up test structure and fixtures. For reducing or consolidating an
  existing suite, use test-minimisation instead.
metadata:
  scope: testing
---
# Test Implementation Best Practices

A test is documentation that executes. Write each test so a failure
immediately tells the reader what broke and why it matters.

## 1. Structure: Arrange–Act–Assert

- **Arrange:** build the minimal state needed. Nothing more.
- **Act:** one action — the single call or interaction under test.
- **Assert:** assertions for one behaviour. Multiple assertions are fine only
  if they verify the same behaviour from different angles.

Separate the phases with blank lines. If arrange dominates the test, extract a
fixture or factory.

## 2. Naming: state the behaviour and expectation

`test_<subject>_<condition>_<expected>`:

```python
def test_retry_raises_retry_error_when_all_attempts_fail():
def test_parse_rejects_negative_count():
```

Never name tests after implementation details (`test_helper_2`) or vague
behaviour (`test_it_works`). The name is the failure message a triager reads
first.

## 3. One test, one failure reason

- Each test targets exactly one behaviour and can fail for exactly one reason.
- If a test needs a comment to explain what it covers, split it or rename it.
- Test the public interface. Do not test private functions or internal state;
  test the observable behaviour those produce.

## 4. Determinism and isolation

- A test must produce the same result every run, on every machine.
- No reliance on: wall-clock time, random values (seed them), network, real
  filesystem paths, ordering of dicts/sets where unspecified, or shared
  mutable state between tests.
- Mock external boundaries (network, DB, filesystem, clock) at the narrowest
  seam; mock what you own, stub what you don't. Prefer fakes over mocks when
  behaviour, not interaction, is what matters.
- Tests must be order-independent and parallelisable: no test may depend on
  another test's side effects.

## 5. Assertions

- Assert the outcome, not the implementation: returned values, raised
  exceptions, observable state changes.
- Prefer precise assertions over broad ones: `assert result == expected`, not
  `assert result is not None`.
- For exceptions, assert the type and the message/attributes that are part of
  the contract.
- One logical assertion cluster per test. Avoid asserting a long list of
  incidental details that will churn when unrelated code changes.

## 6. Fixtures and test data

- Keep fixtures minimal and explicit; a reader must be able to reconstruct the
  scenario from the test body.
- Prefer factories/builders over large literal fixtures; prefer the smallest
  input that exercises the behaviour.
- Shared fixtures belong in `conftest.py` (pytest) or shared helpers; test-
  specific setup stays in the test.
- Never mutate shared fixtures; give each test its own instance.

## 7. Coverage priorities

Cover, in order of value:

1. Happy path of every public function.
2. Boundary conditions (empty, zero, one, max, off-by-one).
3. Error paths: every documented exception and its trigger.
4. Tricky logic branches with historical bug density.

Do not chase line coverage with tests that assert nothing meaningful. Coverage
is a tool for finding untested behaviour, not a target to game.

## 8. Speed and hygiene

- Unit tests must run in milliseconds. If a test is slow, it is probably
  testing too much — push it to an integration tier.
- Tag slow/integration tests separately (`@pytest.mark.integration`) so the
  fast suite stays the default feedback loop.
- Flaky tests are defects: quarantine and fix immediately; never leave them
  in the default suite.

## 9. Review checklist

- [ ] Name states behaviour and expectation.
- [ ] Arrange–Act–Assert is visually separated.
- [ ] Test fails for exactly one reason.
- [ ] No external dependencies; fully deterministic.
- [ ] Assertions are precise and target the public contract.
- [ ] Fixtures are minimal, explicit, and non-shared-mutable.
- [ ] The test would catch the regression it exists to catch.
