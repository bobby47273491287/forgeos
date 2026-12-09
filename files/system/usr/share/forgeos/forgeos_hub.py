#!/usr/bin/python3
"""ForgeOS Hub: an optional, native Qt front door to the desktop.

All installation and maintenance commands are delegated to forgeos_core.
The Hub never runs a shell, requests root on startup, or installs on launch.
"""

from __future__ import annotations

import json
from pathlib import Path
import platform
import shutil
import sys

try:
    from PySide6.QtCore import QProcess, Qt, QTimer, QUrl
    from PySide6.QtGui import QDesktopServices, QFont, QIcon
    from PySide6.QtWidgets import (
        QApplication, QFrame, QGridLayout, QHBoxLayout, QLabel, QMainWindow,
        QMessageBox, QPlainTextEdit, QPushButton, QScrollArea, QSizePolicy,
        QVBoxLayout, QWidget, QDialog, QDialogButtonBox, QCheckBox,
    )
except ImportError:
    raise SystemExit(
        "ForgeOS Hub requires PySide6. The ForgeOS image includes the Fedora "
        "python3-pyside6 package. CLI tools remain available through forgeos."
    )

from forgeos_core import BUNDLES, plan_open


CORE_PATH = Path(__file__).resolve().with_name("forgeos_core.py")
ICON_PATH = Path("/usr/share/icons/hicolor/scalable/apps/forgeos.svg")
if not ICON_PATH.is_file():
    ICON_PATH = CORE_PATH.parents[1] / "icons/hicolor/scalable/apps/forgeos.svg"
HELP_URL = "https://docs.bazzite.gg/"

STYLESHEET = """
QMainWindow, QScrollArea, QWidget#page { background: #101718; color: #e7efeb; }
QWidget { font-family: 'Noto Sans', 'Segoe UI', sans-serif; font-size: 14px; }
QLabel { color: #e7efeb; background: transparent; }
QLabel#brand { font-size: 20px; font-weight: 700; }
QLabel#eyebrow { color: #83d8bd; font-size: 12px; font-weight: 700; }
QLabel#heroTitle { font-size: 34px; font-weight: 700; }
QLabel#subtle { color: #acbcb7; }
QLabel#cardTitle { font-size: 23px; font-weight: 700; }
QLabel#sectionTitle { font-size: 21px; font-weight: 600; }
QLabel#badge { color: #b8d8cb; background: #243933; padding: 6px 10px;
    border-radius: 9px; font-size: 11px; font-weight: 600; }
QLabel#number { color: #80d7ba; font-size: 12px; font-weight: 700; }
QFrame#hero { background: #1c302c; border: 1px solid #37574b; border-radius: 18px; }
QFrame#card, QFrame#maintenance { background: #182222; border: 1px solid #30403b;
    border-radius: 14px; }
QPushButton { background: #2b3b36; color: #e7efeb; border: 1px solid #41574d;
    border-radius: 8px; padding: 11px 15px; font-weight: 600; min-height: 18px; }
QPushButton:hover { background: #354d42; border-color: #81c9ad; }
QPushButton:pressed { background: #20372e; }
QPushButton:focus { border: 2px solid #abdcc7; padding: 10px 14px; }
QPushButton:disabled { color: #879690; background: #24312b; border-color: #304038; }
QPushButton#primary { background: #8ee0b9; color: #10271b; border-color: #8ee0b9; }
QPushButton#primary:hover { background: #b1edcd; border-color: #b1edcd; }
QPushButton#caution { color: #f4bf92; border-color: #775a43; background: #342b24; }
QPushButton#caution:hover { background: #463629; border-color: #d3a579; }
QPlainTextEdit { background: #0f1716; color: #b7cfbf; border: 1px solid #30473a;
    border-radius: 9px; padding: 12px; font-family: 'Noto Sans Mono', monospace;
    font-size: 12px; selection-background-color: #416d53; }
QScrollArea { border: none; }
QScrollBar:vertical { background: #15201a; width: 12px; margin: 0; }
QScrollBar::handle:vertical { background: #41594b; border-radius: 5px; min-height: 30px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QStatusBar { background: #18231d; color: #b5c7bc; padding: 4px 8px; }
QMessageBox, QDialog { background: #182222; color: #e7efeb; }
QCheckBox { color: #e7efeb; spacing: 12px; padding: 9px 0; }
QCheckBox::indicator { width: 22px; height: 22px; }
"""


