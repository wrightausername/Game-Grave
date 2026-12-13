"""The sidebar's Update button, like CB Studio's (owner, 2026-12-13: "I want an update button like my CB studio on game grave").

A "⟳ Update" entry sits in the sidebar above Collapse, with this build's date under it. Clicking it checks GitHub for a
newer preview build; when there is one, ONE confirmation covers everything: download, SHA-256 check (the Updater's own
code), then Game Grave closes, the installer runs and Game Grave opens again (`update_install`, unchanged script). Quiet
checks run 20 seconds after start and every 3 hours, never while a game runs, and only once the key is set up; a newer
build turns the entry crimson, "Update ready". Nothing downloads or installs without that one OK.

Preview builds are private draft releases on a public repository, and GitHub shows drafts only to keys that can write to
it, so the one-time key needs Contents: Read and write on Game-Grave. Game Grave only reads releases with it. It is kept
encrypted for this Windows account (`gg_updater.save_token`, DPAPI), where GameGrave-Updater.exe finds it too.
"""
from __future__ import annotations

import os
import threading

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (QDialog, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget)

from gg_desktop import build_stamp
from gg_desktop import update_install_core as core

FIRST_CHECK_MS = 20 * 1000
STYLE = """
QLabel#navBuild { color: #6F7C8A; font-size: 11px; background: transparent; padding-left: 45px; }
QLabel#navBuild[ready="true"] { color: #FF8593; }
"""


def _up():
    from updater import gg_updater
    return gg_updater


def my_tag():
    """This build's name: stamped into the build, else what the Updater or a previous in-app update recorded."""
    if build_stamp.TAG:
        return build_stamp.TAG
    try:
        return str(_up().read_state().get("installed_tag") or "")
    except Exception:
        return ""


def my_when():
    return core.when_text(build_stamp.BUILT) if build_stamp.BUILT else ""


def state(window):
    st = getattr(window, "_app_update", None)
    if st is None:
        st = window._app_update = {"result": None, "busy": False, "checking": False}
    return st


# ------------------------------------------------------------------ checking (background thread, polled by a timer)
def check_now(token=None):
    """One look at GitHub. Returns {status, release, message}; status is update / current / unknown / none / needs_key /
    error. Never raises."""
    up = _up()
    token = up.find_token() if token is None else token
    if not token:
        return {"status": "needs_key", "release": None, "message": "Set up the update key once (about a minute)."}
    try:
        release = up.pick_release(up.list_releases(token))
    except Exception as problem:
        text = str(problem) or type(problem).__name__
        if "did not allow" in text:
            return {"status": "needs_key", "release": None,
                    "message": "GitHub didn't accept the update key (it may have run out). Set up a new one."}
        return {"status": "error", "release": None, "message": text}
    if release is None:
        return {"status": "needs_key", "release": None,
                "message": "The key can't see the preview builds. They are drafts, so the key needs Contents set to "
                           "Read and write on Game-Grave."}
    return {"status": core.verdict(release["tag"], my_tag()), "release": release, "message": ""}


def _in_background(window, fn, done):
    box = {}

    def work():
        try:
            box["r"] = fn()
        except Exception as problem:            # check_now never raises; this is only a safety net
            box["r"] = {"status": "error", "release": None, "message": str(problem)}
    threading.Thread(target=work, daemon=True).start()
    timer = QTimer(window)
    timer.setInterval(300)

    def poll():
        if "r" in box:
            timer.stop()
            timer.deleteLater()
            done(box["r"])
    timer.timeout.connect(poll)
    timer.start()


def _game_running(window):
    tracker = getattr(window, "_games_tracker", None)
    try:
        return bool(tracker and tracker.ledger.active)
    except Exception:
        return False


def quiet_check(window):
    """Start-up and every 3 hours: no pop-ups, only the sidebar entry changes. Skipped while a game runs, while
    already busy, and before the key is set up (nothing to ask GitHub with)."""
    st = state(window)
    if st["busy"] or st["checking"] or _game_running(window) or not _up().find_token():
        return False
    st["checking"] = True

    def done(result):
        st["checking"] = False
        if result["status"] != "error":           # a failed quiet check leaves the last answer showing
            st["result"] = result
        paint(window)
    _in_background(window, check_now, done)
    return True


