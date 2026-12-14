"""The sidebar's Update button, like CB Studio's (owner, 2026-12-13: "I want an update button like my CB studio on game
grave"; 2026-12-14: "do all", to making updates less of a nightmare).

A "⟳ Update" entry sits in the sidebar above Collapse, with this build's date under it. Clicking it checks GitHub. A newer
build gets ONE question that lists what's new and offers "Update now" (download, SHA-256 check, Game Grave closes, the
installer runs, Game Grave reopens) or "When I close Game Grave" (download now, install after Game Grave quits, no reopen).
Quiet checks run 20 seconds after start and every 3 hours, never while a game runs; a newer build turns the entry crimson,
"Update ready". Right-click the entry for: Check now, What's new in this build, Go back to the build before.

Builds are published as normal (pre)releases on the public repository, so no key is needed. A GitHub key stays optional
(right-click > Use a GitHub key) for when GitHub's 60 checks an hour are used up; it is kept encrypted for this Windows
account (`gg_updater.save_token`, DPAPI), where GameGrave-Updater.exe finds it too. Once after an update, "What's new" shows
the notes stamped into the build (`build_stamp.NOTES`).
"""
from __future__ import annotations

import os
import threading

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (QDialog, QHBoxLayout, QLabel, QLineEdit, QMenu, QMessageBox, QPushButton, QVBoxLayout,
                               QWidget)

from gg_desktop import build_stamp
from gg_desktop import update_install_core as core

FIRST_CHECK_MS = 20 * 1000
SEEN_KEY = "whats_new_seen"            # the last build whose notes were shown (or skipped on a first install)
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
        st = window._app_update = {"result": None, "busy": False, "checking": False, "on_close": None}
    return st


# ------------------------------------------------------------------ asking GitHub (background thread, polled by a timer)
def _releases(token):
    """Every published build, newest first, as pick_release results. A key that GitHub refuses is dropped and the
    question asked again without it (builds are public)."""
    up = _up()
    try:
        raw = up.list_releases(token)
    except up.UpdaterError as problem:
        if token and "did not allow" in str(problem):
            raw = up.list_releases("")
        else:
            raise
    found = [up.pick_release([item]) for item in raw]
    return [r for r in found if r and not r.get("draft")] or [r for r in found if r]


def check_now(token=None):
    """One look at GitHub. Returns {status, release, message, releases}; status is update / current / unknown / none /
    error. Never raises."""
    token = _up().find_token() if token is None else token
    try:
        releases = _releases(token)
    except Exception as problem:
        text = str(problem) or type(problem).__name__
        return {"status": "error", "release": None, "message": text, "releases": []}
    newest = max(releases, key=lambda r: (core.run_number(r["tag"]) or 0, r["created"]), default=None)
    if newest is None:
        return {"status": "none", "release": None, "message": "No build with an installer is published yet.",
                "releases": []}
    return {"status": core.verdict(newest["tag"], my_tag()), "release": newest, "message": "", "releases": releases}


def _in_background(window, fn, done):
    box = {}

    def work():
        try:
            box["r"] = fn()
        except Exception as problem:            # check_now never raises; this is only a safety net
            box["r"] = {"status": "error", "release": None, "message": str(problem), "releases": []}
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
    """Start-up and every 3 hours: no pop-ups, only the sidebar entry changes. Skipped while a game runs or while
    already busy."""
    st = state(window)
    if st["busy"] or st["checking"] or st["on_close"] or _game_running(window):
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
    """The Update entry and the build line under it. Collapses with the sidebar; right-click for more."""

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
        self.item.setContextMenuPolicy(Qt.CustomContextMenu)
        self.item.customContextMenuRequested.connect(lambda pos: menu(window).exec(self.item.mapToGlobal(pos)))
        lay.addWidget(self.item)
        self.build = QLabel("")
        self.build.setObjectName("navBuild")
        lay.addWidget(self.build)

    def set_collapsed(self, collapsed):
        self.item.set_collapsed(collapsed)
        self.build.setVisible(not collapsed)


