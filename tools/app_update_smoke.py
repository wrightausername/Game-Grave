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

            def raw(tag, created, body="- Faster Deals\n- Update button"):
                return {"tag_name": tag, "name": tag, "created_at": created, "draft": False, "body": body,
                        "assets": [{"name": "GameGrave-Crimson-Preview-Setup.exe", "url": "https://api.github.com/a/1",
                                    "size": 285 * 1048576},
                                   {"name": "GameGrave-Crimson-Preview-Setup.sha256", "url": "https://api.github.com/a/2",
                                    "size": 90}]}
            listing = [raw("preview-run-60000000000", "2026-12-13T15:00:00Z"),
                       raw("preview-run-50000000000", "2026-12-12T22:40:00Z"),
                       raw("preview-run-40000000000", "2026-12-11T10:00:00Z")]

            # No key needed: a quiet check asks GitHub without one and turns the entry to Update ready.
            with patch.object(up, "list_releases", return_value=listing) as listed:
                assert app_update.quiet_check(window) is True
                wait_for(lambda: item.title.text() == "Update ready")
                assert listed.call_args[0][0] == "", "asked with no key"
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

            # Right-click menu.
            words = [a.text() for a in app_update.menu(window).actions() if a.text()]
            assert words[:3] == ["Check for updates now", "What's new in this build", "Go back to the build before…"], words

            # One click, ONE question with What's new, "Update now": download (faked) with progress, install, no 2nd OK.
            asked, installed = [], []

            def fake_download(win, release, then=None, source="", progress=None):
                assert source == "Update button"
                win._update_busy = True
                progress(40, "Downloading")
                assert item.title.text() == "Downloading 40%", item.title.text()
                win._update_ready = (str(root / "setup.exe"), release["tag"])
                win._update_busy = False
                then()

            def fake_install(win, ask=True, source="", reopen=True, quit=True):
                assert ask is False, "the one question already covered installing"
                installed.append((source, reopen, quit, win._update_ready[1]))
                return True
            with patch.object(up, "list_releases", return_value=listing), \
                 patch.object(app_update, "choose", side_effect=lambda w, t, m: asked.append((t, m)) or "now"), \
                 patch.object(update_install, "download", side_effect=fake_download), \
                 patch.object(update_install, "install_now", side_effect=fake_install):
                item.click()
                wait_for(lambda: installed)
            assert len(asked) == 1 and asked[0][0] == "Update Game Grave?", asked
            assert "285 MB" in asked[0][1] and "What's new:\n- Faster Deals" in asked[0][1], asked[0][1]
            assert installed == [("Update button", True, True, "preview-run-60000000000")], installed

            # "When I close Game Grave": downloads now, the entry says so, nothing installs until Game Grave quits;
            # quitting starts the installer without reopening.
            installed.clear()
            app_update.state(window)["busy"] = False
            with patch.object(up, "list_releases", return_value=listing), \
                 patch.object(app_update, "choose", return_value="close"), \
                 patch.object(update_install, "download", side_effect=fake_download), \
                 patch.object(update_install, "install_now", side_effect=fake_install):
                item.click()
                wait_for(lambda: item.title.text() == "Installs when you close")
                assert installed == [], "nothing installs before quitting"
                assert app_update.quiet_check(window) is False, "no checks while a build waits"
                window.grab().save(str(args.output / "update-sidebar-on-close.png"))
                words = [a.text() for a in app_update.menu(window).actions() if a.text()]
                assert "Install now instead of when I close" in words and "Don't install when I close" in words
                app_update._install_on_quit(window)
            assert installed == [("Update button (on close)", False, False, "preview-run-60000000000")], installed
            assert app_update.state(window)["on_close"] is None
            app_update._install_on_quit(window)
            assert len(installed) == 1, "only once"
            app_update.paint(window)

            # With a build waiting, the window's X really quits (even with "Keep running when closed"), so it installs.
            from gg_desktop import comfort
            app_update.state(window)["on_close"] = up.pick_release([listing[0]])
            with patch.object(comfort, "quit_app") as quitting, patch.object(QApplication, "quit") as qquit:
                window.close()
                settle(50)
            assert quitting.called and qquit.called, "X quits so the waiting build installs"
            app_update.state(window)["on_close"] = None
            window.show()
            settle(50)

            # Not now changes nothing; a busy scan waits.
            with patch.object(app_update, "choose", return_value=None), \
                 patch.object(update_install, "download", side_effect=AssertionError("must not download")):
                assert app_update.go(window, up.pick_release([listing[0]])) is False
            window.scanning = True
            with patch.object(window, "info") as told:
                assert app_update.go(window, up.pick_release([listing[0]])) is False and told.called
            window.scanning = False

            # Go back: picks the build just before this one (Dec 11), with its own question, same safe path.
            installed.clear()
            asked.clear()
            with patch.object(up, "list_releases", return_value=listing), \
                 patch.object(app_update, "choose", side_effect=lambda w, t, m: asked.append((t, m)) or "now"), \
                 patch.object(update_install, "download", side_effect=fake_download), \
                 patch.object(update_install, "install_now", side_effect=fake_install):
                app_update.go_back(window)
                wait_for(lambda: installed)
            assert asked[0][0] == "Go back a build?" and "Dec 11" in asked[0][1], asked
            assert installed[0][3] == "preview-run-40000000000", installed

            # What's new: a first install only records the build; after an update it shows once; the menu shows it again.
            with patch.object(build_stamp, "NOTES", "- Faster Deals"):
                window.settings = dict(window.settings, **{app_update.SEEN_KEY: ""})
                assert app_update.whats_new(window) is False, "first install: the welcome tour covers it"
                assert window.settings[app_update.SEEN_KEY] == "preview-run-50000000000"
                window.settings = dict(window.settings, **{app_update.SEEN_KEY: "preview-run-40000000000"})
                assert app_update.whats_new(window) is True
                settle(100)
                assert "Faster Deals" in window._whats_new_box.text()
                window._whats_new_box.grab().save(str(args.output / "update-whats-new.png"))
                window._whats_new_box.close()
                assert app_update.whats_new(window) is False, "only once"
                assert app_update.whats_new(window, force=True) is True
                window._whats_new_box.close()

            # Offline: says so.
            with patch.object(up, "list_releases", side_effect=up.UpdaterError("Could not reach GitHub: offline")), \
                 patch.object(window, "error") as err:
                item.click()
                wait_for(lambda: err.called)
            assert "Couldn't check" in err.call_args[0][0]

            # The optional key: checked strictly before it is kept, and removable.
            dialog = app_update.ask_key(window)
            settle(100)
            dialog.grab().save(str(args.output / "update-key-optional.png"))
            box = dialog.findChild(QLineEdit)
            use = next(b for b in dialog.findChildren(QPushButton) if b.text() == "Use this key")
            with patch.object(up, "list_releases", side_effect=up.UpdaterError("GitHub did not allow this request (401).")):
                box.setText("github_pat_bad")
                use.click()
                wait_for(lambda: use.isEnabled() and "didn't accept" in dialog.findChildren(type(item.title))[-1].text())
            assert up.find_token() == ""
            with patch.object(up, "list_releases", return_value=listing):
                box.setText("github_pat_good")
                use.click()
                wait_for(lambda: not dialog.isVisible())
            assert up.find_token() == "github_pat_good"
            up.forget_token()
            window.close()
    print("PASS: Update button above Collapse with the build date; no key needed; quiet check turns it to Update ready, "
          "never while a game runs; collapses; one question with What's new, then Update now (download, install, reopen) "
          "or When I close (installs on quit without reopening, only once); Not now and busy change nothing; Go back "
          "picks the build before; What's new once after an update and from the menu; offline says so; optional key "
          "checked before it is kept.")


if __name__ == "__main__":
    main()