# ------------------------------------------------------------------ the sidebar entry
class UpdateBlock(QWidget):
    """The Update entry and the build line under it. Collapses with the sidebar."""

    def __init__(self, window):
        super().__init__()
        from gg_desktop import nav_rail
        self.setObjectName("navPinned")
        self.setStyleSheet(nav_rail.STYLE + STYLE)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 2)
        lay.setSpacing(0)
        self.item = nav_rail.NavItem("Update", ("Settings",), lambda _e: update_now(window))
        self.item.set_active = lambda _a: None
        self.item.setAccessibleName("Update Game Grave")
        lay.addWidget(self.item)
        self.build = QLabel("")
        self.build.setObjectName("navBuild")
        lay.addWidget(self.build)

    def set_collapsed(self, collapsed):
        self.item.set_collapsed(collapsed)
        self.build.setVisible(not collapsed)


def paint(window, words=None):
    block = getattr(window, "nav_update", None)
    if block is None:
        return
    from gg_desktop import nav_rail
    from gg_desktop.reference_widgets import icon
    st = state(window)
    result = st["result"] or {}
    ready = result.get("status") == "update"
    release = result.get("release") or {}
    if words:
        title, symbol = words, "download"
    elif st["checking"] and st.get("manual"):
        title, symbol = "Checking…", "refresh"
    elif ready:
        title, symbol = "Update ready", "download"
    elif result.get("status") == "needs_key":
        title, symbol = "Update (set up once)", "refresh"
    else:
        title, symbol = "Update", "refresh"
    item = block.item
    item.title.setText(title)
    item.symbol = symbol
    colour = "#FF5A6B" if ready or words else "#AEB8C3"
    item.glyph.setPixmap(icon(symbol, colour, 20).pixmap(20, 20))
    item.setProperty("active", bool(ready or words))
    item.title.setProperty("active", bool(ready or words))
    item.mark.setProperty("active", bool(ready))
    nav_rail._restyle(item, item.title, item.mark)
    mine = my_when()
    line = ("Build " + mine) if mine else ("Build " + my_tag().replace("preview-run-", "") if my_tag() else
                                           "Build not recorded")
    if ready and release.get("created"):
        line = "New: " + core.when_text(release["created"])
    block.build.setText(line)
    block.build.setProperty("ready", ready)
    nav_rail._restyle(block.build)
    tip = {"update": f"A newer build is out ({core.when_text(release.get('created', ''))}). Click to install it: one OK, "
                     "then Game Grave closes, updates and opens again.",
           "current": "You have the newest build. Click to check again.",
           "needs_key": "Click to set up updates once (about a minute). Then Game Grave tells you when a new build is "
                        "out and installs it with one click."}.get(result.get("status"),
                                                                     "Check for a newer Game Grave build and install it.")
    item.setToolTip(tip + (f"\nThis build: {mine}." if mine else ""))


def install(window):
    """Called once from the window: put the entry above Collapse and start the quiet checks."""
    collapse = getattr(window, "nav_collapse_button", None)
    if collapse is None or getattr(window, "nav_update", None) is not None:
        return
    layout = collapse.parentWidget().layout()
    block = UpdateBlock(window)
    layout.insertWidget(layout.indexOf(collapse), block)
    window.nav_update = block
    window.nav_extra_items = list(getattr(window, "nav_extra_items", [])) + [block]
    block.set_collapsed(getattr(window, "nav_collapsed", False))
    paint(window)
    if getattr(window, "reference_preview", False) or os.environ.get("GAME_GRAVE_UPDATE_CHECK") == "0":
        return
    QTimer.singleShot(FIRST_CHECK_MS, lambda: quiet_check(window))
    timer = QTimer(window)
    timer.setInterval(core.CHECK_HOURS * 3600 * 1000)
    timer.timeout.connect(lambda: quiet_check(window))
    timer.start()
    window._app_update_timer = timer


# ------------------------------------------------------------------ the click
def update_now(window):
    st = state(window)
    if st["busy"]:
        window.info("Already updating", "The update is downloading. Game Grave closes and installs it when it's done.")
        return
    if st["checking"]:
        return
    if not _up().find_token():
        ask_key(window, "Set up updates once and Game Grave can install new builds with one click.")
        return
    st["checking"], st["manual"] = True, True
    paint(window)

    def done(result):
        st["checking"], st["manual"] = False, False
        st["result"] = result if result["status"] != "error" else st["result"]
        paint(window)
        answer(window, result)
    _in_background(window, check_now, done)


def answer(window, result):
    status = result["status"]
    if status == "needs_key":
        ask_key(window, result["message"])
    elif status == "error":
        window.error("Couldn't check for updates", result["message"] + "\n\nCheck your internet and try again.")
    elif status == "none":
        window.info("No builds found", "GitHub has no preview build with an installer yet.")
    elif status == "current":
        when = my_when() or core.when_text(result["release"]["created"])
        window.info("You're up to date", f"You have the newest build ({when})." if when else "You have the newest build.")
    else:
        go(window, result["release"], known=status == "update")


