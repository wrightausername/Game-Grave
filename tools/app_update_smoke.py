"""Native Qt check of the sidebar Update button (owner, 2026-12-13: "I want an update button like my CB studio on game
grave"). GitHub, the download and the installer are faked; everything else is the real window."""
from __future__ import annotations

import argparse
from contextlib import ExitStack
import os
from pathlib import Path
import sys
import tempfile
import time
from unittest.mock import patch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("_ci_temp"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if sys.platform.startswith("linux"):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    os.environ["GAME_GRAVE_UPDATE_CHECK"] = "0"           # no timers: the checks below are started by hand
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from PySide6.QtCore import QCoreApplication, QEvent
    from PySide6.QtWidgets import QApplication, QLineEdit, QPushButton
    import core
    from gg_desktop import app_update, build_stamp, update_install
    from gg_desktop.app import CrimsonWindow
    from updater import gg_updater as up

    app = QApplication.instance() or QApplication([])

    def settle(ms=50):
        end = time.time() + ms / 1000
        while True:
            app.processEvents()
            QCoreApplication.sendPostedEvents(None, QEvent.DeferredDelete)
            if time.time() >= end:
                break
            time.sleep(0.01)

    def wait_for(test, seconds=5):
        end = time.time() + seconds
        while time.time() < end:
            settle(30)
            if test():
                return
        raise AssertionError("timed out")

    newer = {"tag": "preview-run-60000000000", "created": "2026-12-13T15:00:00Z", "name": "x", "draft": True,
             "setup": {"url": "https://api.github.com/x", "size": 285 * 1048576}, "sum": {"url": "https://api.github.com/y"}}

    with tempfile.TemporaryDirectory(prefix="GG-update-") as temp:
        root = Path(temp)
        stack = ExitStack()
        for target, options in (
            ("core.config_dir", dict(return_value=root / "Config")),
            ("gg_desktop.recovery_screens.get_records", dict(return_value=[])),
            ("gg_desktop.recovery_screens.get_activity", dict(return_value=[])),
            ("gg_desktop.undo_page.get_records", dict(return_value=[])),
            ("gg_desktop.undo_page.get_activity", dict(return_value=[])),
            ("gg_desktop.assistant_page.get_records", dict(return_value=[])),
            ("gg_desktop.assistant_page.get_activity", dict(return_value=[])),
            ("gg_desktop.settings_page.get_records", dict(return_value=[])),
            ("gg_desktop.tools_page.get_activity", dict(return_value=[])),
            ("gg_desktop.ready_room_services.config_dir", dict(return_value=root / "Preferences")),
            ("gg_desktop.game_artwork.artwork_dir", dict(return_value=root / "Artwork")),
            ("gg_desktop.game_artwork._request", dict(side_effect=AssertionError("No automatic network"))),
            ("updater.gg_updater.state_dir", dict(return_value=root / "Updater")),
        ):
            stack.enter_context(patch(target, **options))
        stack.enter_context(patch.object(build_stamp, "TAG", "preview-run-50000000000"))
        stack.enter_context(patch.object(build_stamp, "BUILT", "2026-12-12T22:40:00Z"))
        stack.enter_context(patch.dict(os.environ, {"GG_UPDATE_TOKEN": "", "GITHUB_TOKEN": "", "GH_TOKEN": ""}))
        with stack:
            core.save_settings(core.default_settings())
            window = CrimsonWindow()
            window.show()
            window.resize(1280, 760)
            window.navigate("Overview")
            settle(200)
            block = window.nav_update
            item = block.item

            # Placement: in the pinned bottom group, just above Collapse, with this build's date under it.
            lay = window.nav_collapse_button.parentWidget().layout()
            assert lay.indexOf(block) == lay.indexOf(window.nav_collapse_button) - 1, "right above Collapse"
            assert item.title.text() == "Update" and block.build.text() == "Build " + \
                app_update.core.when_text("2026-12-12T22:40:00Z"), block.build.text()
            assert item.isVisible() and block.build.isVisible()
            window.grab().save(str(args.output / "update-sidebar-idle.png"))

            # No key: a quiet check does nothing; a click opens the one-time setup like CB Studio's.
            assert app_update.quiet_check(window) is False, "no key, nothing to ask GitHub with"
            opened = []
            with patch("PySide6.QtGui.QDesktopServices.openUrl", side_effect=lambda url: opened.append(url.toString())):
                item.click()
                settle(100)
                dialog = window._update_key_dialog
                assert dialog.isVisible()
                next(b for b in dialog.findChildren(QPushButton) if b.text() == "Open GitHub").click()
                assert opened and "contents=write" in opened[0] and "Game+Grave+updates" in opened[0], opened
                dialog.grab().save(str(args.output / "update-key-setup.png"))
                box = dialog.findChild(QLineEdit)
                turn_on = next(b for b in dialog.findChildren(QPushButton) if b.text() == "Turn on")
                # A key that can't see the drafts is refused with the reason, and nothing is saved.
                with patch.object(up, "list_releases", return_value=[]):
                    box.setText("github_pat_readonly")
                    turn_on.click()
                    status_line = dialog.findChildren(type(item.title))[-1]
                    wait_for(lambda: "can't see the preview builds" in status_line.text() and turn_on.isEnabled())
                assert up.find_token() == "", "a refused key is not kept"
                # A good key: saved, then it answers straight away (here: up to date).
                infos = []
                with patch.object(up, "list_releases", return_value=[1]), \
                     patch.object(up, "pick_release", return_value=dict(newer, tag="preview-run-50000000000")), \
                     patch.object(window, "info", side_effect=lambda t, m: infos.append((t, m))):
                    box.setText("github_pat_good")
                    turn_on.click()
                    wait_for(lambda: infos)
                assert up.find_token() == "github_pat_good"
                assert infos[0][0] == "You're up to date", infos
                assert not dialog.isVisible()

            # A quiet check finds a newer build: the entry turns crimson, "Update ready", the new build's date under it.
            with patch.object(up, "list_releases", return_value=[1]), patch.object(up, "pick_release", return_value=newer):
                assert app_update.quiet_check(window) is True
                wait_for(lambda: item.title.text() == "Update ready")
            assert block.build.text().startswith("New: "), block.build.text()
            assert item.property("active") is True and "newer build" in item.toolTip()
            window.grab().save(str(args.output / "update-sidebar-ready.png"))

            # Skipped while a game runs.
            class Ledger:
                active = {"x": 1}
            window._games_tracker = type("T", (), {"ledger": Ledger()})()
            assert app_update.quiet_check(window) is False, "never while a game runs"
            window._games_tracker = None

            # Collapsing the sidebar hides the words and the build line, like every entry.
            from gg_desktop import nav_rail
            nav_rail.set_collapsed(window, True, remember=False)
            settle(100)
            assert not item.title.isVisible() and not block.build.isVisible()
            nav_rail.set_collapsed(window, False, remember=False)
            settle(100)
            assert item.title.isVisible() and block.build.isVisible()

            # One click, ONE question, then download (faked) with progress on the entry, then install without asking again.
            asked, installed = [], []

            def fake_download(win, release, then=None, source="", progress=None):
                assert source == "Update button" and release["tag"] == newer["tag"]
                win._update_busy = True
                progress(40, "Downloading")
                assert item.title.text() == "Downloading 40%", item.title.text()
                win._update_ready = (str(root / "setup.exe"), release["tag"])
                win._update_busy = False
                then()

            def fake_install(win, ask=True, source=""):
                assert ask is False and source == "Update button", "the one OK already covered installing"
                installed.append(True)
                return True
            with patch.object(up, "list_releases", return_value=[1]), patch.object(up, "pick_release", return_value=newer), \
                 patch.object(window, "confirm", side_effect=lambda t, m, **k: asked.append((t, m)) or True), \
                 patch.object(update_install, "download", side_effect=fake_download), \
                 patch.object(update_install, "install_now", side_effect=fake_install):
                item.click()
                wait_for(lambda: installed)
            assert len(asked) == 1 and asked[0][0] == "Update Game Grave?", asked
            assert "285 MB" in asked[0][1] and "opens again" in asked[0][1]

            # Saying no changes nothing; a busy scan waits.
            app_update.state(window)["busy"] = False
            with patch.object(window, "confirm", return_value=False), \
                 patch.object(update_install, "download", side_effect=AssertionError("must not download")):
                assert app_update.go(window, newer) is False
            window.scanning = True
            with patch.object(window, "info") as told:
                assert app_update.go(window, newer) is False and told.called
            window.scanning = False

            # Offline: says so, keeps the last answer on the entry.
            with patch.object(up, "list_releases", side_effect=up.UpdaterError("Could not reach GitHub: offline")), \
                 patch.object(window, "error") as err:
                item.click()
                wait_for(lambda: err.called)
            assert "Couldn't check" in err.call_args[0][0]
            window.close()
    print("PASS: Update button in the sidebar above Collapse with the build date, one-time key setup (GitHub form "
          "filled in, a key that can't see drafts refused, key kept), quiet check turns it to Update ready, never while "
          "a game runs, collapses with the sidebar, one OK then download with progress and install, No and busy change "
          "nothing, offline says so.")


if __name__ == "__main__":
    main()