def label(text: str, style: str | None = None, wrap: bool = True) -> QLabel:
    widget = QLabel(text)
    widget.setWordWrap(wrap)
    widget.setTextFormat(Qt.TextFormat.PlainText)
    if style:
        widget.setObjectName(style)
    return widget


class HubWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("ForgeOS Hub")
        self.resize(1100, 880)
        self.setMinimumSize(560, 600)
        if ICON_PATH.is_file():
            self.setWindowIcon(QIcon(str(ICON_PATH)))
        self.jobs: dict[str, QProcess] = {}
        self.cards: list[QFrame] = []
        self.columns = 0

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.setCentralWidget(scroll)
        page = QWidget()
        page.setObjectName("page")
        scroll.setWidget(page)
        layout = QVBoxLayout(page)
        layout.setContentsMargins(30, 26, 30, 30)
        layout.setSpacing(24)

        header = QHBoxLayout()
        header.addWidget(label("FORGE OS", "brand", False))
        header.addStretch()
        header.addWidget(label("STUDIO ALPHA · 0.3", "badge", False))
        layout.addLayout(header)

        hero = QFrame()
        hero.setObjectName("hero")
        hero_layout = QVBoxLayout(hero)
        hero_layout.setContentsMargins(26, 25, 26, 25)
        hero_layout.setSpacing(13)
        hero_layout.addWidget(label("FORGE STUDIO / YOUR PERSONAL WORKSPACE", "eyebrow"))
        hero_layout.addWidget(label("Play. Make. Keep.", "heroTitle"))
        hero_layout.addWidget(label(
            "Play a little. Make something. Keep it safe. Add the tools you want "
            "and keep your system simple.", "subtle"))
        play_actions = QHBoxLayout()
        play_actions.setSpacing(10)
        self.steam_button = self.button("Open &Steam", lambda: self.open_app("steam"), "primary")
        play_actions.addWidget(self.steam_button)
        play_actions.addWidget(self.button("&Big Picture", lambda: self.open_app("big-picture")))
        play_actions.addStretch()
        hero_layout.addLayout(play_actions)
        hero_layout.addWidget(label(
            "Big Picture opens Steam in a controller-friendly window. Dedicated Steam "
            "Gaming Mode depends on your image and hardware.", "subtle"))
        layout.addWidget(hero)

        installed = QFrame()
        installed.setObjectName("maintenance")
        installed_layout = QVBoxLayout(installed)
        installed_layout.setContentsMargins(24, 22, 24, 22)
        installed_layout.addWidget(label("Ready when you are", "sectionTitle"))
        installed_layout.addWidget(label("Included creative and utility apps. Open them without an extra download.", "subtle"))
        installed_grid = QGridLayout()
        for i, (key, title) in enumerate((("gimp", "GIMP · Photos"), ("inkscape", "Inkscape · Vectors"),
                                        ("audacity", "Audacity · Audio"), ("vlc", "VLC · Media"),
                                        ("filelight", "Filelight · Storage"), ("kate", "Kate · Code"))):
            installed_grid.addWidget(self.button(title, lambda app=key: self.open_app(app)), i // 2, i % 2)
        installed_layout.addLayout(installed_grid)
        layout.addWidget(installed)

        section_header = QVBoxLayout()
        section_header.setSpacing(6)
        section_header.addWidget(label("Make it yours", "sectionTitle"))
        section_header.addWidget(label(
            "These optional apps install from Flathub for your user. A terminal shows "
            "download sizes and asks you to confirm.", "subtle"))
        layout.addLayout(section_header)
        self.card_grid = QGridLayout()
        self.card_grid.setSpacing(16)
        for index, (key, heading, note) in enumerate((
            ("gaming", "Play", "More libraries. More ways to play."),
            ("create", "Create", "From the first sketch to the final cut."),
            ("protect", "Protect", "Give your personal files a second home."),
        ), start=1):
            self.cards.append(self.create_card(key, heading, note, index))
        self.reflow_cards(3)
        layout.addLayout(self.card_grid)

        developer_row = QHBoxLayout()
        developer_row.addWidget(label("Also building software? Add the optional VSCodium editor.", "subtle"))
        developer_row.addWidget(self.button("Developer tools", lambda: self.install_bundle("develop")))
        layout.addLayout(developer_row)

        android = QFrame()
        android.setObjectName("maintenance")
        android_layout = QVBoxLayout(android)
        android_layout.setContentsMargins(24, 24, 24, 24)
        android_layout.addWidget(label("Android, alongside your desktop", "sectionTitle"))
        android_layout.addWidget(label("Waydroid runs Android in a container. Initialize it with Bazzite's setup menu first. Android images download separately; app compatibility varies.", "subtle"))
        android_buttons = QHBoxLayout()
        android_buttons.addWidget(self.button("Set up Android", lambda: self.start_terminal(["android-setup"], "Waydroid setup requested. Choose initialization and optional components in the upstream menu.")))
        android_buttons.addWidget(self.button("Open Android", lambda: self.start_terminal(["open", "android"], "Waydroid launch requested; initialize it first if needed.")))
        android_layout.addLayout(android_buttons)
        layout.addWidget(android)

        maintenance = QFrame()
        maintenance.setObjectName("maintenance")
        maintenance_layout = QVBoxLayout(maintenance)
        maintenance_layout.setContentsMargins(24, 24, 24, 24)
        maintenance_layout.setSpacing(12)
        maintenance_layout.addWidget(label("Look after your system", "sectionTitle"))
        maintenance_layout.addWidget(label(
            "Updates use the tools provided by your base image. Rollback changes the "
            "operating system deployment; personal file backups are separate.", "subtle"))
        actions = QHBoxLayout()
        actions.addWidget(self.button("&Update system", self.update_system))
        actions.addWidget(self.button("&Rollback…", self.rollback_system, "caution"))
        actions.addWidget(self.button("&Backup guide", self.open_guide))
        actions.addWidget(self.button("&Help", self.open_help))
        maintenance_layout.addLayout(actions)
        layout.addWidget(maintenance)

        status_header = QHBoxLayout()
        status_header.addWidget(label("System at a glance", "sectionTitle"))
        status_header.addStretch()
        self.refresh_button = self.button("&Refresh", self.refresh_status)
        status_header.addWidget(self.refresh_button)
        layout.addLayout(status_header)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setAccessibleName("System status and action results")
        self.output.setMinimumHeight(185)
        self.output.setMaximumBlockCount(500)
        self.output.setPlainText("Reading local system information…")
        layout.addWidget(self.output)
        layout.addWidget(label(
            "ForgeOS is an independent community image. Built on Fedora, Universal Blue, "
            "and Bazzite; not an official release of those projects.", "subtle"))
        layout.addStretch()
        self.statusBar().showMessage("Ready · Nothing installs until you choose it")
        QTimer.singleShot(0, self.refresh_status)

    def button(self, text: str, callback, style: str | None = None) -> QPushButton:
        widget = QPushButton(text)
        widget.setCursor(Qt.CursorShape.PointingHandCursor)
        widget.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        widget.clicked.connect(lambda _checked=False: callback())
        if style:
            widget.setObjectName(style)
        return widget

    def create_card(self, key: str, heading: str, note: str, number: int) -> QFrame:
        bundle = BUNDLES[key]
        card = QFrame()
        card.setObjectName("card")
        box = QVBoxLayout(card)
        box.setContentsMargins(23, 22, 23, 22)
        box.setSpacing(10)
        box.addWidget(label("YOUR TOOLKIT", "number"))
        box.addWidget(label(heading, "cardTitle"))
        box.addWidget(label(note, "subtle"))
        box.addWidget(label(" · ".join(name for name, _app_id in bundle["apps"])))
        if key == "protect":
            box.addWidget(label(
                "After installing, choose a backup destination and schedule in Pika Backup. "
                "No backup runs until you configure one.", "subtle"))
        elif key == "develop":
            box.addWidget(label(
                "The editor is sandboxed. Development runtimes and container setup "
                "are configured separately.", "subtle"))
        box.addStretch()
        box.addWidget(self.button(f"Choose {heading.lower()} apps", lambda: self.install_bundle(key)))
        if key == "protect":
            box.addWidget(self.button("Open Pika Backup", lambda: self.open_app("backup")))
        return card

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if hasattr(self, "card_grid"):
            self.reflow_cards(1 if self.width() < 800 else (2 if self.width() < 1080 else 3))

    def reflow_cards(self, columns: int) -> None:
        if columns == self.columns:
            return
        self.columns = columns
        for card in self.cards:
            self.card_grid.removeWidget(card)
        for index, card in enumerate(self.cards):
            self.card_grid.addWidget(card, index // columns, index % columns)
        for column in range(3):
            self.card_grid.setColumnStretch(column, 1 if column < columns else 0)

    def show_error(self, message: str) -> None:
        self.statusBar().showMessage("The action could not be completed")
        QMessageBox.warning(self, "ForgeOS Hub", message)

    def require_linux(self) -> bool:
        if platform.system() == "Linux":
            return True
        self.show_error("App installation and system actions are available on a running ForgeOS Linux system.")
        return False

    def start_terminal(self, args: list[str], description: str) -> None:
        if not self.require_linux():
            return
        terminal = shutil.which("konsole")
        if not terminal:
            self.show_error("Konsole is not installed. Run the corresponding forgeos command in your terminal.")
            return
        if not CORE_PATH.is_file():
            self.show_error(f"The ForgeOS command helper is missing: {CORE_PATH}")
            return
        started, _pid = QProcess.startDetached(
            terminal, ["--hold", "-e", sys.executable, str(CORE_PATH), *args]
        )
        if not started:
            self.show_error("Could not open Konsole. No command was run.")
            return
        self.statusBar().showMessage("Terminal opened · Complete the prompts there")
        self.output.appendPlainText(f"\n{description}\nA terminal was opened. Check its output for the result.")

    def install_bundle(self, key: str) -> None:
        dialog = QDialog(self)
        dialog.setWindowTitle(f"Choose {BUNDLES[key]['title'].lower()} apps")
        dialog.setMinimumWidth(430)
        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.addWidget(label("Install only what you want", "sectionTitle"))
        layout.addWidget(label("Flatpak will show download sizes and confirm the installation in a terminal.", "subtle"))
        choices = []
        for name, app_id in BUNDLES[key]["apps"]:
            checkbox = QCheckBox(name)
            checkbox.setChecked(True)
            layout.addWidget(checkbox)
            choices.append((checkbox, app_id))
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText("Continue to install")
        def update_selection():
            buttons.button(QDialogButtonBox.StandardButton.Ok).setEnabled(any(box.isChecked() for box, _ in choices))
        for box, _ in choices:
            box.toggled.connect(update_selection)
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            selected = [app_id for box, app_id in choices if box.isChecked()]
            self.start_terminal(["install", key, "--apps", *selected], f"Install requested: {BUNDLES[key]['title']}")

    def open_guide(self) -> None:
        guide = CORE_PATH.with_name("guide.html")
        if not guide.is_file() or not QDesktopServices.openUrl(QUrl.fromLocalFile(str(guide))):
            self.show_error("The offline guide could not be opened. See the project backup and recovery documentation.")

    def update_system(self) -> None:
        self.start_terminal(["update"], "System update requested. Restart manually if the updater asks you to.")

    def rollback_system(self) -> None:
        reply = QMessageBox.question(
            self, "Prepare a system rollback?",
            "This selects the previous available operating system deployment for your next boot.\n\n"
            "It does not restore personal files or Flatpak apps. Save your work and check the "
            "terminal result before restarting. You will be asked for administrator authentication.\n\n"
            "Open a terminal to prepare the rollback?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.Cancel,
            QMessageBox.StandardButton.Cancel,
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.start_terminal(["rollback", "--confirm"], "System rollback requested. The Hub will not reboot your computer.")

    def open_app(self, action: str) -> None:
        if not self.require_linux():
            return
        if action == "backup":
            flatpak = shutil.which("flatpak")
            if not flatpak:
                self.show_error("Flatpak was not found. This action requires a running ForgeOS system.")
                return
            self.start_process("check-backup", flatpak, ["info", "org.gnome.World.PikaBackup"])
        else:
            self.launch_app(action)

    def launch_app(self, action: str) -> None:
        command = plan_open(action)[0]
        program = shutil.which(command[0])
        if not program:
            self.show_error(f"{command[0]} was not found. Steam is provided by the Bazzite base image.")
            return
        started, _pid = QProcess.startDetached(program, command[1:])
        if started:
            self.statusBar().showMessage("App launch requested")
        else:
            self.show_error(f"Could not launch {command[0]}.")

    def open_help(self) -> None:
        if not QDesktopServices.openUrl(QUrl(HELP_URL)):
            self.show_error(f"Could not open your browser. Visit {HELP_URL}")

    def refresh_status(self) -> None:
        if "status" in self.jobs:
            return
        self.refresh_button.setEnabled(False)
        self.start_job("status", ["status", "--json"])

    def start_job(self, key: str, args: list[str]) -> None:
        self.start_process(key, sys.executable, [str(CORE_PATH), *args])

    def start_process(self, key: str, program: str, args: list[str]) -> None:
        if key in self.jobs:
            self.statusBar().showMessage("That action is already running")
            return
        process = QProcess(self)
        process.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        process.setProperty("result", "")
        process.readyReadStandardOutput.connect(lambda: self.read_job_output(key))
        process.finished.connect(lambda code, _status: self.finish_job(key, code))
        process.errorOccurred.connect(lambda error: self.job_error(key, error))
        self.jobs[key] = process
        process.start(program, args)
        self.statusBar().showMessage("Reading system status…" if key == "status" else "Opening app…")

    def read_job_output(self, key: str) -> None:
        process = self.jobs.get(key)
        if process is None:
            return
        chunk = bytes(process.readAllStandardOutput()).decode("utf-8", errors="replace")
        process.setProperty("result", str(process.property("result") or "") + chunk)

    def finish_job(self, key: str, exit_code: int) -> None:
        self.read_job_output(key)
        process = self.jobs.pop(key, None)
        if process is None:
            return
        result = str(process.property("result") or "").strip()
        process.deleteLater()
        if key == "status":
            self.refresh_button.setEnabled(True)
        if key == "check-backup":
            if exit_code == 0:
                self.launch_app("backup")
            else:
                self.show_error("Pika Backup is not available. Choose 'Install protect tools', finish the "
                                "installation in the terminal, then open Pika Backup again.")
            return
        if exit_code != 0:
            self.show_error(result or f"The command exited with status {exit_code}.")
            return
        if key == "status":
            try:
                details = json.loads(result)
                self.output.setPlainText(self.format_status(details))
            except (TypeError, ValueError):
                self.output.setPlainText(result or "No system information was returned.")
            self.statusBar().showMessage("System information refreshed · Read locally, never uploaded")
        else:
            self.statusBar().showMessage("App command finished")
            if result:
                self.output.appendPlainText("\n" + result)

    def job_error(self, key: str, error: QProcess.ProcessError) -> None:
        if error != QProcess.ProcessError.FailedToStart:
            return
        process = self.jobs.pop(key, None)
        if process is None:
            return
        reason = process.errorString()
        process.deleteLater()
        if key == "status":
            self.refresh_button.setEnabled(True)
        self.show_error(f"Could not start the ForgeOS helper: {reason}")

    @staticmethod
    def format_status(details: dict) -> str:
        lines = []
        for key, value in details.items():
            if isinstance(value, dict):
                lines.append(f"{key.replace('_', ' ').title()}:")
                for name, item in value.items():
                    if isinstance(item, bool):
                        item = "available" if item else "not found"
                    lines.append(f"  {name}: {item}")
            else:
                lines.append(f"{key.replace('_', ' ').title()}: {value}")
        return "\n".join(lines)

    def closeEvent(self, event) -> None:
        # Only read-only status/availability probes are owned by this window.
        # Detached apps and terminal work survive closing the Hub.
        for job in list(self.jobs.values()):
            job.blockSignals(True)
            job.kill()
            job.waitForFinished(1000)
        self.jobs.clear()
        event.accept()


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("ForgeOS Hub")
    app.setOrganizationName("ForgeOS")
    app.setStyle("Fusion")
    app.setFont(QFont("Noto Sans", 10))
    app.setStyleSheet(STYLESHEET)
    window = HubWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