def go(window, release, known=True):
    """One OK, then download, check, close, install and reopen."""
    if window.scanning or window.cleaning:
        window.info("Game Grave is busy", "Finish the current scan or clean-up first, then click Update again.")
        return False
    when = core.when_text(release.get("created", ""))
    if not window.confirm("Update Game Grave?", core.update_question(when, release["setup"]["size"] / 1048576, known)):
        paint(window)
        return False
    from gg_desktop import update_install
    st = state(window)
    st["busy"] = True
    paint(window, "Downloading…")

    def moved(percent, _words):
        paint(window, f"Downloading {percent}%")

    def verified():
        st["busy"] = False
        paint(window, "Installing…")
        if not update_install.install_now(window, ask=False, source="Update button"):
            paint(window)

    def failed_guard():
        if not getattr(window, "_update_busy", False) and st["busy"]:
            st["busy"] = False                       # the download failed (app.job showed why); the next click retries
            paint(window)
    update_install.download(window, release, then=verified, source="Update button", progress=moved)
    watch = QTimer(window)
    watch.setInterval(1000)
    watch.timeout.connect(lambda: (failed_guard(), None if st["busy"] else watch.stop()))
    watch.start()
    return True


# ------------------------------------------------------------------ the one-time key
def ask_key(window, why=""):
    """Like CB Studio's "Turn on automatic updates": GitHub's form opens filled in; paste the key; it's checked first."""
    from PySide6.QtCore import QUrl
    from PySide6.QtGui import QDesktopServices
    dialog = QDialog(window)
    dialog.setWindowTitle("Turn on updates")
    dialog.setMinimumWidth(500)
    lay = QVBoxLayout(dialog)
    text = QLabel(
        ("<p>" + why + "</p>" if why else "") +
        "<b>One-time setup, about a minute.</b> After this, Game Grave tells you when a new build is out and installs it "
        "with one click.<br><br>"
        "1. Click <b>Open GitHub</b>. The form comes filled in.<br>"
        "2. Under <b>Repository access</b> pick <b>Only select repositories</b> and choose <b>Game-Grave</b>.<br>"
        "3. Check that <b>Contents</b> says <b>Read and write</b>, then click <b>Generate token</b> and copy it.<br>"
        "4. Paste it below and click <b>Turn on</b>.<br><br>"
        "<span style='color:#9aa6b2'>Why write: your builds are private drafts, and GitHub only shows drafts to keys that "
        "can write to the repository. Game Grave only reads the releases with it. The key stays on this PC, encrypted "
        "for your Windows account, and lasts a year; the Update button asks for a new one when it runs out.</span>")
    text.setWordWrap(True)
    text.setTextFormat(Qt.RichText)
    lay.addWidget(text)
    opener = QPushButton("Open GitHub")
    opener.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(core.TOKEN_URL)))
    lay.addWidget(opener, 0, Qt.AlignLeft)
    key = QLineEdit()
    key.setEchoMode(QLineEdit.Password)
    key.setPlaceholderText("Paste the key here (starts with github_pat_)")
    key.setAccessibleName("GitHub update key")
    lay.addWidget(key)
    status = QLabel("")
    status.setWordWrap(True)
    lay.addWidget(status)
    row = QHBoxLayout()
    later = QPushButton("Not now")
    later.clicked.connect(dialog.reject)
    row.addWidget(later)
    row.addStretch(1)
    turn_on = QPushButton("Turn on")
    turn_on.setDefault(True)
    row.addWidget(turn_on)
    lay.addLayout(row)
    window._update_key_dialog = dialog

    def finished(result, value):
        turn_on.setEnabled(True)
        if result["status"] == "needs_key":
            status.setText(result["message"].replace("the update key", "that key") +
                           " Make sure Game-Grave is picked under Repository access.")
            return
        if result["status"] == "error":
            status.setText("Couldn't reach GitHub: " + result["message"] + " Check your internet and try again.")
            return
        _up().save_token(value)
        from core import log_event
        try:
            log_event("update_key", "Set up the key for Game Grave updates", source="Update button")
        except Exception:
            pass
        dialog.accept()
        state(window)["result"] = result
        paint(window)
        answer(window, result)

    def check():
        value = key.text().strip()
        if not value:
            status.setText("Paste the key first.")
            return
        status.setText("Checking with GitHub…")
        turn_on.setEnabled(False)
        _in_background(window, lambda: check_now(value), lambda r: finished(r, value))
    turn_on.clicked.connect(check)
    key.returnPressed.connect(check)
    dialog.open()
    return dialog
