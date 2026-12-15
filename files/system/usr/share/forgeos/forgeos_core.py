#!/usr/bin/python3
"""ForgeOS controls. Importing this module never installs or launches anything."""

from __future__ import annotations

import argparse
import json
import os
import platform
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

VERSION = "0.5"
FLATHUB_REPO = "https://dl.flathub.org/repo/flathub.flatpakrepo"
BUNDLES = {
    "gaming": {
        "title": "Gaming",
        "description": "Choose game launchers, Windows compatibility tools, and Proton version management.",
        "apps": (
            ("Heroic Games Launcher", "com.heroicgameslauncher.hgl"),
            ("ProtonUp-Qt", "net.davidotek.pupgui2"),
            ("Lutris", "net.lutris.Lutris"),
            ("Bottles", "com.usebottles.bottles"),
        ),
    },
    "create": {
        "title": "Create",
        "description": "Record, edit, paint, and build with four creative applications.",
        "apps": (
            ("OBS Studio", "com.obsproject.Studio"),
            ("Kdenlive", "org.kde.kdenlive"),
            ("Blender", "org.blender.Blender"),
        ),
    },
    "protect": {
        "title": "Protect",
        "description": "Install Pika Backup, then choose your files, destination, and schedule in the app.",
        "apps": (("Pika Backup", "org.gnome.World.PikaBackup"),),
    },
    "develop": {
        "title": "Develop",
        "description": "Add the VSCodium editor. Host development tools remain available through Distrobox.",
        "apps": (("VSCodium", "com.vscodium.codium"),),
    },
}
OPEN_ACTIONS = {
    "krita": {"title": "Krita", "argv": ("krita",)},
    "lmms": {"title": "LMMS", "argv": ("lmms",)},
    "supertux2": {"title": "SuperTux", "argv": ("supertux2",)},
    "keepassxc": {"title": "KeePassXC", "argv": ("keepassxc",)},
    "okular": {"title": "Okular", "argv": ("okular",)},
    "kolourpaint": {"title": "KolourPaint", "argv": ("kolourpaint",)},
    "kcalc": {"title": "KCalc", "argv": ("kcalc",)},
    "kcolorchooser": {"title": "KColorChooser", "argv": ("kcolorchooser",)},
    "kcharselect": {"title": "KCharSelect", "argv": ("kcharselect",)},
    "settings": {"title": "System Settings", "argv": ("systemsettings",)},
    "files": {"title": "File manager", "argv": ("dolphin",)},
    "gimp": {"title": "GIMP", "argv": ("gimp",)},
    "inkscape": {"title": "Inkscape", "argv": ("inkscape",)},
    "audacity": {"title": "Audacity", "argv": ("audacity",)},
    "vlc": {"title": "VLC", "argv": ("vlc",)},
    "filelight": {"title": "Filelight", "argv": ("filelight",)},
    "kate": {"title": "Kate", "argv": ("kate",)},
    "android": {
        "title": "Waydroid",
        "description": "Launch Android after completing Waydroid initialization.",
        "argv": ("waydroid-launcher",),
    },
    "steam": {
        "title": "Steam",
        "description": "Open the Steam desktop client.",
        "argv": ("steam",),
    },
    "big-picture": {
        "title": "Big Picture",
        "description": "Open Steam Big Picture in the current desktop session.",
        "argv": ("steam", "-bigpicture"),
    },
    "backup": {
        "title": "Pika Backup",
        "description": "Open Pika Backup to configure or restore file backups.",
        "argv": ("flatpak", "run", "org.gnome.World.PikaBackup"),
    },
}


class ActionError(Exception):
    """An action cannot be started; display this message to the user."""


def plan_install(bundle: str, apps: list[str] | None = None) -> list[list[str]]:
    """Return a per-user Flatpak installation plan for an allowlisted bundle."""
    if bundle not in BUNDLES:
        raise ActionError(f"Unknown app bundle: {bundle}")
    app_ids = [app_id for _, app_id in BUNDLES[bundle]["apps"]]
    if apps is not None:
        if not apps or any(app not in app_ids for app in apps):
            raise ActionError("Choose at least one application belonging to this bundle.")
        app_ids = list(dict.fromkeys(apps))
    return [
        ["flatpak", "remote-add", "--user", "--if-not-exists", "flathub", FLATHUB_REPO],
        ["flatpak", "install", "--user", "flathub", *app_ids],
    ]


def plan_open(action: str) -> list[list[str]]:
    if action not in OPEN_ACTIONS:
        raise ActionError(f"Unknown application: {action}")
    return [list(OPEN_ACTIONS[action]["argv"])]


def plan_update() -> list[list[str]]:
    """Use the base image's updater rather than competing update services."""
    return [["ujust", "update"]]


def plan_android_setup() -> list[list[str]]:
    """Delegate initialization and optional Android components to the upstream menu."""
    return [["ujust", "configure-waydroid"]]


def plan_rollback(confirmed: bool = False) -> list[list[str]]:
    if not confirmed:
        raise ActionError(
            "Rollback requires --confirm. It selects the previous OS deployment for the next boot; "
            "it does not restore personal files. Run 'rpm-ostree status' first to review deployments."
        )
    return [["sudo", "rpm-ostree", "rollback"]]


