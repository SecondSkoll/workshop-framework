---
name: python-docstring-best-practices
description: >-
  Write, review, or refactor Python docstrings following minimal-detail,
  contract-first conventions. Use when adding or editing docstrings, deciding
  what a docstring should contain, or auditing docstring quality. Enforces
  input/output contracts, type-annotation complementarity, and minimal prose.
metadata:
  language: python
  scope: docstrings
---
# Python Docstring Best Practices

Write docstrings that state the **contract**, not the implementation. The code
already says how it works; the docstring says what it promises.

## 1. Default to minimal

A docstring is required only when the signature does not fully convey the
contract. If the function name, type hints, and parameter names are
self-explanatory, a one-line summary — or no docstring at all — is correct.

Add a docstring when at least one of these applies:

- behaviour is non-obvious (side effects, ordering guarantees, laziness, caching);
- parameters have constraints not expressible as types (units, allowed values, mutual exclusion);
- the return value's meaning is ambiguous (e.g. returns `None` on failure vs. raises);
- the function is public API or entry-point surface.

Otherwise, prefer better names and type hints over prose.

## 2. Structure: one-line summary, then contract, then exceptions

```python
def retry(callable_, attempts=3, delay=0.1):
    """Call `callable_` until it succeeds or attempts are exhausted.

    Args:
        callable_: Zero-argument callable to invoke.
        attempts: Maximum number of invocations. Must be >= 1.
        delay: Seconds to wait between attempts. Exponential backoff is applied
            after the first retry (delay, delay*2, delay*4, ...).

    Returns:
        The value returned by `callable_` on the first successful call.

    Raises:
        RetryError: All attempts failed; chains the last exception.
        ValueError: `attempts` < 1.
    """
```

Rules for each section:

- **Summary line:** imperative or descriptive, one line, no implementation detail.
- **Args:** only parameters whose contract is not fully captured by the type
  annotation. If an annotation suffices (`count: int`), omit the parameter from
  the docstring entirely.
- **Returns:** what the value represents, not its type when the annotation
  already states it. Document `None`-returns and sentinel values explicitly.
- **Raises:** every exception the caller is expected to handle, with the
  condition that triggers it.

## 3. Input/output contract is the core content

The docstring must answer, for any caller:

1. **What goes in** — types, units, ranges, defaults, ownership (does the
   function mutate or consume the argument?).
2. **What comes out** — return value semantics, including failure modes.
3. **What can go wrong** — exceptions and their conditions.
4. **What else happens** — side effects: I/O, mutation of arguments, global
   state, logging, network calls.

Do not document:

- implementation steps, algorithms, or internal variable names;
- performance characteristics unless they are part of the contract (e.g.
  "O(n) copy of `items`");
- the obvious restatement of the function name (`get_user` → "Gets the user").

## 4. Complement type hints, never duplicate them

- With full annotations, the docstring should not restate types:
  `count (int): number of items` is redundant; write `count: Number of items
  to take; must be >= 0.` or omit if obvious.
- For legacy unannotated code, the docstring may carry types until annotations
  are added; prefer adding the annotations.
- `Optional[X]` returns: state which conditions yield `None` rather than
  raising.

## 5. Style and mechanics

- Use triple double quotes (`"""`). Multi-line docstrings: closing quotes on
  their own line.
- Google style (as in the example above) is the default; keep whatever style
  the file already uses consistently.
- Doctest examples only when they demonstrate a non-obvious contract corner;
  do not use them as a substitute for unit tests.
- Module and class docstrings: one-to-three lines stating purpose and scope.
  Class docstrings document the class contract, not every method's.
- Keep docstrings DRY: if a behaviour is documented on the public API, do not
  repeat it on every internal helper.

## 6. Review checklist

- [ ] Every public function/class has a docstring or a self-evident signature.
- [ ] Raises section covers all exceptions callers must handle.
- [ ] Side effects and argument mutation are stated.
- [ ] No prose duplicates what annotations or the name already say.
- [ ] Units, allowed values, and defaults are explicit where types cannot
      express them.
- [ ] Docstring style is consistent within the file.