def menu(window):
    """Right-click on Update."""
    st = state(window)
    m = QMenu(window)
    m.addAction("Check for updates now", lambda: update_now(window))
    m.addAction("What's new in this build", lambda: whats_new(window, force=True))
    m.addAction("Go back to the build before…", lambda: go_back(window))
    if st["on_close"]:
        m.addAction("Install now instead of when I close", lambda: install_pending_now(window))
        m.addAction("Don't install when I close", lambda: cancel_on_close(window))
    m.addSeparator()
    m.addAction("Use a GitHub key (only if checks are refused)…", lambda: ask_key(window))
    window._update_menu = m
    return m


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
    waiting = st["on_close"]
    if words:
        title, symbol = words, "download"
    elif waiting:
        title, symbol = "Installs when you close", "download"
    elif st["checking"] and st.get("manual"):
        title, symbol = "Checking…", "refresh"
    elif ready:
        title, symbol = "Update ready", "download"
    else:
        title, symbol = "Update", "refresh"
    item = block.item
    item.title.setText(title)
    item.symbol = symbol
    hot = bool(ready or words or waiting)
    item.glyph.setPixmap(icon(symbol, "#FF5A6B" if hot else "#AEB8C3", 20).pixmap(20, 20))
    item.setProperty("active", hot)
    item.title.setProperty("active", hot)
    item.mark.setProperty("active", bool(ready and not waiting))
    nav_rail._restyle(item, item.title, item.mark)
    mine = my_when()
    line = ("Build " + mine) if mine else ("Build " + my_tag().replace("preview-run-", "") if my_tag() else
                                           "Build not recorded")
    if (ready or waiting) and release.get("created"):
        line = "New: " + core.when_text(release["created"])
    block.build.setText(line)
    block.build.setProperty("ready", bool(ready or waiting))
    nav_rail._restyle(block.build)
    if waiting:
        tip = "The new build is downloaded and checked. It installs after you quit Game Grave. Right-click to install now."
    else:
        tip = {"update": f"A newer build is out ({core.when_text(release.get('created', ''))}). Click to see what's new "
                         "and install it.",
               "current": "You have the newest build. Click to check again."}.get(
            result.get("status"), "Check for a newer Game Grave build and install it.")
    item.setToolTip(tip + (f"\nThis build: {mine}." if mine else "") + "\nRight-click for What's new and Go back.")


def install(window):
    """Called once from the window: put the entry above Collapse, start the quiet checks, show What's new once."""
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
    from PySide6.QtWidgets import QApplication
    QApplication.instance().aboutToQuit.connect(lambda: _install_on_quit(window))
    if getattr(window, "reference_preview", False) or os.environ.get("GAME_GRAVE_UPDATE_CHECK") == "0":
        return
    QTimer.singleShot(4000, lambda: whats_new(window))
    QTimer.singleShot(FIRST_CHECK_MS, lambda: quiet_check(window))
    timer = QTimer(window)
    timer.setInterval(core.CHECK_HOURS * 3600 * 1000)
    timer.timeout.connect(lambda: quiet_check(window))
    timer.start()
    window._app_update_timer = timer


# ------------------------------------------------------------------ What's new
def whats_new(window, force=False):
    """Once after an update (the build changed since the last one seen), or on demand from the menu. A first install
    only records the build: the welcome tour covers that."""
    tag, notes = build_stamp.TAG, build_stamp.NOTES.strip()
    seen = str(window.settings.get(SEEN_KEY) or "")
    if not force:
        if not tag or seen == tag:
            return False
        window.settings = dict(window.settings, **{SEEN_KEY: tag})
        try:
            import core as gg_core
            gg_core.save_settings(window.settings)
        except Exception:
            pass
        if not seen or not notes:
            return False
    text = (f"You're on the build from {my_when()}.\n\n" if my_when() else "") + \
        (notes or "This copy of Game Grave has no notes (it wasn't made by the Windows build).")
    box = QMessageBox(QMessageBox.Information, "What's new in Game Grave", text, QMessageBox.Ok, window)
    box.setTextInteractionFlags(Qt.TextSelectableByMouse)
    window._whats_new_box = box
    box.open()
    return True


