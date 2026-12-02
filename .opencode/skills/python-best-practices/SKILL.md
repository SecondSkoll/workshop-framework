---
name: python-best-practices
description: >-
  Review and write Python code following correctness, security, robustness, and
  style conventions. Use when reviewing Python code for defects, deciding
  whether a suspected issue is a real finding, or making minimal safe fixes.
  Complements python-docstring-best-practices (docstring content) and
  test-implementation-best-practices (test code).
metadata:
  language: python
  scope: code review and implementation
---
# Python Best Practices

A defect is only a finding if it violates a contract: correctness, security,
robustness, or an explicit convention. Style preferences are not findings.

## 1. Correctness

- **Conditions:** check boundary logic. Off-by-one errors live at `<`, `<=`,
  `range()`, slicing, and `len()` arithmetic. Verify empty and single-element
  cases actually work.
- **Mutability defaults:** never use mutable default arguments (`def f(items=[])`).
  Use `None` and create the container inside the function.
- **Truthiness traps:** `if x` is wrong for values where falsy is valid input
  (`0`, `""`, `0.0`). Use `if x is None` when `None` is the sentinel.
- **Identity vs equality:** `is` for `None` and sentinels; `==` for values.
- **Exception breadth:** catch the narrowest exception the code can actually
  handle. Bare `except:` and `except Exception:` that swallow errors are HIGH
  findings unless the error is deliberately re-raised or logged and re-raised.
- **Error paths:** every `raise` must be reachable and every failure mode must
  have a defined outcome. A function that can fail must either handle it,
  raise it, or document it.
- **Resource handling:** files, connections, and locks use `with` / context
  managers. Flag manual `open()`/`close()` pairs and unclosed resources.
- **Type hints:** public functions should be annotated. Annotations are
  contract, not decoration — mismatches between annotation and behaviour are
  findings.

## 2. Security

- **Input validation:** validate all external input (user input, file paths,
  config values) at the boundary. Fail closed: reject by default, allow by
  explicit validation.
- **Path traversal:** any path built from external input must be normalized
  and contained (`os.path.realpath` must stay inside the allowed root). Flag
  unchecked `open(os.path.join(user_input, ...))`.
- **Injection:** never build SQL, shell commands, or file paths by string
  concatenation with untrusted data. Use parameterized queries, `shlex.join`,
  and `subprocess` with argument lists (never `shell=True` with input).
- **Secrets:** no hardcoded credentials, keys, or tokens. Secrets come from
  environment variables or config files excluded from version control. Flag
  any secret literal in source.
- **Deserialization:** never `pickle.loads` or `yaml.load` (unsafe loader) on
  untrusted input. Use `yaml.safe_load` and JSON.
- **Permissions:** files containing secrets should be created with restrictive
  permissions (0600). Flag world-writable secret files.

## 3. Robustness

- **Fail fast:** validate preconditions early; raise immediately with a clear
  message rather than proceeding with invalid state.
- **No silent failure:** a bare `pass` in an `except` block is a finding unless
  the comment explains why swallowing is correct. Errors must be logged,
  raised, or returned — never dropped.
- **Logging over print:** application code logs; `print` is for CLI output
  only. Flag `print` in library code.
- **Constants:** no magic numbers or unexplained strings in logic. Named
  constants at module level.
- **Concurrency:** shared mutable state accessed from multiple threads must be
  guarded. Flag unsynchronized mutation of module-level or class-level state.

## 4. Style and conventions

- **Imports:** stdlib, third-party, local — grouped and sorted. No wildcard
  imports (`from x import *`) in application code.
- **Naming:** `snake_case` functions/variables, `PascalCase` classes,
  `UPPER_CASE` constants. Flag single-letter names outside comprehensions and
  loop counters.
- **Dead code:** unreachable code, unused imports, and unused variables are
  findings (MEDIUM). Do not fix them outside the review scope.
- **Complexity:** a function longer than ~40 lines or with deep nesting (>3
  levels) is a REPORT ONLY finding — restructuring is a design decision.
- **F-strings:** prefer f-strings for interpolation; never build SQL or shell
  commands with them.

## 5. UV and environment

- All Python operations go through UV: `uv run python`, `uv run pytest`,
  `uv add`, `uv sync`. Direct `pip`, `python`, `python3`, `venv`, or
  `virtualenv` usage is a HIGH finding.
- Dependencies are managed in `pyproject.toml` and `uv.lock` only.
  Hand-edited `requirements.txt` is a finding.
- Application logic is Python-only: flag shell scripts or other languages
  implementing application logic.

## 6. Review discipline

- A finding must cite the exact line and the contract it violates.
- Severity: HIGH = security vulnerability, data loss, or crash; MEDIUM =
  incorrect behaviour in an edge case or a broken convention; LOW = style or
  clarity.
- Fix the defect, not the symptom: if a null check papers over a bad upstream
  contract, report the upstream contract as the finding.
- When in doubt between fixing and reporting, prefer REPORT ONLY — a wrong
  fix is worse than a reported issue.
