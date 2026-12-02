#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# ///
"""Create or remove an isolated Juju environment for machine-charm testing.

This program must be run on the host. It creates a disposable Multipass VM and
bootstraps an LXD-backed Juju controller inside it; it does not operate on the
LXC container containing this repository.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

MARKER = "/var/lib/charm-test-environment/managed"
NAME_PATTERN = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9.-]*$")
JUJU_NAME_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]*$")


class EnvironmentError(RuntimeError):
    """Raised when the environment cannot be safely managed."""


@dataclass(frozen=True)
class Config:
    vm_name: str
    controller: str
    model: str
    cpus: int
    memory: str
    disk: str
    image: str
    lxd_channel: str
    juju_channel: str


def run(
    command: Sequence[str],
    *,
    check: bool = True,
    capture_output: bool = False,
    input_text: str | None = None,
) -> subprocess.CompletedProcess[str]:
    """Run a host command without invoking a shell."""
    print("+", " ".join(command), flush=True)
    return subprocess.run(
        command,
        check=check,
        capture_output=capture_output,
        input=input_text,
        text=True,
    )


def multipass_exec(
    config: Config,
    *command: str,
    check: bool = True,
    capture_output: bool = False,
    input_text: str | None = None,
) -> subprocess.CompletedProcess[str]:
    return run(
        ["multipass", "exec", config.vm_name, "--", *command],
        check=check,
        capture_output=capture_output,
        input_text=input_text,
    )


def require_multipass() -> None:
    if shutil.which("multipass") is None:
        raise EnvironmentError(
            "Multipass is required on the host. Install it and ensure the "
            "'multipass' command is on PATH."
        )


def vm_exists(config: Config) -> bool:
    result = run(
        ["multipass", "info", config.vm_name, "--format", "json"],
        check=False,
        capture_output=True,
    )
    return result.returncode == 0


def has_marker(config: Config) -> bool:
    result = multipass_exec(
        config, "sudo", "test", "-f", MARKER, check=False, capture_output=True
    )
    return result.returncode == 0


def ensure_managed_vm(config: Config) -> None:
    if not has_marker(config):
        raise EnvironmentError(
            f"Refusing to modify Multipass instance '{config.vm_name}': "
            "it was not created by this script."
        )


def snap_installed(config: Config, name: str) -> bool:
    result = multipass_exec(
        config, "snap", "list", name, check=False, capture_output=True
    )
    return result.returncode == 0


def remote_json(config: Config, *command: str) -> dict[str, object]:
    result = multipass_exec(config, *command, check=False, capture_output=True)
    if result.returncode != 0:
        return {}
    try:
        value = json.loads(result.stdout)
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def controller_exists(config: Config) -> bool:
    data = remote_json(config, "juju", "controllers", "--format", "json")
    controllers = data.get("controllers", {})
    return isinstance(controllers, dict) and config.controller in controllers


def model_exists(config: Config) -> bool:
    result = multipass_exec(
        config,
        "juju",
        "show-model",
        f"{config.controller}:{config.model}",
        check=False,
        capture_output=True,
    )
    return result.returncode == 0


def create_vm(config: Config) -> None:
    run(
        [
            "multipass",
            "launch",
            config.image,
            "--name",
            config.vm_name,
            "--cpus",
            str(config.cpus),
            "--memory",
            config.memory,
            "--disk",
            config.disk,
            "--timeout",
            "1800",
        ]
    )
    try:
        multipass_exec(
            config,
            "sudo",
            "install",
            "-d",
            str(Path(MARKER).parent),
        )
        multipass_exec(
            config,
            "sudo",
            "tee",
            MARKER,
            input_text=f"{config.vm_name}\n",
            capture_output=True,
        )
    except subprocess.CalledProcessError:
        print("Failed to mark the new VM; removing it for safety.", file=sys.stderr)
        run(["multipass", "delete", "--purge", config.vm_name], check=False)
        raise


def setup(config: Config) -> None:
    require_multipass()
    if vm_exists(config):
        run(["multipass", "start", config.vm_name], check=False)
        ensure_managed_vm(config)
        print(f"Resuming managed instance '{config.vm_name}'.")
    else:
        create_vm(config)

    if not snap_installed(config, "lxd"):
        multipass_exec(
            config, "sudo", "snap", "install", "lxd", "--channel", config.lxd_channel
        )
    if not snap_installed(config, "juju"):
        multipass_exec(
            config,
            "sudo",
            "snap",
            "install",
            "juju",
            "--channel",
            config.juju_channel,
        )

    multipass_exec(config, "sudo", "lxd", "waitready")
    lxd_network = multipass_exec(
        config,
        "sudo",
        "lxc",
        "network",
        "show",
        "lxdbr0",
        check=False,
        capture_output=True,
    )
    if lxd_network.returncode != 0:
        multipass_exec(config, "sudo", "lxd", "init", "--auto")
    multipass_exec(
        config, "sudo", "lxc", "network", "set", "lxdbr0", "ipv6.address", "none"
    )

    multipass_exec(config, "sudo", "usermod", "--append", "--groups", "lxd", "ubuntu")
    run(["multipass", "restart", config.vm_name])
    multipass_exec(config, "lxd", "waitready")

    if not controller_exists(config):
        multipass_exec(
            config,
            "juju",
            "bootstrap",
            "localhost",
            config.controller,
            "--config",
            "bootstrap-timeout=1200",
        )
    if not model_exists(config):
        multipass_exec(
            config,
            "juju",
            "add-model",
            config.model,
            "--controller",
            config.controller,
        )

    multipass_exec(
        config,
        "juju",
        "status",
        "--model",
        f"{config.controller}:{config.model}",
    )
    print(
        "\nCharm test environment is ready.\n"
        f"Enter it with: multipass shell {config.vm_name}\n"
        f"Juju model: {config.controller}:{config.model}"
    )


def teardown(config: Config) -> None:
    require_multipass()
    if not vm_exists(config):
        print(f"Multipass instance '{config.vm_name}' does not exist; nothing to remove.")
        return

    run(["multipass", "start", config.vm_name], check=False)
    ensure_managed_vm(config)

    if controller_exists(config):
        result = multipass_exec(
            config,
            "juju",
            "destroy-controller",
            config.controller,
            "--destroy-all-models",
            "--destroy-storage",
            "--force",
            "--no-prompt",
            check=False,
        )
        if result.returncode != 0:
            print(
                "Juju cleanup failed; deleting the isolated VM anyway.",
                file=sys.stderr,
            )

    run(["multipass", "delete", "--purge", config.vm_name])
    print(f"Removed charm test environment '{config.vm_name}'.")


def valid_name(value: str) -> str:
    if not NAME_PATTERN.fullmatch(value):
        raise argparse.ArgumentTypeError(
            "must start with an alphanumeric character and contain only "
            "letters, numbers, dots, and hyphens"
        )
    return value


def valid_juju_name(value: str) -> str:
    if not JUJU_NAME_PATTERN.fullmatch(value):
        raise argparse.ArgumentTypeError(
            "must start with a lowercase letter or digit and contain only "
            "lowercase letters, digits, and hyphens"
        )
    return value


def parse_args() -> tuple[argparse.Namespace, Config]:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("setup", "teardown"))
    parser.add_argument("--vm-name", type=valid_name, default="charm-testing")
    parser.add_argument("--controller", type=valid_juju_name, default="charm-testing")
    parser.add_argument("--model", type=valid_juju_name, default="testing")
    parser.add_argument("--cpus", type=int, default=4)
    parser.add_argument("--memory", default="8G")
    parser.add_argument("--disk", default="40G")
    parser.add_argument("--image", default="24.04")
    parser.add_argument("--lxd-channel", default="5.21/stable")
    parser.add_argument("--juju-channel", default="3/stable")
    args = parser.parse_args()
    if args.cpus < 1:
        parser.error("--cpus must be at least 1")

    config = Config(
        vm_name=args.vm_name,
        controller=args.controller,
        model=args.model,
        cpus=args.cpus,
        memory=args.memory,
        disk=args.disk,
        image=args.image,
        lxd_channel=args.lxd_channel,
        juju_channel=args.juju_channel,
    )
    return args, config


def main() -> int:
    args, config = parse_args()
    try:
        if args.action == "setup":
            setup(config)
        else:
            teardown(config)
    except (EnvironmentError, subprocess.CalledProcessError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