# ------------------------------------------------------------------ the click
def update_now(window):
    st = state(window)
    if st["busy"]:
        window.info("Already updating", "The update is downloading. Game Grave installs it when it's done.")
        return
    if st["on_close"]:
        if window.confirm("Install now?", "The new build is downloaded and checked, waiting for you to quit Game Grave. "
                                          "Install it now instead? Game Grave closes, updates and opens again."):
            install_pending_now(window)
        return
    if st["checking"]:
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
    if status == "error":
        window.error("Couldn't check for updates", result["message"] + "\n\nCheck your internet and try again.")
    elif status == "none":
        window.info("No builds found", "GitHub has no Game Grave build with an installer yet.")
    elif status == "current":
        when = my_when() or core.when_text(result["release"]["created"])
        window.info("You're up to date", f"You have the newest build ({when})." if when else "You have the newest build.")
    else:
        go(window, result["release"], known=status == "update")


def choose(window, title, text):
    """Update now / When I close Game Grave / Not now. Returns 'now', 'close' or None."""
    box = QMessageBox(QMessageBox.Question, title, text, QMessageBox.NoButton, window)
    now = box.addButton("Update now", QMessageBox.AcceptRole)
    later = box.addButton("When I close Game Grave", QMessageBox.ActionRole)
    box.addButton("Not now", QMessageBox.RejectRole)
    box.setDefaultButton(now)
    box.exec()
    clicked = box.clickedButton()
    return "now" if clicked is now else "close" if clicked is later else None


def go(window, release, known=True, question=None, title="Update Game Grave?"):
    """One question, then download and check; install now (close, install, reopen) or after Game Grave quits."""
    if window.scanning or window.cleaning:
        window.info("Game Grave is busy", "Finish the current scan or clean-up first, then click Update again.")
        return False
    when = core.when_text(release.get("created", ""))
    text = question or core.update_question(when, release["setup"]["size"] / 1048576, known, release.get("notes", ""))
    pick = choose(window, title, text + "\n\n\"When I close Game Grave\" downloads it now and installs it after you "
                                        "quit, without opening Game Grave again.")
    if pick is None:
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
        if pick == "close":
            st["on_close"] = release
            paint(window)
            window.status.setText("The new build is ready. It installs when you quit Game Grave.")
            return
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


def install_pending_now(window):
    from gg_desktop import update_install
    state(window)["on_close"] = None
    paint(window, "Installing…")
    if not update_install.install_now(window, ask=False, source="Update button"):
        paint(window)


def cancel_on_close(window):
    state(window)["on_close"] = None
    paint(window)
    window.status.setText("The downloaded build won't be installed when you quit. Click Update to install it later.")


def _install_on_quit(window):
    """Game Grave is quitting with a build waiting: start the same verified installer script, without reopening."""
    st = state(window)
    if not st.get("on_close"):
        return
    st["on_close"] = None
    from gg_desktop import update_install
    try:
        update_install.install_now(window, ask=False, source="Update button (on close)", reopen=False, quit=False)
    except Exception:
        pass


