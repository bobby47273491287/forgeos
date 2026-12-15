"""Behavior checks for commands that may install apps or change OS deployments."""

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

CORE_PATH = Path(__file__).resolve().parents[1] / "files/system/usr/share/forgeos/forgeos_core.py"
SPEC = importlib.util.spec_from_file_location("forgeos_core", CORE_PATH)
core = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(core)


class CommandsTest(unittest.TestCase):
    def test_android_setup_uses_upstream_menu(self):
        self.assertEqual(core.plan_android_setup(), [["ujust", "configure-waydroid"]])
        with patch.object(core.subprocess, "run") as run, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(core.main(["android-setup", "--dry-run"]), 0)
            run.assert_not_called()

    def test_selected_apps_exclude_unselected_apps(self):
        plan = core.plan_install("create", ["org.kde.kdenlive"])
        self.assertEqual(plan[-1], ["flatpak", "install", "--user", "flathub", "org.kde.kdenlive"])

    def test_selection_rejects_cross_bundle_and_empty_input(self):
        for selection in ([], ["org.kde.kdenlive", "--system"], ["org.gnome.World.PikaBackup"]):
            with self.assertRaises(core.ActionError):
                core.plan_install("create", selection)

    def test_selection_deduplicates(self):
        self.assertEqual(core.plan_install("create", ["org.kde.kdenlive", "org.kde.kdenlive"])[-1].count("org.kde.kdenlive"), 1)

    def test_selective_cli_preview_does_not_execute(self):
        with patch.object(core.subprocess, "run") as run, contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(core.main(["install", "create", "--apps", "org.kde.kdenlive", "--dry-run"]), 0)
            self.assertNotIn("org.blender.Blender", out.getvalue())
            run.assert_not_called()

    def test_install_is_user_scoped_and_retains_native_confirmation(self):
        for bundle in core.BUNDLES:
            with self.subTest(bundle=bundle):
                plan = core.plan_install(bundle)
                self.assertEqual(plan[0][0:2], ["flatpak", "remote-add"])
                self.assertIn("--if-not-exists", plan[0])
                for command in plan:
                    self.assertIn("--user", command)
                    self.assertNotIn("-y", command)
                    self.assertNotIn("--assumeyes", command)
                    self.assertNotIn("sudo", command)
                self.assertEqual(plan[-1][0:2], ["flatpak", "install"])

    def test_arbitrary_names_cannot_become_commands(self):
        for name in ("unknown", "gaming; touch /tmp/unwanted", "--system", ""):
            with self.subTest(name=name):
                with self.assertRaises(core.ActionError):
                    core.plan_install(name)
                with self.assertRaises(core.ActionError):
                    core.plan_open(name)

    def test_rollback_without_confirmation_cannot_execute(self):
        with patch.object(core.subprocess, "run") as run:
            with contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(core.main(["rollback"]), 1)
            self.assertIn("--confirm", err.getvalue())
            run.assert_not_called()

    def test_confirmed_rollback_stages_change_without_reboot(self):
        plan = core.plan_rollback(confirmed=True)
        self.assertEqual(plan, [["sudo", "rpm-ostree", "rollback"]])
        self.assertFalse(any("reboot" in arg for command in plan for arg in command))

    def test_all_dry_run_forms_are_side_effect_free(self):
        for argv in (
            ["--dry-run", "install", "gaming"],
            ["install", "create", "--dry-run"],
            ["rollback", "--dry-run"],
            ["--dry-run", "update"],
            ["open", "big-picture", "--dry-run"],
        ):
            with self.subTest(argv=argv):
                with patch.object(core.subprocess, "run") as run, patch.object(core.shutil, "which") as which:
                    with contextlib.redirect_stdout(io.StringIO()) as out:
                        self.assertEqual(core.main(argv), 0)
                    self.assertIn("$ ", out.getvalue())
                    run.assert_not_called()
                    which.assert_not_called()

    def test_complete_dry_run_includes_remote_and_install(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            core.execute_plan(core.plan_install("protect"), dry_run=True)
        self.assertEqual(len(out.getvalue().splitlines()), 2)
        self.assertIn(core.FLATHUB_REPO, out.getvalue())
        self.assertIn("org.gnome.World.PikaBackup", out.getvalue())

    def test_missing_tool_is_reported_before_any_command(self):
        with patch.object(core.shutil, "which", side_effect=lambda cmd: None if cmd == "second" else "/bin/first"):
            with patch.object(core.subprocess, "run") as run:
                with self.assertRaisesRegex(core.ActionError, "second"):
                    core.execute_plan([["first"], ["second"]])
                run.assert_not_called()

    def test_failure_stops_following_commands_and_preserves_status(self):
        with patch.object(core.shutil, "which", return_value="/usr/bin/flatpak"):
            with patch.object(core.subprocess, "run", return_value=subprocess.CompletedProcess([], 23)) as run:
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(core.execute_plan(core.plan_install("gaming")), 23)
                self.assertEqual(run.call_count, 1)

    def test_execution_uses_argv_without_shell(self):
        with patch.object(core.shutil, "which", return_value="/usr/bin/flatpak"):
            with patch.object(core.subprocess, "run", return_value=subprocess.CompletedProcess([], 0)) as run:
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(core.execute_plan(core.plan_install("develop")), 0)
                for call in run.call_args_list:
                    self.assertIsInstance(call.args[0], list)
                    self.assertFalse(call.kwargs.get("shell", False))

    def test_process_spawn_error_has_user_facing_message(self):
        with patch.object(core.shutil, "which", return_value="/usr/bin/steam"):
            with patch.object(core.subprocess, "run", side_effect=PermissionError("denied")):
                with contextlib.redirect_stdout(io.StringIO()):
                    with self.assertRaisesRegex(core.ActionError, "Could not start 'steam'"):
                        core.execute_plan(core.plan_open("steam"))

    def test_status_json_is_local_and_excludes_identifying_fields(self):
        with patch.object(core.subprocess, "run") as run:
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(core.main(["status", "--json"]), 0)
            report = json.loads(out.getvalue())
            self.assertIn("commands", report)
            self.assertNotIn("username", report)
            self.assertNotIn("hostname", report)
            self.assertNotIn("home", report)
            run.assert_not_called()

    def test_storage_report_warns_on_low_space_without_paths(self):
        usage = type("Usage", (), {"free": 2 * 1024 ** 3, "total": 64 * 1024 ** 3})()
        with patch.object(core.shutil, "disk_usage", return_value=usage):
            report = core.storage_status()
        self.assertIn("low space", report["System"])
        self.assertIn("2.0 GiB", report["Personal files"])
        self.assertNotIn(str(core.Path.home()), json.dumps(report))

    def test_unavailable_storage_does_not_break_status(self):
        with patch.object(core.shutil, "disk_usage", side_effect=PermissionError):
            self.assertEqual(core.storage_status()["System"], "Unavailable")

    def test_cli_invalid_bundle_is_rejected(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as error:
                core.main(["install", "--system"])
        self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
