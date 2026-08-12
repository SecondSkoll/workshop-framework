#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# ///
"""Conservative guardrails for the Workshop custom agent.

The hook receives tool-call JSON on stdin and blocks obvious sandbox escapes,
external mutations, privilege escalation, and write operations outside the
Workshop workspace. It is intentionally conservative and complements, rather
than replaces, the agent instructions.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys
from pathlib import Path
from typing import Any


WORKSPACE = Path("/project/workshop-framework").resolve()

BLOCKED_COMMAND_PATTERNS: tuple[tuple[str, str], ...] = (
    (r"(^|\s)(sudo|su|doas|pkexec)($|\s)", "privilege escalation is not allowed"),
    (r"(^|\s)(ssh|scp|sftp|rsync)($|\s)", "remote shell/file-transfer commands are not allowed"),
    (r"(^|\s)git\s+(push|pull|fetch|clone|submodule\s+update)($|\s)", "git network operations are not allowed"),
    (r"(^|\s)(kubectl|helm|terraform|tofu|pulumi)($|\s)", "external control-plane tools are not allowed"),
    (r"(^|\s)(aws|az|gcloud|ibmcloud|doctl|heroku|flyctl|vercel|netlify)($|\s)", "cloud/provider CLIs are not allowed"),
    (r"(^|\s)(docker|podman|lxc|multipass|incus)($|\s)", "container or VM control commands are not allowed"),
    (r"(^|\s)(mount|umount|chroot|nsenter|unshare|setpriv)($|\s)", "namespace, mount, or chroot operations are not allowed"),
    (r"(^|\s)(systemctl|service|journalctl)($|\s)", "host service management is not allowed"),
    (r"(^|\s)(snap|apt|apt-get|dpkg|dnf|yum|pacman|apk|brew|nix-env|nix)\s+(install|remove|purge|upgrade|update|refresh|switch|profile)($|\s)", "global package-manager mutations are not allowed"),
    (r"(^|\s)(curl|wget|http|https)\b.*\|", "piping remote content into commands is not allowed"),
)

BLOCKED_PYTHON_TOOL_PATTERNS: tuple[tuple[str, str], ...] = (
    (r"(^|\s)(pip|pip3)($|\s)", "use uv add, uv sync, or uv run instead of pip"),
    (r"(^|\s)(venv|virtualenv)($|\s)", "use uv-managed environments instead of venv or virtualenv"),
    (r"(^|\s)uv\s+(pip|venv)($|\s)", "use project-level uv commands instead of uv pip or uv venv"),
)


def _deny(reason: str) -> None:
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                },
                "stopReason": reason,
            }
        )
    )
    raise SystemExit(2)


def _allow() -> None:
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "allow",
                    "permissionDecisionReason": "Workshop sandbox guard passed.",
                }
            }
        )
    )


def _iter_values(value: Any) -> Any:
    if isinstance(value, dict):
        for nested in value.values():
            yield from _iter_values(nested)
    elif isinstance(value, list):
        for nested in value:
            yield from _iter_values(nested)
    else:
        yield value


def _tool_name(payload: dict[str, Any]) -> str:
    for key in ("tool_name", "toolName", "name", "tool"):
        value = payload.get(key)
        if isinstance(value, str):
            return value.lower()
    return ""


def _tool_input(payload: dict[str, Any]) -> dict[str, Any]:
    for key in ("tool_input", "toolInput", "input", "arguments", "parameters"):
        value = payload.get(key)
        if isinstance(value, dict):
            return value
    return payload


def _command_from(payload: dict[str, Any]) -> str | None:
    tool_input = _tool_input(payload)
    for key in ("command", "cmd", "script"):
        value = tool_input.get(key)
        if isinstance(value, str):
            return value
    return None


def _is_write_tool(payload: dict[str, Any]) -> bool:
    name = _tool_name(payload)
    return any(word in name for word in ("edit", "write", "create", "delete", "patch", "rename"))


def _string_paths(payload: dict[str, Any]) -> list[Path]:
    paths: list[Path] = []
    for value in _iter_values(payload):
        if not isinstance(value, str) or not value.startswith("/"):
            continue
        try:
            token = shlex.split(value)[0] if " " in value else value
        except ValueError:
            token = value
        if token.startswith("/"):
            paths.append(Path(token).expanduser())
    return paths


def _path_is_inside_workspace(path: Path) -> bool:
    try:
        resolved = path.resolve(strict=False)
    except OSError:
        resolved = Path(os.path.abspath(path))
    return resolved == WORKSPACE or WORKSPACE in resolved.parents


def _check_command(command: str) -> None:
    normalized = " ".join(command.strip().split())
    for pattern, reason in BLOCKED_COMMAND_PATTERNS:
        if re.search(pattern, normalized):
            _deny(f"Blocked command: {reason}.")

    for pattern, reason in BLOCKED_PYTHON_TOOL_PATTERNS:
        if re.search(pattern, normalized):
            _deny(f"Blocked command: {reason}.")

    if re.search(r"(^|[;&|]\s*)(python|python3)($|\s)", normalized):
        _deny("Blocked command: use uv run python instead of bare python.")


def main() -> int:
    raw = sys.stdin.read()
    if not raw.strip():
        _allow()
        return 0

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        _deny("Tool-call payload was not valid JSON, so the sandbox guard cannot verify it.")
        return 2

    if isinstance(payload, dict):
        command = _command_from(payload)
        if command:
            _check_command(command)

        if _is_write_tool(payload):
            for path in _string_paths(payload):
                if not _path_is_inside_workspace(path):
                    _deny(f"Blocked write outside Workshop workspace: {path}.")

    _allow()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