# ------------------------------------------------------------------ roll back
def go_back(window):
    """Install the build before this one (the newest published build older than this one)."""
    st = state(window)
    if st["busy"] or st["checking"]:
        return
    if not my_tag():
        window.info("Can't tell which build this is", "This copy of Game Grave doesn't know its build, so Game Grave "
                                                      "can't pick the one before it.")
        return
    st["checking"], st["manual"] = True, True
    paint(window)

    def done(result):
        st["checking"], st["manual"] = False, False
        paint(window)
        if result["status"] == "error":
            window.error("Couldn't reach GitHub", result["message"])
            return
        before = core.previous_release(result.get("releases") or [], my_tag())
        if before is None:
            window.info("No earlier build", "There's no published build older than this one.")
            return
        when = core.when_text(before.get("created", ""))
        question = (f"Go back to the build from {when} ({before['setup']['size'] / 1048576:.0f} MB)?\n\n"
                    "Use this if the newest build broke something. Game Grave downloads that build, checks it against its "
                    "SHA-256, and installs it over this one. Your games, mods, captures and Game Grave's settings and "
                    "history are kept. The Update button offers the newest build again whenever you want it.")
        go(window, before, question=question, title="Go back a build?")
    _in_background(window, check_now, done)


# ------------------------------------------------------------------ an optional key
def ask_key(window, why=""):
    """Only needed if GitHub refuses the checks (60 an hour without a key). GitHub's form opens filled in."""
    from PySide6.QtCore import QUrl
    from PySide6.QtGui import QDesktopServices
    dialog = QDialog(window)
    dialog.setWindowTitle("Use a GitHub key")
    dialog.setMinimumWidth(500)
    lay = QVBoxLayout(dialog)
    text = QLabel(
        ("<p>" + why + "</p>" if why else "") +
        "<b>Optional.</b> Updates work without a key. GitHub allows 60 checks an hour without one, which is plenty; a "
        "key only helps if checks are ever refused.<br><br>"
        "1. Click <b>Open GitHub</b>. The form comes filled in (read only).<br>"
        "2. Click <b>Generate token</b> and copy it.<br>"
        "3. Paste it below and click <b>Use this key</b>.<br><br>"
        "<span style='color:#9aa6b2'>The key stays on this PC, encrypted for your Windows account. Remove it any time "
        "from here.</span>")
    text.setWordWrap(True)
    text.setTextFormat(Qt.RichText)
    lay.addWidget(text)
    opener = QPushButton("Open GitHub")
    opener.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(core.TOKEN_URL)))
    lay.addWidget(opener, 0, Qt.AlignLeft)
    key = QLineEdit()
    key.setEchoMode(QLineEdit.Password)
    key.setPlaceholderText("Paste the key here (starts with github_pat_)")
    key.setAccessibleName("GitHub key")
    lay.addWidget(key)
    status = QLabel("")
    status.setWordWrap(True)
    lay.addWidget(status)
    row = QHBoxLayout()
    later = QPushButton("Close")
    later.clicked.connect(dialog.reject)
    row.addWidget(later)
    if _up().find_token():
        remove = QPushButton("Remove the key")
        remove.clicked.connect(lambda: (_up().forget_token(), status.setText("Removed. Updates keep working without it."),
                                        remove.setEnabled(False)))
        row.addWidget(remove)
    row.addStretch(1)
    use = QPushButton("Use this key")
    use.setDefault(True)
    row.addWidget(use)
    lay.addLayout(row)
    window._update_key_dialog = dialog

    def finished(result, value):
        use.setEnabled(True)
        if result["status"] == "error":
            status.setText("GitHub didn't accept that key, or couldn't be reached: " + result["message"])
            return
        _up().save_token(value)
        dialog.accept()
        window.status.setText("GitHub key saved. Updates use it from now on.")

    def check():
        value = key.text().strip()
        if not value:
            status.setText("Paste the key first.")
            return
        status.setText("Checking with GitHub…")
        use.setEnabled(False)

        def strict():                 # no fallback to no key here: the key itself must work
            up = _up()
            try:
                up.list_releases(value)
                return {"status": "current", "release": None, "message": "", "releases": []}
            except Exception as problem:
                return {"status": "error", "release": None, "message": str(problem), "releases": []}
        _in_background(window, strict, lambda r: finished(r, value))
    use.clicked.connect(check)
    key.returnPressed.connect(check)
    dialog.open()
    return dialog
