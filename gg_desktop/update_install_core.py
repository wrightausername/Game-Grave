"""Qt-free parts of installing an update from inside Game Grave. The download, size check and SHA-256 check are the
Updater's own functions (`updater/gg_updater.py`); this module only words the questions and writes the small script
that runs the verified installer after Game Grave closes, records the installed build, and opens Game Grave again.
"""
from __future__ import annotations

import re

TAG = re.compile(r"^[A-Za-z0-9._-]{1,80}$")
INSTALL_ARGS = ("/SILENT", "/NORESTART", "/CLOSEAPPLICATIONS")


class UpdateInstallError(ValueError):
    pass


def download_question(tag, megabytes):
    return (f"Download Game Grave {tag} ({megabytes:.0f} MB) from this project's GitHub releases?\n\n"
            "It is checked against the SHA-256 published with the build and thrown away if it does not match. Nothing "
            "is installed yet: you are asked again before the installer runs.")


def install_question(tag):
    return (f"Install Game Grave {tag} now?\n\n"
            "What happens: Game Grave closes, the verified installer runs ("
            + " ".join(INSTALL_ARGS) + ") and replaces the Game Grave program files, the build is recorded as installed, "
            "and Game Grave opens again. Your games, mods, captures and Game Grave's settings and history are not touched. "
            "Windows may ask to allow the installer.")


def _ps(value):
    return "'" + str(value).replace("'", "''") + "'"


def install_script(setup_path, tag, state_file, exe_path, reopen=True):
    """PowerShell run after Game Grave closes. Only an installer that exits 0 is recorded as installed."""
    if not TAG.match(str(tag)):
        raise UpdateInstallError("The build name has characters Game Grave will not pass on.")
    args = ",".join(_ps(a) for a in INSTALL_ARGS)
    return "\n".join([
        "$ErrorActionPreference = 'Stop'",
        f"$setup = {_ps(setup_path)}; $state = {_ps(state_file)}; $exe = {_ps(exe_path)}; $tag = {_ps(tag)}",
        "Start-Sleep -Seconds 2",
        f"$p = Start-Process -FilePath $setup -ArgumentList {args} -Wait -PassThru",
        "if ($p.ExitCode -eq 0) {",
        "  New-Item -ItemType Directory -Force -Path (Split-Path $state) | Out-Null",
        "  $data = @{}",
        "  if (Test-Path -LiteralPath $state) { try { (Get-Content -LiteralPath $state -Raw | ConvertFrom-Json).psobject.properties"
        " | ForEach-Object { $data[$_.Name] = $_.Value } } catch {} }",
        "  $data['installed_tag'] = $tag",
        "  [IO.File]::WriteAllText($state, ($data | ConvertTo-Json))",
        "  Remove-Item -LiteralPath $setup -Force -ErrorAction SilentlyContinue",
        "}",
    ] + (["if (Test-Path -LiteralPath $exe) { Start-Process -FilePath $exe }"] if reopen else []))


def progress_text(done, total):
    return "Downloading the update: %.0f of %.0f MB" % (done / 1048576, max(total, 1) / 1048576)


# ------------------------------------------------------------------ the sidebar Update button (owner, 2026-12-13: "I want an
# update button like my CB studio on game grave")
RUN = re.compile(r"(\d{4,})$")
CHECK_HOURS = 3                       # quiet checks: when Game Grave opens and every 3 hours, like CB Studio
# The key is optional now: builds are published as normal releases (2026-12-14). A key still helps if GitHub's limit of
# 60 unsigned requests an hour is ever reached, and it can see older private draft builds.
TOKEN_URL = ("https://github.com/settings/personal-access-tokens/new?name=Game+Grave+updates"
             "&description=Lets+Game+Grave+download+its+new+preview+builds&target_name=wrightausername"
             "&expires_in=366&contents=read")


def run_number(tag):
    """preview-run-49031997227 -> 49031997227. Builds are numbered by their run, so a bigger number is newer."""
    found = RUN.search(str(tag or ""))
    return int(found.group(1)) if found else None


def verdict(newest_tag, mine):
    """'update' (newer than this one), 'current', or 'unknown' (this copy doesn't know which build it is)."""
    new, old = run_number(newest_tag), run_number(mine)
    if not newest_tag:
        return "none"
    if newest_tag == mine:
        return "current"
    if new is not None and old is not None:
        return "update" if new > old else "current"
    return "unknown"


def when_text(iso, local=True):
    """2026-12-12T22:45:25Z -> 'Dec 12, 5:45 PM' in this PC's time. Empty when it can't be read."""
    import datetime
    try:
        moment = datetime.datetime.strptime(str(iso)[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return ""
    if local:
        moment = moment.astimezone()
    return moment.strftime("%b %d, %I:%M %p").replace(" 0", " ")


def update_question(when, megabytes, known=True, notes=""):
    built = f"the build from {when}" if when else "the newest build"
    new = ("\n\nWhat's new:\n" + short_notes(notes)) if str(notes).strip() else ""
    lead = (f"Install {built} ({megabytes:.0f} MB) now?" if known else
            f"Install {built} ({megabytes:.0f} MB)? This copy of Game Grave doesn't know which build it is, so it may "
            "be the same one.")
    return (lead + "\n\nGame Grave downloads it from your GitHub releases and checks it against the SHA-256 published "
            "with it (thrown away if it doesn't match). Then Game Grave closes, the installer runs ("
            + " ".join(INSTALL_ARGS) + "), and Game Grave opens again by itself, in about a minute. Your games, mods, "
            "captures and Game Grave's settings and history are not touched. Windows may ask to allow the installer." + new)


def previous_release(releases, mine):
    """The newest build older than this one, for "Go back to the build before". `releases` are pick_release results."""
    mine_n = run_number(mine)
    older = [r for r in releases if r and mine_n is not None and (run_number(r["tag"]) or 0) < mine_n and not r.get("draft")]
    return max(older, key=lambda r: run_number(r["tag"]), default=None)


def short_notes(text, lines=8):
    """The first few bullets of a build's notes, for a dialog."""
    rows = [l for l in str(text or "").splitlines() if l.strip()]
    more = len(rows) - lines
    return "\n".join(rows[:lines] + ([f"- And {more} more."] if more > 0 else []))