def execute_plan(plan: list[list[str]], *, dry_run: bool = False) -> int:
    """Run a plan interactively, stopping on failure. No shell or implicit reboot."""
    if not plan or any(not command for command in plan):
        raise ActionError("The action has no valid command plan.")
    if dry_run:
        for command in plan:
            print("$ " + shlex.join(command))
        return 0
    # Check prerequisites before starting any part of a multi-command action.
    for program in dict.fromkeys(command[0] for command in plan):
        if shutil.which(program) is None:
            raise ActionError(f"Required command '{program}' was not found. Run this action on ForgeOS.")
    for command in plan:
        print("$ " + shlex.join(command), flush=True)
        try:
            result = subprocess.run(command, check=False)
        except OSError as exc:
            raise ActionError(f"Could not start '{command[0]}': {exc}") from exc
        if result.returncode:
            return result.returncode if result.returncode > 0 else 128 - result.returncode
    return 0


def _os_name() -> str:
    try:
        lines = Path("/etc/os-release").read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError):
        return platform.system()
    for line in lines:
        if line.startswith("PRETTY_NAME="):
            try:
                value = shlex.split(line.split("=", 1)[1])
            except ValueError:
                break
            if value:
                return value[0]
    return platform.system()


def storage_status() -> dict:
    """Report capacity only, without exposing home paths or mount names."""
    result = {}
    for label, location in (("System", "/"), ("Personal files", Path.home())):
        try:
            usage = shutil.disk_usage(location)
            free_gib = usage.free / (1024 ** 3)
            result[label] = f"{free_gib:.1f} GiB free of {usage.total / (1024 ** 3):.1f} GiB"
            if free_gib < 10:
                result[label] += " — low space; check before downloads or updates"
        except OSError:
            result[label] = "Unavailable"
    return result


def collect_status() -> dict:
    """A small local report: no user name, home paths, logs, network, or uploads."""
    return {
        "forgeos_tools": VERSION,
        "os": _os_name(),
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "desktop": os.environ.get("XDG_CURRENT_DESKTOP", "Unknown"),
        "session": os.environ.get("XDG_SESSION_TYPE", "Unknown"),
        "storage": storage_status(),
        "android": {
            "system_image": "Configured" if Path("/var/lib/waydroid/waydroid.cfg").is_file()
                else "Setup required; open Set up Android",
            "session_note": "Wayland session" if os.environ.get("XDG_SESSION_TYPE") == "wayland"
                else "A Wayland desktop is normally required",
        },
        "commands": {
            command: shutil.which(command) is not None
            for command in ("steam", "flatpak", "ujust", "rpm-ostree", "distrobox", "konsole", "waydroid", "waydroid-launcher")
        },
    }


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="ForgeOS app bundles and system shortcuts")
    parser.add_argument("--version", action="version", version=f"ForgeOS tools {VERSION}")
    parser.add_argument("--dry-run", action="store_true", help="Print the commands without running them")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (
        ("list", "List optional app bundles"),
        ("status", "Show a small, local system report"),
        ("install", "Install an optional app bundle for your user"),
        ("open", "Open an application"),
        ("update", "Run the system updater interactively"),
        ("android-setup", "Open the upstream Waydroid initialization menu"),
        ("rollback", "Select the previous OS deployment for the next boot"),
    ):
        child = sub.add_parser(name, help=help_text)
        child.add_argument("--dry-run", action="store_true", default=argparse.SUPPRESS,
                           help="Print the commands without running them")
        if name in ("list", "status"):
            child.add_argument("--json", action="store_true", help="Output JSON")
        elif name == "install":
            child.add_argument("bundle", choices=tuple(BUNDLES))
            child.add_argument("--apps", nargs="+", help="Install only these application IDs from the chosen bundle")
        elif name == "open":
            child.add_argument("app", choices=tuple(OPEN_ACTIONS))
        elif name == "rollback":
            child.add_argument("--confirm", action="store_true", help="Confirm selecting the previous OS deployment")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.command == "list":
            if args.json:
                print(json.dumps(BUNDLES, indent=2))
            else:
                for key, bundle in BUNDLES.items():
                    print(f"{key}: {bundle['title']} — {bundle['description']}")
                    for name, app_id in bundle["apps"]:
                        print(f"  {name} ({app_id})")
            return 0
        if args.command == "status":
            status = collect_status()
            if args.json:
                print(json.dumps(status, indent=2))
            else:
                for key, value in status.items():
                    if key == "commands":
                        print("Commands: " + ", ".join(f"{name}: {'available' if found else 'missing'}"
                                                     for name, found in value.items()))
                    else:
                        print(f"{key.replace('_', ' ').capitalize()}: {value}")
            return 0
        if args.command == "install":
            plan = plan_install(args.bundle, args.apps)
            if not args.dry_run:
                print("Installs are per-user. Flatpak will show download sizes and ask before installing apps.")
        elif args.command == "open":
            plan = plan_open(args.app)
        elif args.command == "update":
            plan = plan_update()
        elif args.command == "android-setup":
            plan = plan_android_setup()
        else:
            # A preview may omit confirmation; executing a rollback never may.
            plan = plan_rollback(confirmed=args.confirm or args.dry_run)
        result = execute_plan(plan, dry_run=args.dry_run)
        if not args.dry_run and result == 0 and args.command in ("update", "rollback"):
            print("Command finished. Review the output above; any staged OS change takes effect after you restart.")
        if result:
            print(f"Action stopped with exit code {result}.", file=sys.stderr)
        return result
    except ActionError as exc:
        print(f"ForgeOS: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nAction interrupted.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
