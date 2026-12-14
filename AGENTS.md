# Approved UI foundation

The owner's locked photos are the visual specification, not the current code or
prior preview screenshots. The unmodified originals are in
`gg_desktop/assets/references/`; the Ready Room original is also in the owner's
conversation. Do not replace their shell, artwork, proportions, cover grid,
filter columns, metrics, tabs or right-side inspectors with generic tables.
Prior code-baseline pixel checks do not establish fidelity to the photos.

Before editing UI,
acknowledge the exact requested sections in chat. Confine changes to those
sections and preserve all other screens, the shell, navigation, styling and
behavior. An overall redesign requires an explicit request from the owner.

## One tab at a time; completed tabs stay locked

- Work only on the single tab the owner currently names. Acknowledge that tab
  and the requested sections in chat before editing. Do not expand the scope
  to other tabs or start the next tab on your own.
- The owner decides when the tab is complete and when to move on. Passing
  checks or declaring the work finished does not replace the owner's signoff.
- Once the owner accepts a tab and says to move on, that tab stays locked
  across later tasks, turns and branches. Do not change its layout, artwork,
  controls or behavior unless the owner explicitly instructs you to change
  that tab again. Record explicit tab signoffs here as they occur.
- This restriction includes indirect changes through shared styles, widgets,
  navigation, controllers or backend code. Work on the active tab must preserve
  every locked tab. Read-only inspection and regression checks are allowed.
- If the requested work requires changing a locked tab, identify the exact
  dependency and wait for the owner's explicit instruction before that change.
  Continue only independent work within the active tab. Refactoring, cleanup,
  consistency work or an incidental fix does not authorize reopening a tab.

## Locked tabs

Ready Room: OWNER APPROVED AND LOCKED. The owner explicitly accepted the result
and instructed that it must not be touched unless they specifically say otherwise.
The approved runtime baseline is commit
471eb2bb088915573d99e7010f8472a28a274b9a, Windows preview 0.2.9:
https://github.com/wrightausername/Game-Grave/actions/runs/42320457095

Preserve Ready Room's layout, typography, artwork, scaling, controls and behavior.
This includes its native app scale and shared sidebar/header, search, icons,
actions, data/services and assets. Changes to shared styles, components or
backend code must not alter the approved Ready Room. It must not replace,
resize or magnify the shared app shell when navigating into the tab.
Keep sample data confined to the explicitly labeled reference preview.

Read-only inspection and regression checks are allowed. A discovered issue,
refactor or work on another tab does not authorize reopening Ready Room.
Only the owner's explicit instruction to change Ready Room can unlock it.

The owner explicitly approved and locked the native-scale correction, then
instructed work to move back to Overview. Ready Room is no longer open for edits.

Mods: OWNER SIGNED OFF AND LOCKED ("Good lock it in"). The approved baseline is commit
d83f972716d258aa10d8e1005539f460160fe2d1 on branch `claude/mods-full-functionality`, Windows run
https://github.com/wrightausername/Game-Grave/actions/runs/42458764179. Do not change its
layout, tabs, controls, statuses or behavior, or anything that reaches it through shared
styles, widgets, navigation, controllers or backend code, unless the owner explicitly
reopens it. The next tab's lock must freeze Mods against this commit.

Old Files: built with full functionality on branch `claude/old-files-full-functionality`
(latest verified Windows run for its content:
https://github.com/wrightausername/Game-Grave/actions/runs/42465551781). The owner moved on to
Other Storage after the banner fix, so Old Files stays locked unless the owner reopens it. There was
no separate "lock it in" message, so treat that as not formally signed off. Nothing in Old Files
permanently deletes; removal is Recycle Bin only after the existing re-checks.

Other Storage: OWNER SIGNED OFF AND LOCKED ("good lock it in"). The approved baseline is commit
0689695ee5ada524f0c96eaa674488b8c2e180be on branch `claude/old-files-full-functionality`, Windows run
https://github.com/wrightausername/Game-Grave/actions/runs/42469660937. Do not change its layout,
tabs, controls or behavior, or anything that reaches it through shared code, unless the owner
explicitly reopens it. Its honest-claims rules stay: no invented "safe to clear"; driver and Steam
library caches are review only; settings and saves are never removable; launcher cache and log folders
of 200 files or fewer go to the Recycle Bin only after confirmation and per-file re-checks. Widening
deletion (core is byte-guarded) needs the owner's explicit approval, which has not been given. The
next tab's lock must freeze Other Storage against this commit.

Captures: OWNER SIGNED OFF AND LOCKED ("good lock it in"). The approved baseline is commit
8402ac06a190b3e7164a21c48322c17043f190bf on branch `claude/old-files-full-functionality`, Windows run
https://github.com/wrightausername/Game-Grave/actions/runs/42475554496. Do not change its layout,
tabs, controls or behavior, or anything that reaches it through shared code, unless the owner
explicitly reopens it. Its honest-claims rules stay: ownership only from proof, never a "safe to
delete" claim, Recycle Bin only after confirmation and per-file re-checks. The next tab's lock must
freeze Captures against this commit.

Graveyard: OWNER SIGNED OFF AND LOCKED ("Yes lock it in"). The approved baseline is commit
1202b47cad0103c3a8aed61d2c13b67cdbf2de15 on branch `claude/old-files-full-functionality`, Windows run
https://github.com/wrightausername/Game-Grave/actions/runs/42478374434. Do not change its layout,
tabs, controls or behavior, or anything that reaches it through shared code, unless the owner
explicitly reopens it. Its honest-claims rules stay: the Evidence column (Direct, Location, Name hint,
Age only, Yours) replaces any confidence claim, "Reviewable" never means safe to remove, leftover
scanning only runs when the owner presses Scan Leftovers, and removal is only single archives or
recordings to the Recycle Bin through the existing verified path (screenshots one at a time after
preview; games via Steam; mods via Mods; folders via Other Storage). The next tab's lock must freeze
Graveyard against this commit.

Game DNA: OWNER SIGNED OFF AND LOCKED ("yup lock it in"). The approved baseline is commit
7936f7e73fe9d28295715a48b65ca8a0998659c9 on branch `claude/old-files-full-functionality`, Windows run
https://github.com/wrightausername/Game-Grave/actions/runs/42498533084. Do not change its layout,
tabs, controls or behavior, or anything that reaches it through shared code, unless the owner
explicitly reopens it. Its honest-claims rules stay: only proven locations are counted (install folder,
mods in it or tied by Steam Workshop ID, Steam shader cache by app ID, Steam per-game screenshots, folders
the owner links), saves and configs are never matched by name, Cleanup Suggestions hand off to the
owning tab and never delete, and nothing is called safe to remove. The next tab's lock must freeze Game
DNA against this commit.

Undo Center: OWNER SIGNED OFF AND LOCKED ("lock it in"). The approved baseline is commit
e96fd44bf86d79a882e42f34b210a4783fe7ce63 on branch `claude/old-files-full-functionality`, Windows run
https://github.com/wrightausername/Game-Grave/actions/runs/42505113783. Do not change its layout,
filters, controls or behavior, or anything that reaches it through shared code, unless the owner
explicitly reopens it. Its honest-claims rules stay: recycled bytes are "Recycled Size", never freed
space; no reversibility percentage; restore only through the protected recovery engine after a fresh
check and confirmation (one matching Recycle Bin item, free original path, never overwrite, batch of
20 at most); "Hide from History" only hides a row through settings and never edits recovery records or
the activity log. "Restore to Custom Location" is not built because the engine restores to the original
path only; adding it needs the owner's explicit approval to change `recovery.py`. The next tab's lock
must freeze Undo Center against this commit.

AI Assistant: OWNER SIGNED OFF AND LOCKED ("Lock in ai assistant for now and move on"). The approved
baseline is commit 040951c7c85c367d23841c091573e1610fe11e67 on branch `claude/old-files-full-functionality`,
Windows run https://github.com/wrightausername/Game-Grave/actions/runs/42512547513. Do not change its
layout, controls or behavior, or anything that reaches it through shared code, unless the owner
explicitly reopens it. Its honest-claims rules stay: a local, rule-based, read-only assistant over
scanned data the owner switches on; it answers only from enabled sources and names sources that are off
or empty; sizes are "reported", never freed; it never says anything is safe to remove; it hands off to
the owning tab. The next tab's lock must freeze AI Assistant against this commit.

Settings: OWNER SIGNED OFF AND LOCKED ("Yes", to locking it and moving on). The approved baseline is
commit d4ec9782e66dad9e8f9b8f0f3c2bd2cf6b605e7c on branch `claude/old-files-full-functionality`, Windows run
https://github.com/wrightausername/Game-Grave/actions/runs/42517152855. Do not change its layout, tabs,
controls or behavior, or anything that reaches it through shared code, unless the owner explicitly reopens
it. Its honest-claims rules stay: preferences are staged and saved only on Apply; Protection switches are
always on and cannot be turned off; Never Touch rules are only added or removed one at a time with a
confirmation, and Import and Reset never remove one; excluded folders only leave results out of scans and
never touch a file; update checks, notifications, accent and scale are shown as unavailable or fixed, not
faked. Shared code changed with the owner's approval: `settings_store.load_settings` (saved keys survive a
restart) used by `app.py`, start minimized in `app.py` main(), the excluded-folder filter in `backend.py`,
and the Mods stale-row guard in `mods_page.py`. The next tab's lock must freeze Settings against this commit.

Polish pass (owner instruction, 2026-11-08): the owner explicitly reopened the shared shell (sidebar logo,
bottom-left backdrop, nav order, scan bar), Ready Room (banner, live Steam news), Games (HD launcher marks and art),
Mods (banner, sorting), Old Files (banner), AI Assistant (optional, off by default), Settings (the AI switch) and More
Tools (implement the seven dimmed tools). Tab pixel locks do not run during this pass; each change is covered by a
native smoke instead. Owner decisions: the logo and backdrop are rebuilt as HD PNGs (`gg_desktop/assets/brand/`,
`tools/make_forest_art.py`); Ready Room auto-refreshes official Steam news only; the owner approved fully
implementing the seven More Tools tiles, which is the one approved exception to "Game Grave never changes Windows or
runs commands": every such action must name exactly what it will change, ask first, and be recorded in the activity
log. Protected engines still need explicit approval before any edit, except where the owner's polish message names
the feature: `ready_room_actions.py`, `ready_room_data.py` and `ready_room_services.py` were released from the byte
guard for live Steam news (auto-refresh on open and every 30 minutes while open, Last checked, manual Refresh).

Polish pass, second message (owner instruction, 2026-11-08): the owner also reopened the Overview banner, the bottom-left
sidebar art, the art of every tab's header, the scan bar and the wording of the Mods tab. Decisions: one restrained abstract panoramic HD
picture per tab, symmetric top to bottom so it stays centred (`tools/make_banner_art.py`, `gg_desktop/assets/brand/banner_*.jpg`; no illustrations), fills the full header width at any
window size and replaces the photo crops in headers; the sidebar backdrop is a subtle abstract gaming picture
(`tools/make_nav_art.py`) drawn only in free space under the menu; the scan bar is a clear strip with step, percent,
elapsed time, an "about N left" estimate (only after a step has finished, or from the last scan) and Cancel; the Mods tab
uses plain words (`gg_desktop/mods_words.py`) without changing any fact it shows or claiming anything is safe.
Every page heading shows the tab's own sidebar symbol (`ROUTE_SYMBOLS` in `reference_widgets.py`) instead of the slash.

Active tab: More Tools. The owner's photo is `gg_desktop/assets/references/more_tools.jpg`. Work is confined
to new `tools_*.py` modules, a `tools_page` delegation in `photo_integration.py` and the More Tools tests and
tools. Every locked tab above stays frozen.

Earlier history (kept for context; none of these tabs is open):

Games: the owner reopened it to finish launcher management, ownership/update/playtime
integration and artwork coverage, then fixed its banner artwork. Not signed off; frozen at
the commit above. Account connections, private storage and provider adapters stay Games-only.
Show accurate capabilities and data sources; never substitute fake ownership, playtime or
completion messages.

Overview: preserve exactly as in Windows preview 0.2.12, commit
df6bd6628adf6dd9713fe41235acb618da594574. No further Overview edits and no new signoff.

Polish pass, third message (owner instruction, 2026-11-08): the owner approved the Mods mockup ("better, implement it")
and asked for more graphics, kept restrained. Implemented in `gg_desktop/mods_graphics.py` (painted display only, with
pure helpers in `mods_visuals.py`): status pills with Update and Conflict badges, size bars, glowing stat tiles with a
Turned On meter and a Space Used share bar, a ring beside the plain-words summary, a per-mod hero picture, a
load-order stack, and conflict and update cards. Every picture is drawn from a number the tab already shows in words;
no new claim, no "safe" language. `MetricStrip` only gained `glyphs` and `word_columns` lists, with no visual change.


New features, first build (owner instruction, 2026-11-09): the owner asked for the five features discussed earlier
("wtf build them"). Built one at a time, each with CI and real screenshots before the next: Soulbind, then Black Box,
Autopsy, Exhume, Squad Sync. Soulbind is a Ready Room panel plus a small badge on Games cards. It is honest by design:
a preference counts for a game only when its exact key is found in that game's real settings file. Apply changes only
that value, saves a dated backup first and logs to the activity log; Undo restores the backup only if the file has not
changed since. Share codes hold only the ticked preferences. The locked photo-reference preview never shows the panel.
Referral program, owner command center, paywall and Afterlife wait on a server and payment-provider decision.

Banner art, redone (owner instruction, 2026-11-09): the owner asked for new abstract, gamer-related header art on all
tabs, in the spirit of the sidebar art but not similar to it. `tools/make_banner_art.py` now draws one distinct
abstract gaming motif per tab (pixel equalizer, perspective tunnel, HUD reticle, modular diamonds, glitch bands, HUD
health bars, viewfinder, pixel sparks, pixel helix, rewind chevrons, mixer sliders, constellation, block puzzle),
kept clear of the sidebar's hex grid, circuit traces and gamepad outline. Same rules as before: 6000x500, symmetric top
to bottom, calm on the left behind the title, full header width. Only the picture files changed; no layout, control or
behavior changed.

Graphics pass (owner instruction, 2026-11-09): the owner said the Hardware tab should look fancier and that the Mods tab
"is just a jumble of numbers", which reopens Mods for graphics only. Mods sub-tabs (Mod Radar, Load Order, Profiles,
Conflicts, Cleanup) now draw count chips, an on/off bar under each profile, a load-order rail, a profile ring, a source
type bar, coverage cards, a conflict banner and a picture for empty tables (`gg_desktop/mods_tab_graphics.py`, pure
helpers in `mods_visuals.py`). Hardware gets ring gauges, smooth live charts, a core grid, memory slots, speed bars and
drive bars (`gg_desktop/hardware_graphics.py`). Painted display only: every shape comes from a number or word the tab
already shows, cell text is unchanged, no new claim, nothing called safe, and no behavior, control or engine changed.

Hardware: OWNER SIGNED OFF AND LOCKED ("I like it lock it in", 2026-11-09). The approved baseline is commit
f3067827ced6a12d4dcf50682e1bf436bd9222b1 on branch `claude/old-files-full-functionality`, Windows run
https://github.com/wrightausername/Game-Grave/actions/runs/42747155944. Do not change its layout, tabs, controls or
behavior, or anything that reaches it through shared code, unless the owner explicitly reopens it. Two tabs inside:
Your PC (rig map, live gauges and charts, drives donut, parts as cards, Copy Specs, Save as .txt, Re-read Hardware) and
Upgrade Advisor (notes, Record Play Session, Session Peaks, Recorded Sessions). Its honest-claims rules stay: parts only
from Windows, CPU temperature never shown, graphics load, video memory and temperature only through nvidia-smi, upgrade
notes only from at least 3 sessions of at least 2 minutes the owner recorded, each note says what was measured and what it
cannot tell, and there are no frame rate, price or "safe to buy" claims. Everything painted comes from a number the tab
already shows. The next tab's lock must freeze Hardware against this commit. Mods stays open only for the graphics pass
recorded above; it has not been separately signed off.

Settings, update check (owner instruction, 2026-11-10, answered "yes" to an in-app Check for Updates button): Settings is reopened
for this one control only. The version box now has a "Check for Updates" button (`update_check.py`). It runs only when pressed,
asks the GitHub releases list for the newest preview installer, and reports in words whether this PC has it, using the build the
Updater last installed; if there is no record it says so instead of guessing. It downloads and installs nothing. "Open Updater"
launches GameGrave-Updater.exe or opens the releases page. The "Check for updates on launch" switch stays off and unavailable;
nothing is contacted automatically. The rest of Settings stays locked.

Mod Bisect, engine only (owner instruction, 2026-11-10, "I like 1", plus a request for a sophisticated recently-added ordering):
`gg_desktop/bisect_core.py` is a pure decision engine with no screen, no file access and no game launch. It proposes one
test at a time (exactly these mods on), the owner answers crashed / fine / not sure, and it narrows with delta debugging, so
it works for any number of mods that conflict (one mod, a pair, a group, or several separate causes found one after another).
Every named group is proven by the owner's own launches: it crashes on its own (asked twice), taking away any one member
stops it, and with every found cause off the game runs. Timing clues only ORDER the search and never decide it: "started
after I added these" (`hint_keys`), "started in this time" (`window`), "last time it worked" (`last_good`), code mods, crash-log
hits. A wrong clue costs launches, never correctness. `batches` groups mods installed together so a downloaded pack can be
picked from a list; `recent_order` gives the newest-first ordering with plain reasons. It checks the crash reproduces with
everything on and stops with everything off (else "not a mod"), keeps dependencies together, handles crashes that do not
always happen with a detection rate and repeat runs (confidence is stated, never 100% when it is not), reports which single
member is enough to switch off, and stops honestly ("undetermined", with what it narrowed to) after MAX_TESTS launches.
It never calls anything safe. Measured with 400 random cases (10 to 400 mods, 1 to 8 mods per cause, up to 3 causes,
dependencies, always-on mods, flaky crashes, right and wrong clues): 0 wrong answers; 97% finished, the rest (all 400-mod cases with several large causes) stopped honestly.
Crash reports (owner instruction, 2026-11-10, "reference crash reports too if it can find them"): `gg_desktop/bisect_clues.py`
is pure too: it is handed report text and Black Box crash records (it opens no file) and returns which mods have files named in
reports, which mod owns the file Windows recorded as the crash location, and when the crashes began. File names shared by
several mods are ignored, never blamed. These only ORDER the search (`fault_keys`, `crash_hits`, `started_after`); a report
naming a mod is not proof. After a verdict, `cross_reference` compares the reports with what the launches proved: it says
when they agree, says "named, not the cause" for a mod that stayed on during the clean run (never for a mod that was off with
the cause), and for a crash with every mod off it points at the non-mod file the reports name (graphics driver, DirectX, Windows)
and what the recorded exception code means. `what_reports_say` summarizes the reports before any testing. The launches always
win; the cross-check never changes a verdict. Finding the reports on disk is Black Box's job and belongs to the future screen layer.
Bisect tab (owner approval 2026-11-10, "Yes to all"): a Bisect tab inside Mods, copy-based writes, and a date the owner enters for
"last time it worked" with Black Box crash times as a hint only. Logic lives in pure, tested modules (`bisect_flow`, `bisect_model`,
`bisect_units`, `bisect_store`, `bisect_apply`); `bisect_tab.py` is the thin Qt layer and `tools/bisect_tab_smoke.py` drives it on
Windows CI. Write model: Mod Organizer 2 only. It makes `<profiles>/GG Bisect - <profile>` (with a `gg-bisect.json` marker and
`GG-original-modlist.txt` / `GG-original-plugins.txt` backups) and rewrites only that copy's `modlist.txt`. It never touches the
original profile, never deletes (the owner removes the copy in MO2), and refuses a folder without the marker, links, a profile that
keeps its own saves, writing while MO2 runs, and mods not in the list. Other managers get a list to apply by hand. Modlist names are
folder names, never manifest names. The install date is the mod folder's creation time. Do not widen these writes without approval.
Mods otherwise stays open only for graphics.


Ready Room, Mods names, Hardware and Undo Center reopened for one pass (owner instruction, 2026-11-10, "soulbind needs more
settings ... less intrusive ... autopsy should be automatic ... undo center easier on the eyes ..."). Only these parts were
reopened; the rest of each tab stays as locked.
- Background rule (owner: "cant be super intrusive as to hinder performance on users PC when gaming"): every automatic job is
  bounded, spaced out, and skipped while a game runs (`window._games_tracker.ledger.active`). Never add unbounded or polling work.
- Ready Room panels (Soulbind, Autopsy, Exhume, Squad Sync) are slim `feature_strip.collapsible` strips: one header line plus a
  status line, body hidden until opened. Patch Watch and Your Games at a Glance show game artwork through `ArtThumb`.
- Soulbind: a preference counts only if its exact key is found in the game's real config file; unsupported otherwise.
- Autopsy is automatic (`autopsy_library.py`, pure). Game Grave keeps only its own summaries of the newest 10 captures; the 11th
  drops the oldest from Game Grave's file, never the owner's CSV. Passes are bounded and skipped while a game runs.
- Squad Sync / Nexus (`nexus_core.py`): the owner's personal Nexus API key, stored with Windows DPAPI (owner-only file elsewhere),
  sent only to api.nexusmods.com. Downloads are Premium-only direct links, host allowlist (nexusmods.com, nexus-cdn.com), new files
  only, batch of 10, nothing is installed. Steam Workshop pages open through `steam://`; Steam decides about subscribing. A true
  Wabbajack-style login needs Nexus to register Game Grave; do not fake one.
- Mods names: `readable_name` turns folder names into readable names and keeps the folder name in the tooltip and detail panel.
- Hardware: the Live Monitor is full width above Your Parts and Drives, with larger gauges. Same readings, same honesty rules.
- Undo Center: larger type, brighter text and roomier rows, scoped to this page (`TABLE_STYLE`, `ReadableName`). Behavior and
  `recovery.py` are untouched.
- Prompts: `theme.STYLE` makes every dialog and message box dark with light text (covered by `tests/test_theme_prompts.py`).

Mods Library redesign (owner instruction, 2026-11-10, "good fully implement that", after viewing the gallery mockup): Mods is
reopened for the Library tab only. The Library now opens as a gallery (`gg_desktop/mods_gallery.py`, Qt; pure facts and wording in
`gg_desktop/mods_gallery_data.py`): a poster wall of your games (each game's own artwork when Game Grave already has it, else a drawn
colour field), a banner for the picked game with its counts and a health bar, "Needs attention" (conflicts first, then updates your
mod manager recorded), "Recently changed" (folder change time, newest first) and "No change date" card rows, and a search box and
Gallery / List switch above them. List is the previous table, kept as it was with its filter column. The other six sub-tabs, the
engines (`mod_conflicts`, `bisect_*`, writes) and every other locked tab are untouched.
- Honest-claims rules stay: every card is drawn from a fact the tab already has (saved profile status, MO2's recorded update, the
  file-sharing check, the folder's change time). A check that has not run shows "not checked", never zero. Nothing is called safe.
  Game Grave does not install or change mods, so a flagged card offers Review (opens Conflicts) or Details, never Update or Turn Off.
  A conflict is "shares files with", not a verdict on which mod to keep. Mod pictures are the game's artwork plus a colour from the
  mod's name; there is no per-mod picture and none is invented.
- The inspector gets the game's artwork behind the status and version chips, and "Open in Conflicts" as the main button when the
  mod shares files with another; Open Folder, Details, Mod Page and Manager stay.
- `tools/mods_gallery_smoke.py` drives it on Windows CI; `tools/mods_page_smoke.py` switches to List first and still covers the table.

Ready Room Black Box, Overview storage graphic, AI Assistant answers and hover text (owner instruction, 2026-11-10, "black box
needs to be minimizable ... storage overview graphic ... AI assistant doesnt really do much ... better description when hovering").
Four scoped reopenings; everything else in these tabs stays as locked.
- Ready Room: only the Black Box panel changed. It is now a `feature_strip.collapsible` strip like Soulbind, Autopsy, Exhume and
  Squad Sync (one line, Open / Hide), body unchanged.
- Overview: only the storage dial's centre mark. `OverviewRing.brand_mark` draws the real GG mark cut out of the full-resolution
  transparent `game_grave_logo.png` (`insight_widgets.gg_mark`, resampled to device pixels) instead of a screened crop of the photo.
  The same dial class on Other Storage and Game DNA is unchanged.
- AI Assistant: feature and "how does it work" questions (Resurrection Kit, Save Vault, Black Box, Exhume, Autopsy, Soulbind, Squad
  Sync, Undo Center, Graveyard, Old Files, Game DNA, Mods Library, Hash Checker, Data Used) are answered from
  `gg_desktop/assistant_features.py`, which only states what the code does and never says anything is safe to remove. Scan-data
  intents, sources, safety and hand-offs are unchanged and checked first-class by `tests/test_assistant.py`.
- More Tools hover text: Resurrection Kit, its seven menu actions and the Go tiles now say what they read, write and never do.

Resurrection Kit, whole installation (owner instruction, 2026-11-10: "must be easy to set up ... not just archiving the mod zips but
the whole installation so that it works on the game immediately"; answers: engine change approved, "Installs + saves + load order.
Don't cap at 80 gigs. No cap at the user's preference and discretion"). The protected kit engine `resurrection_v2.py` was changed
with that approval; every older kit still restores (`tests/test_resurrection_v2.py`, `test_resurrection_lab.py`, `test_m1_safety.py`
pass unchanged).
- Engine: new parts "Game" (the whole install folder), "LoadOrder" and "Launcher" (explicit files: plugins.txt, the Steam
  appmanifest). The 80 GB cap is gone and the file cap is only a structural 5,000,000; free space is checked before anything is
  written and the owner confirms the size. Already-compressed game data is stored, the rest deflated at level 1. `create_complete_kit`
  takes `origins` (templated places such as `%LOCALAPPDATA%\...`, never a user name or a drive path), `progress` and `cancel`
  (a cancel removes everything it wrote). Links and junctions are still refused, now naming the item.
- Restore: `plan_installation` (read-only preview) and `restore_installation`: the install goes into a NEW folder in a library the
  owner picks; the Steam manifest only into a `steamapps` folder; saves, settings and load order back to their original place only
  where it is free (an existing file or non-empty folder is never touched, the kit's copy goes to a review folder); mod-manager
  parts always go to the review folder. The whole kit is verified (SHA-256 and CRC) first, and any error or cancel removes exactly
  what the restore created. `restore_kit` (review folder) is unchanged.
- `kit_easy.py` (pure) offers parts for one game only from proof: install and Steam record from the launcher record, saves only when
  the save scanner labeled the folder with that exact game or the owner linked it in Game DNA, settings and extra mods only from Game DNA
  links, Profiles and Mods from verified Mod Organizer 2 discovery, and the load-order file from a small table of games whose
  plugins.txt or modsettings.lsx location is known. `gg_desktop/kit_easy_ui.py` is the Qt layer (Set up a kit for a game, Restore a game
  from a kit; progress bar, Cancel, confirmation first), reached from the Resurrection Kit menu in More Tools.
- Honest limits shown on screen: launcher accounts and licences are not part of a kit, so a launcher may sign in or re-verify the first
  time; a restored game is not promised to run, only restored. Nothing is called safe.
- Covered by `tests/test_kit_install.py`, `tests/test_kit_easy.py` and `tools/kit_easy_smoke.py` on Windows CI.

Bug pass (owner instruction, 2026-11-10, "do some passes ... fix any bugs you can find"). Fixes only; no layout or feature change.
- Ready Room strips remember whether they were open for this run of the app (`feature_strip._REMEMBERED`), so the page rebuilding
  itself for live news no longer snaps an open panel shut. Every panel still starts closed when Game Grave starts.
- `app.Job` no longer raises when its window was closed while the job was still running.
- AI Assistant: a game whose title contains a feature word (Graveyard Keeper) is answered as a game, not as the feature.
- Kits: Documents is asked from Windows (OneDrive can move it) instead of assumed; the kit check and fingerprint steps show progress
  and can be cancelled; restore refuses a blocked destination before the long check; restored files get their recorded time back
  (older games order plugins by file time); kits without role details restore to the review folder; parts that overlap or are empty
  are flagged on the setup screen instead of failing at the end; the restore note no longer says the install was restored when the kit
  had none.

Checklist pass (owner instruction, 2026-11-11, after viewing the finish checklist: "Skip number 2 for now and complete and polish the
rest. Go"; number 2 was real-PC testing). Each item below names the tab it reopens; everything else in those tabs stays as locked.
- More Tools / kits: kits record empty folders (names in the manifest, the ZIP still holds files only) and a restore recreates them;
  GOG, Epic and Microsoft Store copies of Bethesda games use their own load-order folder; the kit menu shows the two everyday
  actions with the rest behind "More kit tools"; a restore stops before writing when a path would be too long for this PC; the
  restore screen offers "Put mods back into Mod Organizer 2" for kits that hold a verified MO2 profile and mods (`mo2_reconnect.py`,
  unchanged: new mod folders and one new profile only, never an overwrite, MO2 must be closed).
- Ready Room / Squad Sync (owner's original ask, "one-push download all and install"): with Nexus Premium, Get what's missing
  downloads the missing Nexus files and `gg_desktop/squad_install.py` installs the plain zip ones into Mod Organizer 2 as NEW,
  switched-off mod folders under the host's mod names, with a meta.ini. It never overwrites a mod and never edits a profile or load
  order. FOMOD installers, 7z and rar archives and unknown layouts wait in MO2's Downloads tab with the reason. No outside program is
  run. Switching the mods on and matching the host's order is still done in MO2; a profile copy for that needs the owner's approval.
- Hardware: for cards without nvidia-smi (AMD, Intel), graphics load and video memory in use come from Windows' own performance
  counters through PDH (`hardware_core.WindowsGpuCounters`), the figures Task Manager shows. Temperature and total video memory stay
  NVIDIA-only and are shown as such. This replaces the earlier rule "graphics load and video memory only through nvidia-smi".
- Games: at narrow widths the launcher strip and tab row swap a long caption for a whole short word (`gg_desktop/games_fit.py`) instead
  of being cut; inspector labels are wider; the quick actions read Verify, DLC and Uninstall with specific tooltips.
- Mods: the Gallery / List choice is remembered (`mods_library_view`).
- Overview / Other Storage / Game DNA: every storage dial shows the cut-out GG mark.
- Undo Center: Soulbind, kit, Exhume and Squad Sync events read in plain words with where to undo them (`undo_data.FEATURE_EVENTS`).
  Undo Center itself still restores only Recycle Bin records.
- Settings: "Check for updates on launch" is a real switch, off by default (one request at start, nothing downloaded, no pop-up);
  "Soulbind new games" (off by default) applies the saved Soulbind profile after a scan to games that were not installed before, once
  their settings file exists, with the usual backup and log (`gg_desktop/soulbind_auto.py`); the Appearance button opens More Tools.
- AI Assistant: feature answers for Mod Bisect, Hardware, Check for Updates; Squad Sync and Soulbind answers updated.
- Shell: screen-reader names are filled in for unnamed controls on every page (`gg_desktop/a11y.py`); the running-game check slows
  down while a game runs or nothing has run for a while (`games_tracking.next_interval`), always under the 20-second playtime gap.
- Not done, by design: code signing (needs a certificate), licensing, referrals and the command center (need a server), widening
  Other Storage deletion and Undo Center custom restore (protected engines), Bisect writes for Vortex (its state is a database Game
  Grave will not edit), accent colour and interface scale.

Squad Sync, made obvious (owner instruction, 2026-11-11: "continue the checklist... also refine the squad sync... ya it gives you a
code but wtf are you supposed to do with that"). Ready Room is reopened for the Squad Sync panel only.
- The panel is two plain flows with numbered steps: "Hosting? Share your setup" (Copy squad code, Save code as file) and "Joining? Match
  a friend" (Paste a friend's code, Open a code file). After a copy the panel says what to do with the code, and warns when it is too
  long for one Discord message. A bold "Next:" line always says the next step (`squad_core.next_step`).
- Paste a friend's code reads the clipboard first; `squad_core.find_code` finds the code inside a whole chat message or broken over
  lines. Your own code on the clipboard is not treated as a friend's. A code for another installed game switches the game for you.
- Make squad profile (`gg_desktop/squad_profile.py`, pure): the same copy model the owner approved for Mod Bisect. It adds ONE new
  Mod Organizer 2 profile, "GG Squad - <your profile>" (numbered if taken), with a `gg-squad.json` marker, copies of your profile's own
  files, and a modlist with the host's switched-on mods that are installed here switched on in the host's order and everything else
  off. It asks first, only reads your own profile, never overwrites, never deletes (you remove it in MO2), and says that plugin order
  is not part of a code. A profile that keeps its own saves is allowed and the result says the copy starts without them.
- Still not built: 7z and rar installs (need an unpacking library in the build).
- Squad Sync shows a missing Mod Organizer 2 mod whose folder is already installed as "Installed, switched off", leaves it out of
  Get what's missing, and the Next line moves on to Make squad profile and then "pick the profile in Mod Organizer 2".
- Settings / Appearance: "Interface scale" is a real choice (100% native, 110%, 125%, 150%). It sets Qt's scale factor before the
  window is created, so the whole window grows evenly and no tab's layout changes; it is used at the next start and never overrides
  a QT_SCALE_FACTOR the user set themselves. Accent colour stays fixed.

Drivers & Startup (owner instruction, 2026-11-11: "somewhere where ever makes the most sense add a section that detects outdated
drivers and a way to update them all along with what starts up automatically when windows does so i can turn off unwanted apps
easily"). Placed as a third inner tab of Hardware, "Drivers & Startup" (`gg_desktop/upkeep_core.py` pure plus Windows calls,
`gg_desktop/upkeep_ui.py` Qt). Hardware is reopened for this tab only; Your PC and Upgrade Advisor are unchanged.
- Drivers: "update available" comes only from Windows Update's own driver search (Windows Update Agent, IsInstalled=0 and
  Type='Driver'), asked only when the owner presses Check. Update all / Update N selected installs exactly those update IDs through
  Windows Update in a separate PowerShell that Windows asks to allow (UAC, `run_elevated`); declining changes nothing. The result is
  read back per update (installed / failed / restart needed) and logged. "Oldest drivers" lists game-related classes older than 3 years
  as a hint, never as "outdated"; Windows' inbox 2006-06-21 drivers are left out. The graphics maker's official app page is linked
  (NVIDIA App, AMD Adrenalin, Intel DSA); nothing is downloaded from anywhere else.
- Startup: the same sources Task Manager lists (HKCU/HKLM Run, HKLM WOW6432Node Run, the user and common Startup folders), with
  publisher and description from the program file. The switch writes only Task Manager's StartupApproved value (02 on, 03 + time
  off), so entries and apps are never deleted and Task Manager shows the same state. Apps for you change directly; apps for all users
  ask first and go through the Windows prompt. Scheduled tasks, services and Store apps are not listed, and the tab says so.
- Nothing runs automatically: the startup list and installed drivers are read when the tab is first opened, Windows Update only on a
  press. Covered by `tests/test_upkeep.py` and the Drivers & Startup part of `tools/hardware_smoke.py`.
- Completed (owner instruction, 2026-11-11, "fully implement them already"): Starts with Windows also lists Microsoft Store apps'
  startup tasks (State 2 on, 1 off by the user; policy states 3 and 4 are shown locked) and non-Microsoft scheduled tasks with a
  sign-in or start-up trigger (Enable-/Disable-ScheduledTask, trying without admin first, then the Windows prompt). Services stay out.
  A driver install that needs a restart shows Restart now (60-second `shutdown /r` with a message) and Cancel restart (`shutdown /a`).
- `tools/upkeep_real_check.py` runs the REAL calls on the Windows CI machine: installed drivers, the startup list, both registry
  switches, a scheduled task it creates and removes, the Store app list, the Windows Update driver search, and a real download and
  install through the same installer code (a driver when one is offered, else a small Windows Update item such as Defender
  definitions, which only proves the install path).

Polish pass (owner instruction, 2026-11-11, "continue polishing... make sure everything works"). Fixes only:
- Settings General: the two new switches made Startup & Behavior taller and cut off the Language & Region panel at 1280x790.
  Its three fixed rows are now one Language row plus a caption naming the fixed size unit and date format (same facts).
- More Tools: the Startup Manager tile now opens Hardware > Drivers & Startup instead of a second, older startup list.
- Shared page header (owner approval 2026-11-11, "Yes why not", for every tab): at narrow windows (about 1100 px) the
  AI Assistant and Settings subtitles were squeezed onto two lines and ran into the title. `PageBanner`'s text column now takes
  the free width instead of sharing it with an empty stretch, so the subtitle keeps its own 445 / 750 px cap at any width.
  Wide windows look the same; Ready Room and Overview draw their own headers and are untouched. `tools/banner_art_smoke.py`
  now checks at 1100, 1440 and 2400 px that every wrapped subtitle fits and never overlaps its title.

AI Assistant answers (owner instruction, 2026-11-11, "and the ai assistant actually answers questions instead of giving me
bullshit??"). AI Assistant is reopened for its answers only; layout and controls are unchanged. Tested against 60 everyday
questions: before, about half were sent to the wrong topic or a generic "I can't answer that"; now none are.
- New answers in `assistant_engine.py` (helpers in `assistant_more.py`): greetings and thanks, counts (games, mods, captures,
  saves, history), "where to look to free space" (big games not played in 180+ days, then caches, old files and captures,
  each with the tab that acts on it), saves for a game (only folders the save scanner labeled), moving a game (the launcher
  does it; drives with room are listed), game updates (Patch Watch; launchers install them), mod conflicts (where the check
  runs), performance and stutter (Autopsy, Hardware, Drivers & Startup, Exhume, Mod Bisect), verifying game files (launcher
  verify), backups (Resurrection Kit, Save Vault), whether Game Grave installs mods, and exactly what Game Grave can change.
- Game questions lead with the direct answer (last played, install drive, size). Short names find a game ("cyberpunk") only
  when one title has that word; otherwise it does not guess.
- Hardware questions (graphics card, processor, memory, Windows version, free space, "do I have room for a 100 GB game")
  answer from what Windows reports to the Hardware tab. If the parts were not read yet, the assistant asks Windows once
  through the same read-only call as Hardware's Re-read, then answers. "Can my PC run X" says plainly that Game Grave has no
  system requirements and shows the parts to compare.
- Rules unchanged: nothing is called safe to remove, sizes stay reported, every answer names its source and hands off to
  the owning tab. Covered by `tests/test_assistant_answers.py` and the AI Assistant smoke.

Local AI, optional download (owner instruction, 2026-11-11, "It should be an ai that's optional to download"; answers: "Built into
Game Grave", model size "Let the user pick"). AI Assistant is reopened for this: its right column's "What It Can Do" panel is
replaced by a "Local AI" panel; the rest of the tab is unchanged.
- `gg_desktop/local_ai_core.py` (no Qt): Small / Medium / Large = Qwen3 1.7B / 4B / 8B Q4_K_M from ggml-org on Hugging Face
  (Apache 2.0), run by llama.cpp's own `llama-server.exe` (tag b7388; Vulkan build for NVIDIA/AMD/Intel graphics, CPU build as
  fallback). Downloads only on the owner's press, after a confirmation naming sizes, sources and folder; https only to
  huggingface.co / hf.co / github.com / githubusercontent.com (redirects checked); every file is checked against the SHA-256
  its publisher records (Hugging Face's file record, GitHub's asset digest, plus the pinned winget hash of the Vulkan zip) and
  deleted on mismatch, cancel or failure; free space is checked first; zip entries outside the folder are refused. Everything
  lives in `<config>/ai`; Remove deletes that model (or the whole folder with the last model). Logged: local_ai_download,
  local_ai_remove.
- Running: llama-server listens on 127.0.0.1 only, below normal priority, half the CPU threads, started on the first local
  answer, stopped after 5 idle minutes, when a game is running (checked every 30 s while it runs) and when Game Grave closes.
  While a game runs the assistant gives the built-in answer and says why.
- Answers (`gg_desktop/local_ai_prompt.py`, pure): the built-in answer is always computed first. The model gets a digest of
  the enabled sources' facts, that built-in answer and the question, and must answer only from them. Its reply is shown only
  if it passes `clean_reply` (no "safe to delete/remove/clear", no "freed"/"reclaimed", no "I deleted/moved/installed",
  thinking text removed, no em dashes); otherwise the built-in answer is shown with a note. The rows, sources and hand-off
  buttons stay the built-in ones, and the model is named as a source ("Local AI: Medium").
- Covered by `tests/test_local_ai.py`, the AI Assistant smoke (panel states, a stand-in model answer, a rule-breaking reply
  rejected), and `tools/local_ai_real_check.py`, which on the Windows CI machine REALLY downloads the Small model and engine,
  runs llama-server, asks three questions and removes it all.
- Prominence (owner, 2026-11-11: the chat "distracts from the actual AI assistant download in the corner"): the Local AI panel
  now sits at the top of the right column, above Data Used, and an empty chat shows a large "Get smarter answers with Local AI"
  card (pick Small / Medium / Large, Download Local AI, Not now) until a model is downloaded or the owner presses Not now
  (`local_ai_card_hidden`). The card uses the same confirmed, verified download as the panel.
- Download feedback (owner, 2026-11-11: "the bar just goes to all the way complete then closes then nothing else happens"): a
  finished download now shows a "Local AI is ready" message; a failed one shows a message with the exact reason, keeps it in the
  panel and logs it. The first question shows a thinking line while the model loads. The Large size now comes from Qwen's own
  `Qwen/Qwen3-8B-GGUF` (ggml-org's 8B repo has no single Q4_K_M file); the real CI check resolves all three sizes.

Drivers, wider detection and progress (owner instruction, 2026-11-11: "it only detected one that needs updating yet on the app
driver easy it says there is 28 ... when something is downloading or updating there needs to be some kind of status bar").
Hardware's Drivers & Startup tab only:
- The driver search asks three ways and merges by update ID: the PC's default update source, Windows Update online directly
  (ServerSelection 2) and the Microsoft Update service (ServerSelection 3, its ServiceID) when it is registered. Nothing is
  registered or changed to do so.
- Devices Windows reports a problem with (Device Manager's yellow mark, Win32_PnPEntity ConfigManagerErrorCode, not disabled or
  disconnected ones) are listed with the code in plain words and an Open Device Manager link. Read only.
- The tab says why tools with their own driver databases (Driver Easy) list more; Game Grave still installs only what Windows
  Update offers and links the graphics maker's app.
- Progress: checking shows a moving bar with elapsed time; installing goes one update at a time in the elevated script, which
  writes each step to a progress file that the app reads every second ("Downloading 2 of 5: ...", "Installing 2 of 5: ...").
  A result banner stays on screen afterwards (green done, amber restart needed or something to review, red not finished).
- Feature knowledge (owner, 2026-11-11, after the local model suggested adding performance tracking and pointed at More Tools):
  the model now also gets Game Grave's own feature list (each feature's title, tab and first sentence from
  `assistant_features.py`, plus one line per main tab) and a rule never to call a listed feature missing or send the user to
  another tab for it.

Graphics drivers from the maker, and firmware (owner instruction, 2026-11-11: "Yes and outdated firmwares as well etc...", to
checking NVIDIA's, AMD's and Intel's latest graphics drivers). Hardware's Drivers & Startup tab only (`gg_desktop/upkeep_vendor.py`):
- On Check (never automatically): NVIDIA's own driver lookup (the card's product IDs from NVIDIA's product list, then the newest
  WHQL Game Ready DCH driver for Windows 10/11 64-bit) compared with the installed driver in NVIDIA's form (32.0.15.6094 = 560.94);
  AMD's version file that AMD Software: Adrenalin itself reads (drivers.amd.com, https): its newest WHQL entry gives an internal
  version and a build date ("26.20.15.07-261015a-..."), which can't be matched to Windows' driver number, so AMD is compared by
  date (newer when AMD's build is more than 14 days after the installed driver's date; no verdict without a date); Intel publishes no readable version, so its installed version and
  date are shown with Intel's assistant linked. Hosts allowed: gfwsl.geforce.com, nvidia.com, drivers.amd.com. When a maker's
  answer can't be read the row says so; a driver is never called outdated on a guess. Game Grave downloads no graphics driver:
  "Get it" opens the maker's own app page.
- Firmware (read from Windows on first open): BIOS/UEFI version and date with the board or PC model and the maker's support page,
  and each drive's firmware revision with the maker's tool (Samsung Magician, WD Dashboard, ...). There is no shared list of the
  newest firmware, so firmware is never called outdated; a BIOS 2+ years old is marked as worth checking. Firmware updates that
  Windows Update offers are marked "Firmware" in the update list. Game Grave never updates a BIOS.
- The drivers column now scrolls so the extra sections fit. Covered by `tests/test_upkeep_vendor.py`, the hardware smoke, and
  `tools/upkeep_real_check.py`, which reads the real firmware and asks NVIDIA's and AMD's live services.

Old Files ticking (owner instruction, 2026-11-11: "when double clicking something in old files it should be auto selected...
along with easy multiple selecting stuff with shift and click"). Old Files is reopened for this only (`gg_desktop/old_files_select.py`):
double-click a row to tick or untick it, Shift+click ticks every row from the last clicked one, Ctrl+click flips one row. The
footer says so when nothing is ticked. Ticking only marks rows for the existing buttons; removal is unchanged (Recycle Bin only
after confirmation and re-checks). Covered by the Old Files smoke.

My Mods, the simple Mods screen (owner instructions, 2026-11-11: "The mods tab right now is still our biggest hurdle... useless
right now", "it's still just a fucking jumble of numbers", approved the mockup "That's better yes" after the question that asked for
direct Mod Organizer 2 writes with snapshots and Undo, plus "a way to better track and know what steam workshop items are what").
Mods is reopened. The previous detailed view stays whole behind Advanced (setting `mods_view`; the photo-reference preview always
shows it); the detailed-view smokes open Advanced.
- `gg_desktop/mymods_ui.py`: opens on one game at a time (game picker; MO2 profile picker when there is more than one), one plain
  sentence, three cards (Health, Updates, Clashes; for Workshop: still listed, newer on Steam, space), What needs you with fix
  buttons, a searchable list of real mod names with an on/off switch each, drag to reorder, Undo, Refresh, Advanced.
- Writes, NEW and approved: `gg_desktop/mymods_core.py` changes only the chosen MO2 profile's modlist.txt: a mod on (+) / off (-),
  or the order. Before every write modlist.txt, plugins.txt and loadorder.txt are copied to `<config>/mod_snapshots/<profile hash>`
  (last 30 kept); Undo restores the newest snapshot only while modlist.txt is exactly what Game Grave wrote. Refused while Mod
  Organizer 2 runs and for links. Mod folders and plugins are never moved or deleted. Logged: mod_toggle, mod_order, mod_undo
  (readable in Undo Center). Screen order is MO2's order (the file is highest priority first, so it is reversed).
- Mod Doctor (`gg_desktop/mymods_doctor.py`, read only): plugin masters from each plugin's TES4 header (MAST); a master that only a
  switched-off mod provides becomes "Turn on <mod>"; masters nobody provides, missing mod folders, the same Nexus mod on twice,
  updates MO2 recorded (meta.ini newestVersion > version, with the Nexus files page), and clashes between switched-on mods (same
  file; the lower one in the list wins), bounded to 400,000 files. Nothing is called safe; a clash is explained, not judged.
- Steam Workshop (`gg_desktop/workshop_core.py`): items from steamapps/workshop/content/<app> and appworkshop_<app>.acf; titles,
  pictures, descriptions, tags and Steam's update time from Steam's public GetPublishedFileDetails (api.steampowered.com, no key),
  asked when that game is opened for items not cached in the last 3 days (skipped while a game runs), cached in
  `<config>/workshop_names.json`; preview pictures only from Steam's image hosts, cached in `<config>/workshop_previews`. "Newer
  version on Steam" = Steam's update time later than the installed copy's; Steam installs it. Items Steam no longer lists are
  marked. Open in Steam goes to the item page (unsubscribe there); Game Grave never deletes Workshop folders.
- Covered by `tests/test_mymods.py` and `tools/mymods_smoke.py` (fix button, Undo, a switch, reorder, refusal while MO2 runs,
  Workshop names, Advanced and back).

- Look (owner, 2026-11-11: "Make it sleeker looking and more modern and appealing to the eye"): the game's own library artwork
  (or a gradient tile) in the header, larger type, rounded inputs with a search icon, a status bar with an icon, cards with a
  coloured icon badge whose colour follows the status, each mod as its own rounded card row with hover, and pill badges. Same
  facts and controls; nothing new is claimed.

Banner art, third version (owner instruction, 2026-11-11: "the banner art needs changing too. I want it still hd quality abstract
but keep it computer and video games themed instead of just random shapes"). Every tab's header picture is replaced
(`tools/make_banner_art.py`, `gg_desktop/assets/brand/banner_*.jpg`, still 6000x500). Each tab gets a cluster of recognisable
gaming and PC objects as glowing neon line art (Overview: monitor, controller, WASD keys, pixel hearts; Ready Room: arcade joystick,
controller, crosshair, trophy; Games: cartridges, disc, controller; Mods: puzzle pieces, wrench, cube; Old Files: floppies, folder;
Other Storage: hard drive, SSDs; Captures: camera, film strip; Graveyard: tombstones, empty pixel hearts; Game DNA: pixel helix,
chip; Hardware: graphics card, CPU, RAM; Undo Center: rewind, cassette, clock; Settings: gears, sliders, toggle; AI Assistant: chat
bubbles, neural network, chip; More Tools: wrench, keyboard, screwdriver, mouse, headset) over a retro perspective grid floor
mirrored into a ceiling, pixel particles and circuit traces. Objects sit in the right two thirds and the middle band, the left stays
calm behind the title. No characters, logos, brand marks or words (the WASD keycaps are the only letters). Only the picture files
changed.

Graveyard ticking (owner instruction, 2026-11-12: "the graveyard should also have a way to shift click to select things and a
select all button"). Graveyard is reopened for this only: a "Select all" button in the footer (it reads "Clear selection" when
everything shown is ticked), and the same ticking as Old Files through `old_files_select.TickHelper` (double-click ticks or unticks,
Shift+click ticks the range from the last clicked row, Ctrl+click flips one). Ticking only marks items; removal is unchanged (the
existing per-item blockers, Never Touch rules, the per-run limit, Recycle Bin only after confirmation). Covered by the Graveyard smoke.

More Tools, tools made easy to follow (owner instruction, 2026-11-12: "polish the tools INSIDE the tabs and make them easy to
follow and use"; answers: start with More Tools, and fold technical lines into "Show technical details"). More Tools is reopened
for its tool windows only; the hub, tiles, tabs and side panels are unchanged. Other tabs' tools wait for the owner to name them.
- `gg_desktop/tools_shell.py` (display only) is the one layout: icon badge in the hub category's colour, title and one plain
  sentence, numbered steps that tick off, cards, "Show technical details" folded (registry values, commands, folders searched),
  a coloured result banner (green done, amber needs you, red stopped, blue working with a moving bar), Close on the left and
  the main action on the right with a live count ("Apply 2 changes", "Close 1 app", "Delete 12 files").
- `gg_desktop/tools_words.py` (pure, `tests/test_tools_words.py`) holds the plain sentences, Game Optimizer's plain states
  ("On", "Off", "Not set, Windows decides", the power plan's own name) and the banner colour for older result wording.
- Rebuilt on it: Windows Cleanup, Game Optimizer (each setting is a row with its current state as a pill), Memory Optimizer
  (memory use pill), Command Runner (exit code 0 says it usually worked, other codes say to read the output), File Associations,
  Junction Manager (Remove only enabled with a link selected; broken links called out), the Resurrection Kit menu (two big
  cards, the seven other kit tools folded as small cards), the Hash Checker result (green match, red different) and the kit
  set up / restore windows (steps, banner, Close on the left). The old second Startup list, unreachable since the tile opens
  Hardware, was removed.
- Unchanged: every confirmation still names the exact change (the folded technical lines are repeated there), every action
  is logged, nothing new is changed on the PC, and nothing is called safe. Covered by `tools/tools_windows_smoke.py`,
  `tools/tools_page_smoke.py` and `tools/kit_easy_smoke.py`.

First-launch welcome (owner instruction, 2026-11-14: a beta tester "is confused on the purpose of said app ... the app should be
able to speak for itself", then "its supposed to be an exe"). New window only: `gg_desktop/welcome_data.py` (pure wording and the
once-only rule, `tests/test_welcome.py`) and `gg_desktop/welcome_ui.py` (Qt), opened from `app.main()` after the window shows. Three
screens (what Game Grave is; Mod Bisect, Undo Center, Black Box; Soulbind, Hardware, AI Assistant), Skip intro, Back / Next, and
"Scan my games" on the last one, which calls the existing `start_scan`. Closing it any way saves `welcome_seen`; it never shows in
the photo-reference preview or when starting minimized. No tab, the shell, navigation or shared styles changed. Covered by
`tools/welcome_smoke.py`. The grouped sidebar with subtitles and an Overview "Start here" card were proposed but need the owner to
reopen the shell and Overview.

Organization pass (owner instruction, 2026-11-14: "lets focus on organizing these tools and tabs... if i click on a tool tab it
should just open... the tutorial needs to be a little more extensive along with an option to turn off on startup permanently, or
skip, or look at it again in the settings"; answers: "Grouped sidebar" with a new Fix Kit tab, and "One page, real tools" for More
Tools). This reopens the shared sidebar, Ready Room (its Black Box, Autopsy and Exhume strips move out), More Tools (hub layout),
Settings (one switch and one button) and the top bar's ? button. Everything else stays as locked.
- Sidebar (`gg_desktop/nav_groups.py` pure, `gg_desktop/nav_rail.py` Qt): five headings (Home; Library; Clean Up; Fix and Protect;
  PC and Help), each tab with one plain line under it, in a scroll area so it fits short windows. Route keys are unchanged; More
  Tools is shown as "Toolbox" (`nav_groups.display_name`, also used by AI Assistant hand-off buttons).
- Fix Kit (`gg_desktop/fix_kit_page.py`, banner `banner_fix_kit.jpg` from `tools/make_banner_art.py fix_kit`): cards for Mod Bisect
  (opens Mods > Bisect for this visit without changing the saved My Mods / Advanced choice) and Resurrection Kit (Set up a kit,
  Restore a game, More kit tools: the existing windows), then the Black Box, Autopsy and Exhume strips, unchanged, moved from
  Ready Room. Soulbind and Squad Sync stay in Ready Room.
- Strips (`feature_strip.collapsible`): a click anywhere on the header line opens or hides the strip; the Open / Hide button stays.
- Toolbox (`tools_data.CATEGORIES`): one page, no inner tab row, every tool once: Windows, Backups, Reports, Files, and "Also in
  Game Grave" (the tiles that only open another tab). The duplicate Temp Files, Clear Caches and Recording Tools tiles are gone.
- Welcome tour (`welcome_data.py`, `welcome_ui.py`): eight screens covering every sidebar group, a step count, arrow keys, Skip intro
  (shows again next start), "Don't show this at startup" (off for good) and finishing (turns startup off). Setting
  `welcome_at_startup` (default on) is a Settings switch in Startup & Behavior; "Watch the welcome tour" in Appearance and the ?
  button in the top bar open it any time without changing the startup choice. The old `welcome_seen` key is no longer read.
- Covered by `tests/test_nav_groups.py`, `tests/test_welcome.py`, `tests/test_tools.py`, `tools/welcome_smoke.py`, and the updated
  tools page, shell, hardware, first run, Black Box, Autopsy and Exhume smokes.
- Dropdown sidebar (owner, 2026-11-14: "make it sleeker and less cluttered on the left with panels.... maybe click it once and it
  drops down and minimizes"): each heading is a button with a chevron (`nav_rail.GroupHead`). One group is open at a time
  (`nav_groups.toggled`); a second click folds it away; going to a tab opens its group (`nav_rail.follow`, called from
  `page_for`). Opening slides down in 160 ms; folding is instant. Rows have one fixed width so nothing shifts when the scroll bar
  appears. Covered by `tests/test_nav_groups.py` and `tools/shell_polish_smoke.py`.

AI Assistant automation (owner instruction, 2026-11-14: "for the AI assistant if the user so chooses it should be able to automate
processes if possible. Like run these tools and programs for me"; answers: "One OK per plan" and routines "Yes, changes wait for OK").
AI Assistant is reopened for this: a request in the chat can become a plan, and the right column gains an Automation panel between
Local AI and Data Used. `app.py` only starts the routine timer. Everything else stays as locked.
- Off until the owner switches on "Let the assistant run tools" (`autopilot_on`, default off). Off, a request shows the plan as a
  preview with "Turn on and plan it"; nothing runs. On, the welcome line and the Assistant Mode metric say so ("Runs Tools").
- `gg_desktop/autopilot_core.py` (pure, `tests/test_autopilot.py`): a fixed ACTIONS list, nothing else is ever run and no typed
  command is ever run. Checks (read only): scan games, old temp files, memory use, driver updates (Windows Update), startup apps,
  newer Game Grave. Changes: delete old temp files, Game Mode on, background recording off, High performance power, put those back,
  close an app (asked normally), switch a startup app off, install the driver updates Windows offers (Windows asks to allow it).
  Questions ("what can I delete?") stay with the built-in answers; only requests become plans. Launchers are never suggested for
  closing; apps and startup apps are ticked only when the request names them.
- `gg_desktop/autopilot_run.py` (no Qt, every call injectable): `prepare` runs the checks straight away and fills in each change
  ("About 340 files, 1.2 GB", "Already set" skips); `run_change` reads the PC again before each change, uses the same `winpc` and
  `upkeep_core` functions as the Toolbox and Hardware screens, and writes one activity-log line per change ("AI Assistant").
- `gg_desktop/autopilot_ui.py`: the plan card in the chat (each step with Reads only / Change, its result and a status pill; changes
  can be unticked; Run all (N changes) shows ONE confirmation listing every change with its exact technical line; checks first, then
  changes, one at a time; a game starting stops the rest; Cancel). The plan and its results are saved with the chat; after a restart
  the card is shown read only ("Ask again to run it").
- Routines: a request with a schedule ("every Sunday at 9pm ...") offers Save as routine (up to 12, `autopilot_routines`; closing
  apps and startup switches are left out because they need the owner there). The timer wakes every 5 minutes (first look 90 s after
  start) and does nothing unless a routine is due, automation is on, and no game, scan or clean-up is running. A due routine runs
  its checks, then any change waits: a notice (Review and OK / Skip) and the plan in the "Routines" chat, run only by Run all. A
  routine missed while the PC was off runs once at the next start if within a day. Pause, Resume, Run now and Delete in the panel.
- Covered by `tests/test_autopilot.py`, `tools/autopilot_smoke.py` (off preview, turn on, checks, Run all with the confirmation,
  ready to play, game-running stop, Cancel, Save as routine, the timer, the notice, routine Run all, pause and delete) and the AI
  Assistant smoke. The feature list (`assistant_features.py`) has an Automation answer.

Scan results stay, with their time (owner instruction, 2026-11-14: "after scanning things the results should stay there unless i
hit rescan or scan again.... also with a timestamp of when the scan was"). This reopens the top bar (one caption) and adds one save
line after each scan in Old Files, Other Storage, Captures and Graveyard's leftover scan; their layouts, controls and rules are
unchanged.
- `gg_desktop/scan_cache.py`: after the PC scan and each tab's own scan, the results are written in the background to
  `<config>/last_scan.json` (slots: inventory, old_files, storage, captures, grave; 60 MB cap; written atomically). When Game Grave
  starts they are read back into the tabs, so nothing says "No scan yet" after a restart. Only a new scan replaces a slot.
  Files that are gone since the scan are dropped from the restored Old Files, recordings, screenshots and Captures lists; every
  action still re-checks a file before changing it. Only an allowlist of Game Grave's own result dataclasses is read back; a
  damaged slot is skipped. `GAME_GRAVE_SCAN_CACHE=0` turns it off (set for CI so one check never sees another's results).
- The top bar shows when the page's results were taken: "Last scan Today 5:40 PM" (PC scan), "Scanned ..." on Other Storage,
  Captures and Old Files (their own scans), "Leftovers scanned ..." on Graveyard, or "Not scanned yet". Updated on every page
  change and after every scan.
- Covered by `tests/test_scan_cache.py` and `tools/scan_cache_smoke.py` (scan, restart, results and time back, gone file
  dropped, Other Storage keeps its own time, a new scan replaces the results).

AI Assistant, every tool by asking (owner instruction, 2026-11-14: "Ai assistant needs to be comprehensive and helpful, if somebody
doesn't know how to do any of these tools or use them it should be easy enough for them to ask and it implement what ever they
want"). AI Assistant is reopened for its answers and automation; layout unchanged.
- Walkthroughs: `assistant_features.py` now covers every tool (34 entries: the Toolbox's Windows Cleanup, Game Optimizer, Memory
  Optimizer, Command Runner, File Associations, Junction Manager, Reports, Hash Checker, Save Vault, kits; Other Storage, Captures,
  Games, My Mods / Workshop, Scan PC, Never Touch, the welcome tour, plus the earlier ones), each with numbered steps from what the
  code does. Each feature has `opens` (the tool itself: a Toolbox window, kit setup, Mod Bisect, the tour, or a tab with its inner
  tab) and, when the automation can do it, `do` (the request that plans it). Answers show "Do it for me" (sends that request:
  a plan, nothing changes until Run all) and "Open <tool>".
- Routing: any how-to question ("how do I ...", "I don't know how to ...", "walk me through ...") that names a tool or a task
  ("free up memory", "clean temp files", "turn off a mod", "share my mods with a friend") gets that tool's walkthrough first. Tabs
  that also hold data (Other Storage, Captures, Games, My Mods, Scan PC, Memory Optimizer) answer data questions with data and
  only how-to questions with the guide. The performance answer offers "Get my PC ready to play".
- "Open X" / "take me to X" / "launch X" opens the tool straight away (no switch needed: opening changes nothing) and shows its
  walkthrough (`autopilot_ui.open_target`, `opens_for`).
- New automation: scan for leftovers (Graveyard), scan Other Storage, scan captures (run by the tabs' own scan functions, read only),
  and turn mods on or off by name in Mod Organizer 2 ("turn off skyui"): `check_mods` reads the selected profile of each MO2 setup
  and lists only mods the request names in full (`mod_named`: all real words of the mod's name, so "skyrim" never names a
  patch); `mod_off` / `mod_on` use the approved My Mods write (`mymods_core.set_enabled`: snapshot first, refused while MO2 runs,
  Undo in Mods > My Mods), one confirmation via Run all, logged. Caches go to Other Storage's review, never to the temp-file
  delete.
- Covered by `tests/test_assistant_answers.py` (every feature has steps and buttons; task questions find the right tool; every
  "do" request makes a plan), `tests/test_autopilot.py` (scans, mod names, mod switch) and `tools/autopilot_smoke.py` (walkthrough
  buttons, Open, Do it for me, "open the hash checker", "turn off skyui" with Run all, "scan for leftovers").

AI Assistant pop-out (owner instruction, 2026-11-14: "there needs to be an easy way to pop the ai assistant chat menu out as well so
you can follow along without swapping back and fourth losing track"). This adds one top-bar button (shown only while the AI Assistant
is on) and the Ctrl+Shift+A shortcut. No tab layout changes (a header button did not fit the chat at 960 px).
- `gg_desktop/assistant_popout.py`: the same chat in its own small window (460x720 by default, remembers position and size in
  `assistant_popout_geometry`), kept on top of other windows by default with a pin to switch that off (`assistant_popout_on_top`),
  New chat, and a button to open the full tab. A line under the chat says which tab the main window shows, and "how do I use
  this tab" asked there is answered about that tab (`assistant_page.here_question`).
- `assistant_page.send` now answers from the tab or the pop-out (`views`, `refresh_all`); plan cards are drawn in both and
  stay in step (`autopilot_ui.cards_of`). Asking from the pop-out never switches the main window's tab.
- Covered by the pop-out part of `tools/autopilot_smoke.py` (open from the top bar, follows the tab, this-tab question, a plan run
  from the pop-out, pin saved, position saved, Ctrl+Shift+A toggle).

Games, go straight to the files (owner instruction, 2026-11-14: "in the games tab there needs to be an option to go straight to
where the games / files are stored"). Games is reopened for this only.
- `gg_desktop/games_places.py` (pure, `tests/test_games_places.py`): only proven places: the install folder the launcher reported
  (when the record allows opening it), the library folder holding it, and save folders the save scanner labeled with this exact
  game name (never a similar name).
- The details panel's Install Location line has an Open button; a Saves line with its own Open button (a menu when there are
  several) appears when such save folders exist. The right-click menu starts with Open install folder (Ctrl+O), Open save folder
  (disabled with a hint when none is known) and Open library folder. The bottom Open Folder action stays. Opening changes nothing.
- Covered by `tools/games_triple_check.py` (Open buttons, menu entries, Ctrl+O, the exact-name save rule).

Quality-of-life pass, batch A (owner instruction, 2026-11-14: "like it all except for reopen... go ahead", to the list of 17).
Shell only; no tab layout changes. `gg_desktop/comfort_core.py` (pure, `tests/test_comfort.py`) and `gg_desktop/comfort.py`.
- Back: an arrow at the left of the top bar, Alt+Left and the mouse's back button return to the previous tab (`History`).
- Shortcuts: Ctrl+1..9 open the visible sidebar tabs in order; Ctrl+/ lists every shortcut; Ctrl+Shift+N opens notifications.
- Notification centre: the bell opens a list of finished jobs (PC scan, Old Files / Other Storage / Captures / leftover scans,
  driver installs, kits, Local AI, assistant plans and routines), newest 40 kept in `notices`, a red unread badge, Open buttons,
  Clear all, the scan status and warnings (what the bell used to show), Copy diagnostics and Shortcuts.
- Pop-up when a job finishes: bottom right, Open button, an optional extra action (used by Undo in batch B), gone after 8 s; a
  Windows tray message instead when Game Grave is minimized or hidden.
- "Paused while you play <game>" chip in the top bar while the Games tracker sees a game running (checked every 10 s; reads only).
- Copy diagnostics: version, Windows, scan counts, warnings, the last 20 error messages and activity lines, main switches; the user
  name is replaced in paths (`scrub`).
- Tray icon: Open, Pop out the AI Assistant, Scan PC, Notifications, "Keep running when closed" (`close_to_tray`, default on; close
  hides the window, a one-time tray message says how to quit), "Start with Windows (in the tray)" (installed app only: one value
  in the owner's own HKCU Run key, removed when switched off, logged), Quit. `--minimized` starts hidden in the tray.
  `GAME_GRAVE_TRAY=0` turns the tray off (set in CI so other checks close normally).
- Covered by `tests/test_comfort.py`, `tools/comfort_smoke.py` and the updated Overview check (the bell opens Notifications).

Quality-of-life pass, batch B (same owner instruction). This reopens, for these additions only, Other Storage and Captures
(ticking), Games, Mods, Old Files, Other Storage, Captures and Graveyard (one right-click entry and an empty-screen button);
their layouts, rules and removal paths are unchanged.
- Undo right after a removal: `CrimsonWindow.cleaning` is a property; when a clean-up starts, the ids of the recovery records are
  noted, and when it ends any NEW Recycle Bin record pops up "Moved to the Recycle Bin" with Undo and Open (Undo Center). Undo asks
  first, naming each path, then uses the same calls as Undo Center (`undo_actions.restore`: check each record, restore only
  AVAILABLE, at most 20, never overwrite). `recovery.py` is not edited. A job that recycles nothing shows no Undo.
- Other Storage gets a Select all / Clear selection button and the Old Files ticking (double-click, Shift+click, Ctrl+click);
  Captures gets Shift+click and Ctrl+click in the grid and the list (double-click still opens a capture).
- Sort and filter lists (accessible name starting with "Sort" or "Filter") are put back to the last choice per tab
  (`view_memory`) when the tab opens, only to a choice the list still offers. Search text and ticks are never kept.
- Right-click "Ask the assistant about this" on games, mods (one at a time), Old Files, Other Storage, Captures and Graveyard rows
  (`ask_about.py`, pure answers in `ask_about_core.py`). It opens the pop-out chat; a game is asked like a typed question, other
  rows are answered from the row (type, related game, size, date, where, why listed, Never Touch) with what each tab button would
  do. It never says an item is safe to remove and never switches the tab. Off, the entry says to turn the assistant on.
- Empty screens: Other Storage before its scan shows "Scan Other Storage" (or "Clear search"), Old Files before a scan "Scan Now",
  Captures "Add a capture folder" or "Clear filters", Games before the first scan "Scan PC (F5)" (`next_step.py`). Each button
  only starts the tab's existing action.
- Diagnostics now also take any other `C:\Users\<name>` out of paths. The notifications list is dark behind its rows.
- Covered by `tests/test_comfort.py`, `tests/test_ask_about.py`, `tools/comfort_smoke.py` (Undo with faked recovery calls, sort
  remembered, ask-about, next step).

Quality-of-life pass, batch C (same owner instruction). This reopens the top bar's search box and Scan PC button, Settings' update
controls (one button) and the PC scan's stages in `backend.py`; nothing else.
- One search for everything (`search_core.py` pure, `search_popup.py`): typing in the top box still filters the page you are on,
  and a list under the box shows matching tabs, tools (from `assistant_features`), games, mods, saves, old files and captures from
  the last scan (it reads nothing from disk). Arrow keys pick a result and Enter opens it (Enter without a pick keeps the page's own
  Enter, such as Overview's search window); a click opens it too; Esc closes the list. Opening goes to the tab with that tab's search
  set to the item, or opens the tool.
- Updates from inside the app (`update_install.py`, pure parts in `update_install_core.py`): after the update check finds a newer
  build, Settings shows "Download and install" and the launch check pops up "Update available" with Download. It asks first, then
  uses the Updater's own code (`updater/gg_updater.py`: newest release with installer and checksum, exact size, SHA-256 checked,
  thrown away on mismatch) to download into `<config>/updates`, checks free space, and logs update_download. "Install now" asks
  again, naming what happens, then starts a hidden PowerShell that waits for Game Grave to close, runs the verified installer
  (/SILENT /NORESTART /CLOSEAPPLICATIONS), records the build in the Updater's state file only when the installer exits 0, deletes
  the installer and opens Game Grave again; logged as update_install. Nothing downloads or installs without those two OKs.
- Faster rescans (`scan_parts.py`, `backend.scan_inventory(parts=, base=)`): F5 on Games and Ready Room rescans only games, on Mods
  only mods, on Captures only captures, and keeps the rest of the last scan; the Graveyard is rebuilt from the result. Right-click
  Scan PC for Everything, Games, Mods, Captures, Saves or Old files only. The Scan PC button, F5 elsewhere, and any scan before the
  first full one still scan everything. The finished notice says "Quick scan finished".
- Covered by `tests/test_search_core.py`, `tests/test_update_install.py`, `tests/test_scan_parts.py` and `tools/comfort_smoke.py`
  (search and open, the update flow with GitHub and the installer faked, F5 on Games scanning only games).

Quality-of-life pass, batch D (same owner instruction: the Toolbox layout for other tools). This reopens Hardware's Drivers & Startup
drivers column and Ready Room's Soulbind panel for layout only; their facts, controls and writes are unchanged.
- Drivers: numbered steps (Check, Tick what you want, Update) that tick off as the check, the ticking and the install finish; the
  maker's link moved left and Update all / Restart now to the right; every label in the column wraps, so long driver names no
  longer push "Check for driver updates" and other text past the right edge.
- Soulbind: numbered steps (Tick what you want, Set each value, Press Apply on a game) above Your preferences.
- My Mods already has the layout (status bar with the main button on the right, cards, Undo) and was left as it is. Squad Sync
  already has numbered steps.

Polish batch (owner instruction, 2026-11-14: "Do the whole polishing batch", to the list after the quality-of-life pass). Fixes and
small additions only; each names what it reopens.
- Overview: the "Scan Results & Locations" link showed a stray underscore (Qt reads "&" as a shortcut mark); written as "&&" there
  and on two older screens. An "Unknown" Old Files, Other Storage or Captures value now says why under it ("folder not found", "not
  scanned", "folders not readable") from the scan's own warnings, and its tooltip says what clicking does (`unknown_reason`).
- Games: the Install Location value is one line, shortened in the middle so the drive and the folder name both show, full path on
  hover.
- Ready Room / Soulbind: number boxes are wide enough for their largest value and unit.
- Hardware / Drivers & Startup: the row with Update all and Restart now sits under the scrolling list, always in view.
- Empty-screen next-step buttons use the red main-button style.
- Top bar after a quick scan: "Games scanned Today 11:20 PM · full scan Yesterday" (`Inventory.quick_parts`, `full_scanned_at`).
- Search results carry a coloured icon per group.
- First full scan: a window "Here's what Game Grave found" with the counts and three next steps picked from what was found (Mods,
  a Resurrection Kit, Old Files, Graveyard, Other Storage, the tour), each opening an existing tab or tool; shown once
  (`first_scan_summary_seen`), not modal, never after a quick scan or in the photo-reference preview (`first_scan.py`, pure
  `first_scan_core.py`). `GAME_GRAVE_FIRST_SCAN_CARD=0` turns it off in CI.
- Covered by `tests/test_first_scan.py`, `tests/test_overview_reason.py`, `tests/test_scan_parts.py` and `tools/comfort_smoke.py`.
- Owner rule (2026-11-14): new ideas must extend existing tools rather than add near-duplicates (for example, snapshot history
  belongs in the Resurrection Kit and an unattended crash hunt belongs in Mod Bisect).

Everyday features, added to existing tools (owner instruction, 2026-11-14: "I like it all. Continue to polish while adding those",
to four ideas for everyday players; owner rule: extend existing tools, no near-duplicates).
- Fix my game (AI Assistant automation and Black Box; `fixgame_core.py`, `autopilot_run._fix_check`): "my game won't start" /
  "fix Elden Ring" makes a plan. The check reads Black Box's crash records for the named game and names the file most crashes were
  in (graphics driver, DirectX, an overlay), lists open overlays known to hook games, checks Microsoft's Visual C++ 2015-2022
  runtime (registry) and d3dx9_43.dll, and Windows Update's drivers. Fixes, only after Run all and the one OK: Steam's own verify
  (steam://validate/<app id>, the real link named in the confirmation), closing an overlay (offered unticked), and installing
  Microsoft's runtime (downloaded from Microsoft hosts only, Authenticode signer must be Microsoft Corporation, then
  /install /passive /norestart through the Windows prompt). Other launchers get their own Verify steps in words. It never says a
  cause is certain. Black Box has "Check the usual fixes", which asks the same in the pop-out chat.
- Game Night (Squad Sync; `gamenight_core.py`, `gamenight_ui.py`): Squad Sync has two views, Match mods (unchanged) and Game night.
  A game night code holds the name you pick and your installed games (title, launcher, Steam app id, size); friends' codes are
  pasted from chat (found inside a message), kept in `game_night_friends` (8 at most). The list shows games everyone has first,
  then games one person still needs (with size). Matching is by Steam app id, else the exact cleaned title. Co-op / multiplayer
  tags come from Steam's public store (store.steampowered.com appdetails, categories only), asked for at most 25 matched games per
  compare, spaced out, cached in `steam_modes.json`, skipped while a game runs; unknown tags never hide a game.
- Never run out of space (Graveyard; `space_core.py`, `space_ui.py`): when a drive that holds games has under 40 GB or 10% free,
  the Graveyard shows a card and a scan raises one notice a day. It suggests only games with a real last-played time 90+ days ago,
  biggest first, until the drive is out of the low zone. Put to rest = the usual Resurrection Kit window (game picked, saved on the
  other drive with the most room, "Game Grave Kits"), then, once the kit is saved and checked, Steam's own uninstall
  (steam://uninstall/<app id>) after asking; other launchers are told in words. Bringing one back is Fix Kit > Restore a game.
  `GAME_GRAVE_SPACE_CARD=0` turns it off in CI. Kit window: `open_easy_setup(window, game, folder, after)`.
- Make it run better (Soulbind button and Games right-click; `tune_core.py`, `tune_ui.py`): a measured before/after test. Intel
  PresentMon 2.4.1 (MIT) is an optional one-time download from GitHub, pinned to the SHA-256 in winget's manifest
  (d74183e7...), kept in `<config>/tools`. Record runs PresentMon for 120 s on the game's biggest program inside its install folder
  (Windows prompt, since frame timing needs administrator rights). Try the changes applies the Game Optimizer settings with its
  backup (asked, logged); Record after; Autopsy compares; the verdict suggests keeping only a measured gain in average or 1% low
  FPS ("within noise" says so). Put back restores the backup. `tools/presentmon_real_check.py` downloads and runs it for real on CI.
- Covered by `tests/test_fixgame.py`, `tests/test_gamenight.py`, `tests/test_space.py`, `tests/test_tune.py`,
  `tools/autopilot_smoke.py` (Fix my game) and `tools/comfort_smoke.py` (Game Night, space card and Put to rest, Make it run better).

Sidebar groups stay open (owner instruction, 2026-11-15: "if i click to unfold them they should remain unfolded even if i click
on another tab and only fold back up when i click the same one again"). This replaces "one group open at a time" in the dropdown
sidebar: each heading opens or folds only its own group (`nav_groups.toggled` on a set); going to a tab opens that tab's group if
it was folded and folds nothing else (`open_for`); the open groups are kept in `nav_open_groups` and come back at the next start
(`saved_open`, unknown headings dropped). Covered by `tests/test_nav_groups.py` and `tools/shell_polish_smoke.py`.

AI Assistant, sleeker and remembers what it offered (owner instructions, 2026-11-15: "AI UI needs to be sleeker and beautiful to
follow and easy" and "it seems to forget things easily... i ask it to automate something it says i need to turn it on thats fine
but then i say proceed in the next text and it doesnt know"). AI Assistant layout and follow-ups are reopened; answers, sources,
automation rules and every confirmation are unchanged.
- Look: panels use one quiet border with a thin coloured top line instead of glowing coloured outlines (`accent`, also used by the
  Local AI and Automation panels); the numbers strip is hidden (still filled, for checks) and the mode is a pill in the chat header
  ("Read only" / "Runs tools (asks first)"); the Quick Prompts box is gone, so Conversations has the full height, and the same five
  prompts are chips above a rounded message box; "Answers use" chips sit under it. An empty chat shows "What can I help with?",
  the welcome paragraph and six suggestion cards (largest games, free up space, fix a game, play with friends, make a game run
  better, clean temp files); the pop-out shows them in one column. Softer message bubble and avatar.
- Follow-ups (`assistant_followup.py`, `assistant_page.follow_up`): a short "proceed / yes / go ahead / do it / run it / turn it
  on" acts on the newest assistant message in the same chat. After the "running tools is off" preview it turns running tools on
  and makes the plan (shown under the person's "proceed"); after a plan with waiting changes it presses Run all, whose one
  confirmation still comes first; after a walkthrough with "Do it for me" it asks that. A plan from before a restart is not run
  ("ask again"). "No / cancel" changes nothing and says so. With nothing offered, it says what it can do instead of guessing.
- Covered by `tests/test_followup.py`, `tools/autopilot_smoke.py` ("proceed" turns on and plans, "yes go ahead" runs with the
  confirmation) and `tools/assistant_page_smoke.py`.
- Simpler again (owner, 2026-11-15: "the AI chat box needs to be easy to follow and read on the eyes and simple"): a short
  welcome, the right-hand column (conversations, Local AI, automation) hidden behind a "Settings" toggle in the chat header
  (remembered as `assistant_side_open`), the "Answers use" row hidden, prompt chips only once a chat has messages, suggestion
  cards in two wrapping columns, and an icon-only Clear Chat, so the page has no sideways scroll at 960 pixels.

Crash Doctor (owner instructions, 2026-11-15: "implement crash doctor not just with organizer 2 but with vortex... and a way to
not have to use either"):
- Lives inside Mod Bisect, not as a new tool: the Fix Kit's Mod Bisect card has a "Crash Doctor" button, Mods > Bisect setup has
  "Let Crash Doctor Run The Tests", and the assistant knows it ("which mod is crashing my game"). It runs the same Bisect
  engine (`bisect_flow.Flow`) the owner answers by hand; it only answers for them.
- `crashdoctor_core.py` (pure, tested) and `crashdoctor_ui.py` (window and timer loop). Three ways to switch mods, picked per
  game, only those that exist are offered:
  - Mod Organizer 2: units are the profile's enabled mods; each test writes only the Bisect test copy of the profile
    (`bisect_apply.make_copy` / `write_test`), never the real profile. MO2 is started with `-p <copy> moshortcut://:<title>`
    using its own executable list (script-extender loaders first). Refused while MO2 is open.
  - Vortex: units are mods from `vortex.deployment*.json` (game folder or Data); for a test, files of mods that are off are moved
    into `_GameGrave_Crash_Doctor_Off` next to them. Paths that leave the game folder are ignored.
    Vortex's own database is still never edited (the earlier "not done" note stands); only deployed files move, and they are
    back before Vortex is used again, so it sees no change.
  - A folder of mods, no manager (Stardew Mods, BepInEx plugins, a Mods folder): each top-level file or folder is one mod; off
    mods move into `_GameGrave_Crash_Doctor_Off` inside it.
- New writes the owner asked for: moving mod files into and back out of that holding folder. The confirmation names the game,
  the method, the mod count, the folder and how the game is started, before anything moves. Every move is written to
  `crash-doctor.json` first; moving back never overwrites (a clash stays in the holding folder and is named). Nothing is
  deleted. Stop, closing the window, and the end of the search put everything back. Folders in use are remembered
  (`crash_doctor_active`); if Game Grave closed mid-test, the next start offers "Put back".
- Each test: switch, start the game (loader, game exe, Steam link or MO2), wait up to 2 minutes for it to appear, then watch.
  Closed early, or a Windows crash record for that game since the start, is "crash"; still running after the chosen time (1, 2
  or 5 minutes) is "fine" and Game Grave closes only the game's own programs (then MO2 it started); never appearing is "not
  sure". "It only crashes sometimes" repeats a fine test up to the engine's run count. At most 40 launches. Logged as
  `crash_doctor_start` / `crash_doctor_end`. Best for crashes at start-up or loading; it says so.
- One search finds every cause, not just the first: after a cause is pinned down the Bisect engine keeps it off and keeps
  testing the rest, up to 8 separate causes (two mods that only crash together count as one cause). (Owner, 2026-11-15:
  "Does it go through all of them and create a list or stops at the first sign of conflict? ... it should remember that and
  start again where it left off".)
- Carrying on: every answer is saved (the Bisect store, key `crash-doctor|method|game|folder`). Stop, closing the window,
  Game Grave closing, or the 40-launch limit puts every mod back and keeps the answers; the next Start for the same game and
  method asks "Continue where it left off?" (No forgets them). If the mods changed since, it says so and starts fresh. A
  finished search forgets its answers.
- Then what: the result names every cause, with a "Turn off <mod>" button. New writes the owner asked for: Folder and Vortex
  move the named mods' files into `_GameGrave_Turned_Off` (never deleted; "Turn them back on" moves them back, never
  overwriting; Vortex may redeploy them, which the result says); Mod Organizer 2 unticks them in the real profile through My
  Mods' `set_enabled`, which takes its usual snapshot so My Mods' Undo turns them back on. It asks first and names the mods
  and the change; logged as `crash_doctor_off` / `crash_doctor_on`.
- Covered by `tests/test_crashdoctor.py` (judging, loaders, MO2 executables, folder and Vortex moves on temp folders, never
  overwriting, confirmation words) and `tools/crashdoctor_smoke.py` (Vortex offered, folder run with a fake game that crashes
  only with one mod, the report names it, everything back, "Put back" after a closed run).
- Easy for anyone (owner, 2026-11-15: "needs to be easier for the average modder who doesnt know shit", then "implement" to
  the seven-part plan):
  - One screen, nothing to set up: Game Grave picks the modded game played most recently (or the one it was opened for),
    finds its mods (Mod Organizer 2, else Vortex, else a known mod folder: Mods, BepInEx/plugins, MelonLoader/Mods,
    archive/pc/mod, plugins, Baldur's Gate 3's AppData Mods; `find_mod_folder`) and how to start it, and says it in one
    sentence with an estimate ("Game Grave will test your 42 Skyrim mods installed with Vortex. It takes about 20 to 45
    minutes"). The earlier choices stay behind "Change game, mods or how it starts", opened by itself only when no mods are
    found. Estimates come from the search's size (`estimate`, `remaining`), are labelled "about" and never promised.
  - One question, "When does it crash?" (`WHEN`): on the main menu (60 s), loading a save (120 s), after playing a while
    (300 s and repeats, with an honest note that crashes later than that can't be caught), randomly (120 s and repeats).
  - Crash reports first: before a new search the same reports Mod Bisect reads (`bisect_tab.collect_reports`: crash logs
    near the game and in Documents, Windows crash records for the game) order the suspects. They never decide the answer.
  - Close it for me: Mod Organizer 2, Vortex or the game open is offered "Close them for you?" (asked first; a normal close
    request so they can save; nothing else is closed; logged `crash_doctor_close`).
  - Plain progress: "Test 3 of about 7 · 18 mods still suspected · about 12 minutes left · running 40 of 120 seconds", and a
    Stop button only while it runs.
  - Plain answer: "Found it: SkyUI is crashing your game." plus what that usually means (`HINTS`), the full report folded
    under "Show technical details", and three buttons: Turn it off (as above), Look it up online (a web search for the
    mod and game), Leave everything as it is.
  - Offered at the right moment: when a game the Games tracker saw running closes, and Windows recorded a crash in that
    game's folder in the last 90 seconds, and Crash Doctor can find its mods, a notice says "<game> just crashed. Find the
    mod causing it?" with "Find the mod". One crash-record query per closed game, never while another game runs or Crash
    Doctor is testing, at most once a day per game (`crash_doctor_offered`). `games_tracking.GameTracker` only gained a
    `game_closed` signal; playtime counting is unchanged.

Registry Cleanup (owner instruction, 2026-11-15: "for the hardware and updates tab there needs to be a Registry fixer for old
things no longer on the device, like CCleaners registery fixer... needs to be extensive and priority is not to break a users
PC"). Hardware is reopened for one new inner tab, "Registry Cleanup" (fourth, built the first time it is opened); Your PC,
Upgrade Advisor and Drivers & Startup are unchanged. `gg_desktop/registry_core.py` (pure, `tests/test_registry.py`),
`gg_desktop/registry_win.py` (winreg, reg export / import, the elevated script), `gg_desktop/registry_ui.py` (Qt).
- What it looks at (CCleaner's areas that can be proven): startup entries (HKCU/HKLM Run and RunOnce, WOW6432Node),
  uninstall list entries, App Paths, "Open with" applications (HKCU Classes\Applications), SharedDLLs counts, the MuiCache,
  compatibility Layers and Compatibility Assistant records, HTML Help / Help files, sound events (set to none, never deleted),
  and Windows Installer folder records (listed unticked). Review only, never changed: uninstall records that are Windows
  Installer (MSI) or Microsoft's, and services whose program is gone. ActiveX/COM, file-type classes, fonts, firewall rules
  and "obsolete software" keys are not touched at all: they can't be proven leftover and are where cleaners break PCs.
- Never breaking the PC: an entry is listed only when it names one absolute path on a drive letter (commands parsed;
  MsiExec, rundll32 handled, relative names and @resources skipped), the drive is present and FIXED (an unplugged USB or
  network drive never makes anything "missing"), the path is outside the Windows folder (32/64-bit redirection), and the file
  is really not there. Uninstall entries need both the uninstaller and the install folder gone, and are skipped when marked
  SystemComponent or a child update. One unreadable area never stops the rest.
- Fixing: nothing changes until Fix and one confirmation that lists every key or value exactly. A System Restore point is
  ticked by default (Windows makes at most one per 24 hours, and the result says when it didn't). Every key is exported with
  `reg export` into `<config>/registry_backups/<date>` with changes.json / changes.txt BEFORE anything changes; if any export
  fails nothing changes. Each entry is checked again right before it changes and left alone if its file came back. Your own
  entries change directly; all-users entries go through one Windows prompt (`upkeep_core.run_elevated`), and declining
  changes nothing. Only the exact value or key is removed, never a parent. At most 500 per fix. Undo last fix imports that
  backup (all-users through the prompt). Logged: registry_fix, registry_undo.
- Honest words: "points to a file that's no longer on this PC", never "safe", never "errors fixed", and the tab says a tidier
  registry doesn't make games faster. The assistant has a Registry Cleanup walkthrough.
- Covered by `tests/test_registry.py`, `tools/registry_smoke.py` (fake registry: nothing read before Scan, review items
  unclickable, unticked entries left out of the confirmation and the fix, Undo) and `tools/registry_real_check.py`, which on
  the Windows CI machine creates a test HKCU Run value and a test HKLM App Paths key pointing to a missing folder, runs the real
  scan, the real backup and fix (elevated, with a restore point asked for) and the real Undo, then removes its test entries.

Tab-by-tab review (owner instruction, 2026-11-15: "start going down the tabs one by one and testing the tools, determine what
makes sense and what needs reworking / tweaking / polished", then "Yes then proceed" to the Overview findings). Each tab is
reviewed, the findings are listed to the owner, and only the approved fixes are made; each entry below names what it reopens.
- Overview (all nine approved):
  - Recent Activity after a scan shows "Last scan <when>: N games, N mod locations, N Graveyard findings" and says changes will
    be listed there, instead of "history will appear here" with a scan link (scans are not activity-log events).
  - Storage legend values have a fixed width so "100.0%" is no longer cut; the bare " *" is gone from the legend and the cards:
    a partly measured card says "<name> · partly measured" and the hover text explains it.
  - The Mods card always says "Mods"; what was counted (mods or mod folders) is in its hover text.
  - Singular and plural wording in the scan-finished pop-up and scan line ("1 game", `reference_overview.counted`).
  - Scan Locations: Save rescans only when a folder was added or removed. The duplicate "Scan Results & Locations" link is gone;
    the header's Scan Locations button opens the same window and says so on hover.
  - Library pager uses back / next arrows (new `next` icon in `reference_widgets.ICONS`); the AI chat's Send and Open buttons use
    `next` instead of the down chevron.
  - Quick Actions: Fix a game (Fix Kit), Find a crashing mod (Crash Doctor), Free up space (Graveyard), Open Mods, Review Old
    Files, each with a hover line; the duplicate Scan PC and the misleading "Find Mods" are gone.
  - "Review cleanup in Graveyard" (was "Review Cleanup") is greyed until there is a scan.
  - Covered by the updated `tools/overview_live_smoke.py`.
- Ready Room (all nine approved, live page only; the photo reference preview keeps its slash and sample wording):
  - News line: "Steam couldn't be reached, so saved posts are shown · Not checked yet" (no "last checked not checked yet").
  - Empty Patch Watch: "No news yet. Press Refresh to get official Steam news for your games." with a Refresh button.
  - At a Glance: "No playtime yet", "No news yet", "Not on Steam, no news feed".
  - Mod Radar: "No mods found" / "Looks fine" / "Needs a look" with "N things to check"; stats "Mod folders", "Mods in
    profiles", "Things to check"; "Scan for Mods". Same facts as before.
  - Health ring shows "N of M" with "checks OK" instead of a percentage; check lines in plain words; "No mod manager (that's
    fine)" stays out of the count as before.
  - Soulbind's closed line says how many games can take the preferences and how many settings files Game Grave can read.
  - Squad Sync's "Use Steam's download command" reads "Get Workshop items through Steam" (same action and hover text).
  - Backup Now lists the save folders the last scan found ("<game> saves (<path>)") with "Choose another folder…"; the ZIP,
    confirmation and verification are unchanged.
  - The live header shows the Ready Room symbol like every other tab.
  - Covered by the Ready Room tests and `tools/ready_room_live_smoke.py` (the save picker offers the scanned folder).
- Games (all six approved):
  - One row of tabs with counts ("Installed (10)", kept whole by `games_fit` with the count after the words); the second chip
    row is hidden (its buttons still exist for the counts code).
  - Filters opens one panel: Launcher and "Only large games (100 GB or more)".
  - The launcher strip shows only launchers you have games from (and the one being filtered); the dividers follow.
  - "Updates (N)" without "+"; the hover text says the other installed games are kept up to date by their launchers.
  - Playtime reads "Not tracked yet" instead of "0s" when nothing was recorded.
  - "Library options" is a visible, named button in the search row (Connect game libraries, Refresh library data, artwork).
  - Covered by the updated `tools/games_triple_check.py`.
- Mods (approved 1 to 4, with switches for plain mod folders):
  - My Mods header: "Game crashing? Find the mod" opens Crash Doctor for the game shown.
  - The separate "Off" label next to a switched-off mod's switch is gone (labels that say something stay).
  - My Mods also lists games set up with Vortex (read from its deployment list, read-only, "Switch it in Vortex") and games
    with a plain mod folder found by `crashdoctor_core.find_mod_folder` (Stardew Mods, BepInEx plugins and the like), after
    Mod Organizer 2 and Workshop games and never for a game already shown through Mod Organizer 2. New write the owner
    approved: a plain-folder mod's switch moves it into `_GameGrave_Turned_Off` inside the mod folder and back (the same
    recorded, never-overwriting move as Crash Doctor's Turn it off; nothing deleted); Undo puts the last switch back; logged
    as mod_toggle. Kept-off mods are not tested by Crash Doctor.
  - Advanced Library opens on "Mods only", which leaves out the mod manager's own storage folders ("mods", "profiles");
    "All Types" shows them. A storage folder's main button is Open Folder, never Open in Conflicts.
  - Covered by `tools/mymods_smoke.py` (folder switch off and Undo, crash button, Vortex read-only).
- Captures (all six approved): "Move to Recycle Bin…" (was "Delete…", same verified Recycle Bin path), "Review later in
  Graveyard" (was "Add to Graveyard"), the card "Older than 6 months" (was "Cleanup Candidates", same rule), "Not matched to a
  game" on screen for the internal "Unverified" and the file name as the details title, a visible "Tick extra copies (keeps
  the oldest)" button after Find Duplicates, and capture folders shown as name · type · parent folder with the full path on
  hover and no sideways scroll, so the folder buttons wrap instead of running off at 1280. Covered by
  `tools/captures_page_smoke.py`.
- Old Files (all seven approved): "Move to Recycle Bin…" and "Review later in Graveyard" (same actions); the Location column
  shortens in the middle with the full path on hover; "Scan the whole drive (slower)" with a line saying what Off scans; the
  tab reads "Installers" (key and hover keep "Unused Installers"); the ticking tips moved into the selection count's hover
  text; the finished pop-up says "Found N files not changed in 6+ months. Age alone doesn't prove a file is unused."
  (`old_files.short_summary`; the protected `old_files_data.py` is unchanged and its `summary` keeps the detailed numbers); the details picture is the type's icon in the
  type's colour instead of initials. Covered by `tools/old_files_page_smoke.py`.
- Other Storage (all five approved): "Move to Recycle Bin…" and "Review later in Graveyard"; in a narrow window the cards and
  tabs use whole short words (full words on hover) and the Items and Type columns step aside below 1100 px
  (`gg_desktop/narrow_fit.py`, display only, reusable by other tabs); "Shader cache of an uninstalled Steam game (app N)"
  (still review only); the finished pop-up says "Found N items (size) in the N places Game Grave checks"; the "Cleanup
  Assistant" tab reads "Can clear here" with its rule on hover (key unchanged). Covered by `tools/other_storage_page_smoke.py`.
- Graveyard (all six approved): "Move to Recycle Bin…" (same choices menu, Recycle Bin only) and "Restore from Recycle Bin"
  (opens Undo Center as before); the leftover-scan pop-up says "Found N leftovers (size) in the places Game Grave checks"
  instead of Other Storage's message; the Related column and details show plain words for the scanner's wording
  (`grave_page.PLAIN_RELATED`; `graveyard.py` and `core.py` are protected and unchanged; the original is on hover); in a
  narrow window the cards use whole short words and Last Touched and Evidence step aside (`narrow_fit`, tabs keep their
  counts); an item with no game shows its type icon instead of the "GG" placeholder. Covered by `tools/grave_page_smoke.py`.
- Fix Kit (all five approved): Crash Doctor's answer screen hides the question, Change link and Start while an answer is
  shown, with Leave everything as it is / Look it up online / Turn it off on their own row (setup comes back after Leave
  or Turn it off); the first card is "Game crashing or won't start?" with Check the usual fixes (pick a game, then the
  same AI Assistant plan as Black Box), Find the crashing mod (Crash Doctor) and Mod Bisect, step by step; Black Box shows
  "Find the crashing mod" for games Crash Doctor can find mods for; Mod Bisect's setup buttons read "These are the mods I
  added recently", "Pick a downloaded pack…" and "Let Crash Doctor run the tests"; Autopsy's empty line mentions Make it
  run better. Covered by `tools/crashdoctor_smoke.py` and `tools/bisect_tab_smoke.py`.
- Game DNA (all four approved): Top Locations shows what each place is ("Game install folder · path") shortened in the middle
  with the full path on hover; each Cleanup Suggestion is a link "… → Other Storage / Captures / Graveyard" that opens that
  tab filtered to the game (no tick boxes; Review & Clean opens the first one); "Open in Graveyard" (was "Add to
  Graveyard"; it always opened the game's Graveyard entry); in a narrow window the cards and tabs use whole short words and
  big values shrink instead of being cut (`narrow_fit` now also escapes "&" in tab names and fits values). Covered by
  `tools/dna_page_smoke.py`.
- Undo Center (all five approved): the Item / Target column keeps its room (Size steps aside below 1400 px and Game / Source
  below 1100 px, `narrow_fit` now takes a per-column width); the Action column shows whole short words ("Scanned",
  "Skipped", "Turned on") with the full wording on hover; no size reads "—"; the list is called "History"; Registry Cleanup
  and Crash Doctor events read in plain words with where to undo them (`undo_data.FEATURE_EVENTS`); narrow cards use whole
  short words. Restoring is unchanged (`recovery.py` untouched). Covered by `tools/undo_page_smoke.py`.
- Hardware (all three approved): Upgrade Advisor's move-games notes link "Open Games" and the low-space note "Open Toolbox"
  (was "Open More Tools"); Registry Cleanup's tree uses one tick-box style for ticked, unticked and partly ticked groups;
  the RAM card adds "Running slower than rated: the memory profile (XMP or EXPO) may be off in your BIOS. Game Grave doesn't
  change the BIOS" only when the running speed is under 95% of the rated one. Covered by `tests/test_hardware.py` and the
  hardware and registry smokes.
- Toolbox (all six approved): Backups has two tiles, "Back up a Folder" (the Save Vault ZIP of any folder; replaces Game,
  Save and Mod Backup, which were the same tool) and Resurrection Kit; the Quick Actions column, which repeated the tiles, is
  hidden; Windows has a Registry Cleanup tile that opens Hardware > Registry Cleanup; the leftover "TOOLKIT" chip is gone;
  System Health shows "Measuring…" until the first CPU reading; the Captures tile is called "Captures". Covered by
  `tests/test_tools.py` and `tools/tools_page_smoke.py`.
- AI Assistant (all six approved): answers say "Open Toolbox" and "Back up a Folder (Toolbox)" (were "Open More Tools" and
  "Save Vault"); help answers put the tool name on its own bold line instead of "Windows Cleanup: Windows Cleanup…"
  (`assistant_features.explain`); the mode badge reads "Tools: Off" or "Tools: Ask first" and clicking it opens the
  settings panel at "Let the assistant run tools" (the switch still decides; the badge changes nothing itself); Clear chat
  uses an eraser icon instead of the refresh arrow and still asks first; a game row's button is "Show", which opens Games
  filtered to that game (nothing is launched); plan cards show a tick box only on a change still waiting for your OK, and
  steps of a plan made while tools are off read "Off" instead of "Waiting". Covered by `tests/test_assistant.py` and
  `tools/assistant_page_smoke.py`.
- Settings (all six approved):
  - One start-up entry. Settings > General "Launch with Windows" and the tray's "Start with Windows" now both use
    `settings_system` and the single HKCU\Software\Microsoft\Windows\CurrentVersion\Run value `GameGrave`. Older tray
    menus wrote a second value `Game Grave` (with --minimized), which could start the app twice; it is read as on and
    removed whenever either switch changes, but only when it points at this Game Grave. Changes are logged
    (`start_with_windows` from the tray, "Settings changed" from Apply). The tray no longer turns on Start minimized; that
    stays its own switch under General.
  - Notifications page: the old "no pop-up alerts, runs nothing in the background" text was untrue and is gone. Real
    switches, staged and saved by Apply: Pop-up notices (`popup_notices`, off keeps notices on the bell), A game just
    crashed (`crash_notice`, read by `crashdoctor_ui.watch_crashes`), Low disk space (`low_space_notice`, read by
    `space_ui.notify_if_low`), Keep running when closed (`close_to_tray`, the same setting as the tray menu item).
  - Protection: built-in rules show a green check mark "On" instead of switches that looked flippable; its button is
    "Protect a Folder". Never Touch Rules: the Protect a Folder and Remove… buttons sit above the list so they never scroll
    out of view.
  - Appearance: removed the stray "Open Toolbox…" button; Theme and Language show as plain text, not drop-down lookalikes;
    Language & Region is only on Appearance (no longer repeated on General).
  - Scanning: "Files idle after" is "Old Files: unused for", "Graveyard age signal" is "Graveyard: flag as old after".
  Covered by `tests/test_settings.py` (old tray entry) and `tools/settings_page_smoke.py` (notice switch round trip).
- Wording sweep across all tabs (approved): the Mod Bisect test profile note no longer says "Safe to remove" (now "You can
  delete this profile in Mod Organizer 2 when you're done"); the last two "Add to Graveyard" buttons (library and storage
  screens) and the Old Files help text say "Review later in Graveyard"; dashes in on-screen text are gone: sorts read
  "Name (A to Z)", page counts "1-50 of 200" (including `ui_paging`), size filters "100 MB to 1 GB", joins use a colon or
  a dot, and the Ready Room sample patch notes use colons. A lone "—" that stands for "not known" stays, as approved.
  One dash remains in the protected `gg_desktop/mod_conflicts.py` ("File overlap — review load order"); it is not edited
  because the photo reference guard locks that file.

AI Assistant, smarter (owner instruction, 2026-11-16: "the AI assistant is still just super bare bones and needs to be very
specific questions in order to run", then, with the Large model downloaded, "do all of that" to the plan). AI Assistant is
reopened for its answers and the local AI; layout unchanged. Honesty rules unchanged: nothing is promised safe to delete,
sizes stay reported, nothing is changed without the plan's one OK.
- Local AI (`local_ai_prompt.py`, `local_ai_ui.py`, `local_ai_core.py`):
  - New instructions: understand loose questions, work things out from the PC facts (add up, compare, match a game to its
    saves and mods), answer general gaming and modding know-how from its own knowledge and say it's general advice, say what
    is missing instead of giving up, never invent PC facts. Plain text, no markdown.
  - Much fuller PC facts (`facts_digest`, capped at `CONTEXT_CHARS`): up to 80 games with each game's mod folders, labeled
    save folders and capture count; up to 40 mods; save folders; Other Storage by type with the biggest items; old files;
    captures by game; the last 10 history and activity records; hardware and drives. Sources switched off stay out.
  - The keyword answer is no longer handed over when it missed (`NO_LOOKUP`: unknown, help, suggest); a real lookup still is,
    and its rows and buttons stay beside the AI's words.
  - Safety filter narrowed to real promises (`FORBIDDEN`: "safe to delete/remove/clear", "freed 12 GB", "I deleted"); "your
    saves are safe" is fine. A blocked reply is retried once with a reminder (`RETRY_NOTE`); broken twice, the built-in
    answer shows with a note saying so.
  - Medium and Large reason before answering (`THINKS`, no "/no_think", up to 2,600 tokens, "Thinking it through on this
    PC…"); Small stays quick. Context 12,288 tokens for Medium and Large, 8,192 for Small (`CONTEXT`). The last six
    exchanges of the chat are kept. Unfinished thinking never shows.
  - A plain request ("can you tidy up my temp stuff") can become a plan: the model may answer "PLAN: <job>" with one of the
    jobs the automation already knows (`requests_list`, from `assistant_features` "do" requests); anything else is ignored.
    The plan is the usual one (preview when running tools is off, Run all and its one confirmation when on).
- Built-in assistant (`gg_desktop/assistant_understand.py`, pure, `tests/test_assistant_understand.py`), used by
  `assistant_page.send` in front of the unchanged keyword answers:
  - Slang and typos become the words the answers know ("hogging my c drive", "pics", "vids", "ctd", "lagging", "wat",
    "biggets", "storge"); the typo list is read from the engine's compiled keywords, so it works in the installed app.
    Loosely typed game names are matched ("cyber punk", "stafield") and put back exactly; a name it doesn't have is never
    guessed.
  - Follow-ups use the chat (`last_exchange`): "what about Cyberpunk?", "and Hades?", a bare game name, "the second one",
    "tell me more", "why?" (names where the last answer came from).
  - Two questions in one message get two answers ("how big is Starfield and when did I last play Cyberpunk").
  - A miss is never "I don't have an answer": it says it isn't sure and offers its three best guesses as buttons that ask
    them (`q:` hand-offs), plus a pointer to the local AI when that is off.
  - Game questions: "is Hades modded" leads with the mod folder count; the game record gains its labeled save folders.
  - Loosely worded requests also become plans ("nuke my temp files" plans the temp clean-up), through the same automation.
- Covered by `tests/test_assistant_understand.py`, `tests/test_local_ai.py` and `tools/assistant_page_smoke.py` (best-guess
  buttons, the retry, the twice-broken note).

AI Assistant, knows the app and checks the PC (owner instruction, 2026-11-16: "how can we polish it even more so that it
knows everything about the app and can accurately determine what to do on a users system?", "yes" to the six-part plan, and
"needs to be extensive so users can solve problems without having to email us"). AI Assistant is reopened for the local AI
and its answers; layout unchanged except one "Not helpful" button under each answer. Honesty rules unchanged.
- Lookups (`gg_desktop/local_ai_tools.py`, pure; reads injected through `local_ai_ui.lookup_context`): the model asks Game
  Grave before answering, through llama-server's tool calls (`--jinja`; Qwen's written `<tool_call>` form is read too), at
  most 6 per question, the last round must answer in words. All read only: look_up_game, game_mods (Mod Organizer 2 profile
  mods on and off, mod folders in the install), game_crashes (Black Box records and the file each crash was in), pc_status
  (parts, memory speed against rated, drives), open_apps (and game overlays), startup_apps, runtimes (Visual C++ and DirectX
  9 files), game_storage, app_help (the full feature steps), tab_help, known_fixes, explain_error, game_grave_state (the tab
  open and the game selected on Games, automation, routines, protection rules), recent_activity. A failing read becomes a
  note to the model, never a crash. Answers show "Checked: <what>" chips.
- Plans with targets: the model's make_plan picks jobs from a fixed list (`JOBS`) with a target where needed (close an app,
  stop a startup app, a mod on or off, fix a game); `plan_steps` turns them into the existing automation steps and drops
  anything else (named in the reply as "left out"). The plan is the same card (`autopilot_ui.post_plan`): preview when
  running tools is off, Run all and its one confirmation when on.
- Self-help knowledge (`gg_desktop/local_ai_knowledge.py`, pure): what every tab has, the usual fixes in order for common
  problems (won't start, crashes while playing, stutter, mods not loading, out of space, black screen, controller, slow
  downloads, lost saves, broken after an update; Game Grave steps first, marked with where), notes for popular modded games,
  and what common errors mean (Visual C++ and DirectX DLLs, steam_api, 0xc0000005, 0xc000007b, 0xc0000142, 0xc0000409,
  device hung or removed, Vulkan, out of video memory, anti-cheat, graphics driver files, script extenders, .NET). All
  labelled general known fixes, never "your PC" and never "safe". The built-in assistant uses it too: pasted error text gets
  "what that usually means", a described problem gets the usual fixes, before the best-guess buttons.
- Prompt: today's date, the tab open and the selected game, shorter facts (lookups fetch the rest), rules to check the likely
  causes of a problem before advising, never call a cause certain, solve it step by step in the chat, and say exactly what to
  click.
- Answer check (`problems`): sizes in a reply must match a size Game Grave has (any item, a pair of items, the games total,
  drives, memory or a lookup result, within about 6%), and "you have X installed" must name an installed game. A mismatch
  is sent back once for correction; if it still doesn't match, the answer shows with "(Double-check: …)".
- Speed: the same system text is reused with llama-server's prompt cache (`cache_prompt`); the model stays loaded 20 minutes
  while the assistant tab or pop-out is open (5 otherwise, and still stops when a game runs).
- Not helpful: keeps the question and answer in this PC's settings (`assistant_feedback`, newest 50) and copies a report
  (version, model, question, answer, sources) to paste if the user wants to send it. Nothing is sent by itself.
- Question bench (`tools/local_ai_bench.py`): 60 real questions with expected lookups, plan jobs, facts and forbidden words,
  run through the REAL Small model by `tools/local_ai_real_check.py` on the Windows CI machine (20-minute budget,
  `GG_BENCH_MINUTES`), every miss printed for tuning; it fails under 50% so regressions are caught.
- Covered by `tests/test_local_ai_tools.py` (lookups, failing reads, plans, the loop, text-written calls, the answer check,
  knowledge), `tests/test_local_ai.py`, `tests/test_assistant_understand.py` and `tools/assistant_page_smoke.py` (a lookup
  then an answer with "Checked: Games", a wrong size corrected, a model plan with a dropped job, Not helpful).
- First real-model bench (Small, CI): 8 of 16. It answered from the facts correctly but skipped lookups on problem and mod
  questions, once gave another game's mod, and told the user to "use the Game Crashes tool". Fixes: Game Grave now runs the
  obvious lookups itself before the model answers (`local_ai_tools.prefetch`: crashes, known fixes, runtimes and open apps
  for a problem; the game's mods; PC status; startup apps; the error guide for pasted errors; the manual for how-to; recent
  activity; Game Grave's state), the global mods list is left out when lookups are on so games can't be mixed up, the rules
  forbid naming a lookup to the user, and the per-question quick lookup moved out of the system text so the prompt cache
  reuses it. The bench counts Game Grave's own lookups, and each CI run starts at a different question
  (`GITHUB_RUN_NUMBER`) so all 60 get asked over a few runs.
- Second bench run: 16 of 25 (64%), answers 3 to 10 times faster thanks to the prompt cache. Fixes from it: one shared
  `local_ai_tools.answer` (lookups, the rule retry, the answer check) used by both the app and the bench; a prompt too long
  for the model's window (HTTP 400) is retried with shorter lookup results; lookup results are shortened by keeping fewer
  items so they stay valid JSON (`fit`); Small now gets a 12,288-token window; the rules block reporting a change as done
  ("your settings have been restored") and tell the model to answer general questions about games that aren't installed;
  "fix <game>" and "put my Windows settings back" are planned by Game Grave's own request reading before the model is asked
  (as the app does), and the bench follows the same order.
- Third bench run: crash questions are planned by Game Grave's fix-my-game plan before the model (as in the app), hardware,
  mods, errors and Game Grave state answered correctly; misses were how-to answers naming the wrong feature and problems the
  prefetch didn't catch. Fixes: app_help ranks with the built-in walkthrough routing first (`assistant_engine` feature
  answer, then `find_feature`) and returns `best_match`; lookups say where to act (startup apps: Hardware > Drivers &
  Startup; mods: Mods > My Mods; crashes: Fix Kit > Black Box); a new space_use lookup (biggest games, caches, old files,
  captures, drives) runs first for "what's eating my storage"; the problem prefetch also catches "aren't loading", "not
  detected", "goes black", lost saves and slow downloads; how-to questions always get the manual. The bench accepts either
  a lookup or the fix plan for crash questions.
- Fourth bench run: 16 of 17 (94%) on questions 16 to 32. Last fixes: known fixes and the error guide say "In Game Grave:"
  instead of the internal "GG:" mark; a plan job whose target names nothing real ("Mod Organizer 2 mod", "all") is dropped
  (`VAGUE`); a question ("how do I find which mod is crashing my game") is never offered make_plan, only a request is
  (`autopilot_core.is_request`).
- Fifth bench run: 37 of 39 (95%) on questions 31 to 60 and 1 to 9. The two misses are fixed: a how-to question gets the
  manual first and no diagnosis lookups (runtimes, open apps) that pulled the Small model off topic, and "is there a newer
  Game Grave" gets the Check for Updates manual entry (it stays a question; the built-in answer covers it, as before).
- Sixth bench run: 40 of 45 (89%) on another slice. Fixes: lookups read last-played times as Unix seconds (they showed
  "unknown days ago"); a well-known game that isn't installed ("why does Skyrim need SKSE") gets its general notes first
  instead of "it isn't on your PC"; a model that only says "let me look that up" is told once to go ahead and look.
- Seventh bench run: 56 of 60 (93%), the whole bench in one run. Last fixes: memory, graphics and processor questions
  look up PC status before drive space; a tab named in the question gets tab_help; game_grave_state is only offered when the
  question is about Game Grave itself (the Small model reached for it on unrelated questions); "crashing" finds the
  crash fixes; a lookup result echoed back as the answer is treated as no answer and retried.

AI Assistant extras and the last dash (owner instruction, 2026-11-16: "go ahead", to the list of what was waiting on them:
the five remaining assistant ideas and unlocking the protected file with the last on-screen dash). AI Assistant is reopened
for these; `app.py` gains one call after a scan; Mods' conflict wording changes in one place.
- Undo by asking (`assistant_memory.is_undo` / `undo_steps`): "undo that" / "put it back" plans the reverse of the newest
  plan's finished changes in this chat through the existing paths: Game Mode, recording and power plan back through Game
  Optimizer's backup (`undo_optimizer`), a mod switched back on or off (`mod_on` / `mod_off`, My Mods' snapshot write), and a
  startup app switched back on (new action `startup_on`, Task Manager's same StartupApproved switch). It is a normal plan:
  nothing changes until Run all. What can't be undone is said plainly (deleted temp files, closed apps, launcher verifies,
  runtimes and drivers, with where to roll them back).
- Fix history (`fix_history`, newest 20 per game): when a fix-my-game plan finishes, what was tried is recorded for that game
  and the chat asks "Did that fix <game>?" with Yes / No buttons (typed answers work too). "Still broken" is recorded and
  answered with the next things to try (the known fixes it hasn't done, Crash Doctor, Fix Kit). The local AI gets a
  tried_before lookup, run first for a problem with a game that has history, and is told not to repeat a fix that didn't help.
- Notes (`assistant_notes`, up to 40): "remember that …" saves a note, "what do you remember" lists them with Forget buttons,
  "forget note 2" / "forget <words>" / "forget all notes" removes them. The local AI gets them in its instructions. Kept only in
  this PC's settings; nothing is sent anywhere. A manual entry "Assistant notes and undo" explains all three.
- Scan news (`assistant_page.after_scan`, `assistant_memory.scan_news`): after a scan, when the chat already has messages and
  something important changed (a game drive almost full, games added or removed, new mod locations), one assistant line says
  so, with Open Graveyard for low space. It reads only and never runs anything.
- Extra Large model: Qwen3 14B Q4_K_M (`Qwen/Qwen3-14B-GGUF`, about 9 GB) in the Local AI panel with a plain warning (12 GB+
  graphics card, 32 GB memory, slow on less); the empty-chat card still offers the first three sizes. It reasons like Medium
  and Large. The download cap is 11 GB; the real CI check resolves its file and fingerprint with the others.
- An empty model reply is asked once more for the answer itself; if it is still empty the built-in answer shows with "The
  local AI didn't give an answer" instead of the safety-rules note.
- Mods: the conflict kind reads "File overlap: review load order". `gg_desktop/mod_conflicts.py` is still locked by
  `tools/photo_reference_guard.py`; the guard now applies this one approved wording change to the baseline before comparing,
  so any other edit still fails.
- Covered by `tests/test_assistant_memory.py`, `tests/test_local_ai_tools.py` (empty reply), `tests/test_local_ai.py` (four
  sizes) and `tools/autopilot_smoke.py` ("undo that" after ready-to-play, notes round trip, "Did that fix Elden Ring?" and
  "No, still broken").
- Bench after the extras: 40 of 41 (98%). The Extra Large file resolved (Qwen3-14B-Q4_K_M.gguf, 8.38 GB, fingerprint
  checked). The one miss was the Small model replying a bare "None" to a DXGI error; that now counts as no answer, so it is
  asked once more and otherwise the built-in error explanation shows.

AI Assistant, easier to use (owner instruction, 2026-11-16: "what else to make the AI more user friendly?", then "go" to the
list of ten). AI Assistant is reopened for these; the shared warning box gains one button while the assistant is on.
Honesty rules unchanged: nothing is called safe, sizes stay reported, nothing changes without the plan's one OK.
- Live answers: the local AI's words appear as they are written (llama-server streaming), passed through the same safety
  filter first; while it looks things up the line under the chat says what it is checking ("Checking the crashes Windows recorded…").
  The finished answer is still checked as before and can replace the streamed words.
- Recommended size: the Local AI panel and the empty-chat card mark the size that fits this PC from Windows' memory and
  graphics memory figures (`local_ai_core.recommend`: Extra Large needs 12 GB graphics memory and 32 GB memory, Large 8 and
  16, Medium 4 GB graphics or 12 GB memory, else Small). The card always offers the recommended size; nothing is downloaded
  without the usual confirmation.
- Clickable answers (`gg_desktop/assistant_links.py`, pure): installed game names open Games filtered to that game, tab names
  open the tab (the Toolbox name opens More Tools), Windows folder paths open in File Explorer. Opening changes nothing; the
  answer text is escaped, so nothing else in it becomes a link.
- Next questions: up to three follow-up buttons under the newest answer that fit it ("Is Starfield modded?", "Check my
  drivers"), plus Simpler and More detail under a Local AI answer. Each one only asks.
- Ask the assistant from any warning: with the assistant on, Game Grave's warning box has "Ask the assistant", which opens
  the pop-out and asks what the warning means. With it off the warning is the plain box as before.
- Attach a log: a file button next to the message box (and dropping a file on it) attaches a .log, .txt, .ini, .cfg, .json,
  .xml or .csv file. The file is only read (the last 4 MB of a bigger one); the lines that stand out (errors, exceptions,
  crash codes, DLLs, missing files, with the line before each) are added to the question, up to 25 lines.
- Guided troubleshooting (`gg_desktop/assistant_guide.py`, pure): "help me fix <game>" or "troubleshoot … step by step" asks
  what is wrong if it wasn't said, then gives the usual fixes one at a time with "Did that work?" (Yes / No, next step / Skip /
  Stop) and, where Game Grave can do the step, a button that asks for it (a plan still waits for Run all). Each answer is
  kept in the game's fix history, and when every step was tried it says so and points to Crash Doctor and Fix Kit. A tool
  walkthrough ("walk me through mod bisect") is unchanged.
- Explain things for: New to PC gaming / In between / I know my way around (`assistant_level`), in the settings column. It
  changes only how the Local AI explains; the built-in answers stay the same.
- Search and pins: a Search chats box over Conversations finds chats by any word in their questions or answers; Pin keeps an
  answer (30 at most, `assistant_pins`) under "Pinned answers" at the top of the list, which opens a window to read, copy or
  unpin them. Only this PC's settings are used.
- Tab names: the Local AI's feature list and the manual lookup use the sidebar's names (Toolbox, not More Tools).
- Covered by `tests/test_assistant_links.py`, `tests/test_assistant_guide.py`, `tests/test_assistant_memory.py` (level),
  `tests/test_local_ai.py` (recommended size) and `tools/assistant_page_smoke.py` (links, follow-up buttons, pin and search,
  the guided flow and its fix history, an attached log left unchanged, the level setting, Ask the assistant on a warning).

The Gravekeeper (owner instructions, 2026-11-16: the assistant "just feels like I'm talking to a scripted NPC", then "Add all" to
the plan: the model does the talking, clean answers, a voice, longer memory, Qwen 3.5, a Basic label, plus speaking first, game
knowledge, memory across chats, pictures, game talk, a character, narrated checks, reacting to results, voice, and learning from
corrections). AI Assistant is reopened for this; the crash notice gains one path and the icon set gains two icons. The character
starts as "the Gravekeeper" (the owner may rename it). Honesty rules unchanged and now enforced in code on every reply
(`clean_reply`, `problems`): nothing called safe to delete, no space called freed, no change reported as done, sizes and installed
games must match the data; nothing on the PC changes without the plan's one OK.
- Model first (`gg_desktop/gravekeeper.py`, pure; `local_ai_ui.agent_async`; `assistant_page.model_send` / `model_reply`): with
  the Local AI switched on and no game running, every message goes to the model with the whole chat (10 exchanges, plans written
  out). The scripted paths (guided steps, notes, undo, "go ahead", plans, greetings) are its tools instead: remember, forget,
  undo_last, run_waiting_plan, turn_on_running_tools, record_fix_result, offer_button (a tab or tool only), show_chart,
  show_game, game_page, what_to_play, past_chats, plus every lookup and make_plan. Tools only add effects the Qt layer applies:
  notes and fix history in settings, buttons, pictures, the usual plan card. Run all and its confirmation are unchanged; a
  question never becomes a plan. A request Game Grave's own request reader understands ("fix cyberpunk", "turn off skyui",
  "put my Windows settings back", loosely worded ones through `assistant_understand.normalize`) gets that plan
  (`gravekeeper.ready_plan`) and the model only says what it will do; make_plan is for everything else. With the model off or a game running, the built-in answers work exactly as before, and the
  empty chat says they are "basic answers" and how to get the Local AI.
- Its answers are its own words: no table of rows, no source chips, no next-question chips; small icon buttons for Copy, Read
  aloud, Pin and Not helpful. What it says while looking ("Let me check your crash records") shows live, then the answer.
- Persona: short, relaxed, technician-like, asks one question when unsure, talks about games freely (recommendations, modding,
  co-op) without inventing facts about this PC. The prompt is the persona plus a short PC summary; the safety checks live in code.
- Memory: a summary of the last 8 other chats and each game's fix history goes in its instructions (`memory_text`), and it can
  search earlier chats (`past_chats`). Lessons (`assistant_lessons`, newest 12): a "no, that's wrong" after its answer or Not
  helpful keeps the question, its answer and the correction; the last 6 are given as mistakes not to repeat. Local only.
- Pictures (`gg_desktop/assistant_visuals.py`): bar charts of where the space goes, drives, or the biggest games, and a game card
  with its artwork, size and last played. Every bar comes from the scanned figures, never from the model's words.
- Game knowledge: `game_page` shows a button to the game's PCGamingWiki page (Steam app id redirect, else a search). The wiki's
  text is not copied into Game Grave: its licence (CC BY-NC-SA) is non-commercial. Links open only https pages on
  pcgamingwiki.com, store.steampowered.com, nexusmods.com and steamcommunity.com.
- Speaks first (`assistant_page.speak_first`): after a scan with news, after any plan finishes (`plan_report`: each step and
  result, then what's next, asking whether the game works for a fix plan) and when a modded game just crashed. It writes the
  message only when the model is already running or the chat is on screen; otherwise the notice offers "Ask the Gravekeeper", so
  a model never loads by itself. Skipped while a game runs.
- Voice (`gg_desktop/assistant_voice.py`): a microphone button listens once (up to 10 s) with Windows' own speech recognition
  (System.Speech dictation, a hidden PowerShell) and puts the words in the box; a speaker button and "Read answers aloud"
  (`assistant_read_aloud`) use Qt's text-to-speech with Windows' voices. Nothing is downloaded or sent; listening is off while a
  game runs; a missing recognizer or microphone is said plainly.
- Screenshots: a .png/.jpg attached or dropped on the box is sent to the model when it can see images; otherwise it says what's
  needed. Scaled to 1600 px at most.
- Models (`local_ai_core.py`): Qwen 3.5 GGUF from Unsloth on Hugging Face (Apache 2.0): Small 2B, Medium 4B, Large 9B, Extra Large
  35B-A3B (a mixture of experts: about 21 GB, needs 32 GB of memory; with graphics it runs with `--cpu-moe`). Each also downloads
  its image file (mmproj, F16 preferred) when the repo has one, checked the same way; a failure there leaves the model text only.
  Files are named `<size>-q35.gguf` so an older Qwen3 file still runs and the panel offers Update; engines live in
  `runtime/<tag>/` and the newer engine (llama.cpp b12189, GitHub's own SHA-256 per asset) replaces the old one in Game Grave's own
  folder. Thinking is switched with Qwen's `enable_thinking` template setting. Recommend: Extra Large with 32 GB memory and 6 GB
  graphics memory, Large 16 and 8, Medium 4 GB graphics or 12 GB memory, else Small. Download cap 24 GB.
- Bench and real check: `tools/local_ai_bench.py` now runs every question through `gravekeeper.turn` (the app's path, no
  built-in plans first); `tools/local_ai_real_check.py` also asks a casual question and, when the image file came, has the model
  read a drawn error screenshot.
- Covered by `tests/test_gravekeeper.py`, `tests/test_assistant_voice.py`, `tests/test_local_ai.py` (Qwen 3.5 files, image file,
  older files, engine folder, mixture of experts) and `tools/assistant_page_smoke.py` (every message to the model, no source
  chips, a chart and an offered button, a rule-breaking reply retried and then refused in words, a correction kept as a lesson).
- Tuning after the first full bench on Qwen 3.5 (56 of 60): Qwen 3.5's written tool-call form
  (`<function=name><parameter=key>value</parameter></function>`) is read like the structured one, so a call written as text is
  run instead of shown; general how-it-works questions get the concept first; what_to_play lists games from longest since last
  played and says "no record" instead of "never" when Game Grave has no play time.

Scan results show straight away (owner report, 2026-11-17: "when i launch GG and it starts to scan and its complete the page is
blank on overview till i go to another tab then back"). Shell scan-finish only (`app.start_scan`): the page on screen is rebuilt
with the new results first, then the extras run (saving the results, the scan time, the notice, the assistant's news line, the
first-scan summary, the low-space notice, Soulbind for new games), each on its own so one failing can't stop the others or leave
the page showing the old results; a failure is kept for Copy diagnostics ("After scan (<step>): ..."). A moment later the page is
built again if it still shows results from before the scan (`page._built_for`). No layout or wording changed. Covered by
`tools/overview_live_smoke.py` (a failing follow-up still shows the new results on Overview without changing tabs).

Long confirmations and the assistant's Settings column (owner reports, 2026-11-17: "i click fix 270 entries and i just get a wall of
text blocking me from confirming it", and "with the AI assistant the settings tab doesnt fit the rest of the section... its off and
cut off and doesnt follow the art style").
- Shared confirmation (`app.confirm`): a message longer than about 16 lines opens `confirm_long` instead of a message box: the first
  paragraph on top, every other line in a scrolling box, Cancel (the default) and Yes always visible, sized to the screen. Same
  question, same answer; short confirmations are unchanged. Registry Cleanup now lists every entry it will change (up to the 500
  one fix takes) instead of the first 40, since the list scrolls. Covered by `tools/registry_smoke.py` (270 entries, Yes visible).
- AI Assistant Settings column: "Explain things for" uses the same panel style and header icon as the panels under it; the model
  and level drop-downs shorten long names with "…" instead of widening the column past its edge (full name in the list and the
  tooltip); the Download / Remove / Cancel buttons wrap; the Local AI note says nothing changes without your OK (the automation
  can change things after its one OK). Covered by `tools/assistant_page_smoke.py` (nothing in the column reaches past its right
  edge at 960, 1280 and 1440 pixels).

Real-world checks on the Windows build machine (owner, 2026-11-17: "make a new list of things you could test instead of"
manual testing, then "Do them all"). New folder `tools/realworld/`, run by a new `realworld` job in
`windows-crimson-preview.yml` (manual runs only, after the build, one machine per part, reports and pictures uploaded as
`GameGrave-RealWorld-<part>`). Every part touches only files it made in its own scratch folder.
- `installed_app.py`: installs the previous preview, writes settings a person would have (chats, a note, Never Touch, a scan
  setting), installs this build over it, runs the installed EXE with `--self-check`, checks the settings survived, scans the
  installed folder and the installer with Windows Defender, uninstalls and checks the settings stay.
- `gg_desktop/self_check.py` (new, started only by `--self-check <folder>`): the installed app imports every part, scans once,
  opens every tab with a picture each and writes `self-check.json`. It reads only; it never cleans or changes anything.
- `recycle_real.py`: a real Recycle Bin round trip through Game Grave's own recycle and restore, then a file bigger than the
  drive's Recycle Bin limit and a drive with the Recycle Bin switched off. The drive's Recycle Bin settings on the build
  machine are changed for the test and put back. If Windows deletes such a file for good, the report says so; the fix belongs in
  `core.py` and waits for the owner's approval.
- `crash_real.py`: a small test program that really crashes (built with the .NET compiler in Windows). Checks Black Box reads
  the real crash record, the "just crashed" notice, and Crash Doctor finding the bad mod on the real program.
- `mo2_real.py`, `messy_pc.py`, `layout_all.py`, `huge_library.py`, `game_running.py`, `ai_harder.py`: Mod Organizer 2 files
  as MO2 writes them; accented user names, long paths, a drive that vanishes, Documents moved to OneDrive, locked and read-only
  files, no internet; every tab at 960/1280/1920 pixels and 100/125/150% with cut-off words reported; 500 games, 5,000 mods,
  100,000 real old files and a 30-minute memory run; Game Grave's own CPU and memory while a stand-in game keeps every core
  busy; the Medium model through the whole bench, multi-turn conversations and first-answer time.
Found while writing them, NOT changed because they reach locked tabs (waiting for the owner):
- Mods (locked): a read-only `modlist.txt` makes My Mods write a `.gg-tmp` file, take a snapshot and show a raw Windows
  error. The fix is a plain refusal in `mymods_core._guard` before anything is written. `mo2_real.py` reports it.
- Other Storage, Mods and Graveyard protection (locked): a Documents folder moved to another drive or to a work OneDrive
  ("OneDrive - Company") is missed by save discovery, Other Storage's My Games and the add-on locations. The shared
  `save_discovery.documents_folders()` is added (asks Windows where Documents really is, then the usual folder and every
  OneDrive copy) and only Soulbind uses it so far; wiring it into those tabs waits for the owner.
- A first attempt wired both fixes in; it was taken back before any installer was handed over, since it changed locked tabs.

Real-world check results and fixes (first full runs, 2026-11-17):
- Confirmed on real Windows: a file bigger than the drive's Recycle Bin limit is deleted for good by the current recycle path,
  silently (`recycle_real.py`, "too big"). The Recycle Bin switched off for a drive is caught by the canary check. The fix
  belongs in `core.py` (protected) and waits for the owner's "yes, fix core.py".
- Confirmed: a read-only Mod Organizer 2 list makes My Mods leave `modlist.txt.gg-tmp` and show a raw PermissionError (Mods
  is locked; fix waits for the owner). A moved or work-OneDrive Documents is missed by saves and Other Storage (locked tabs;
  waits for the owner).
- Fixed: Crash Doctor sat on "starting the game…" forever, with the mods switched aside, when the chosen way to start the game
  failed (for example "Through Steam" with no Steam). It now stops, puts every mod back, says why, and keeps the answers so
  far; it never says "every mod is back" while some wait in the holding folder. Covered by `crash_real.py`.
- Fixed: the Gravekeeper could return an empty answer (seen on the first question on the Medium model). It now falls back to
  Game Grave's own answer instead of an empty bubble. Covered by `tests/test_gravekeeper.py`.
- Fixed: Fix Kit's card buttons wrap onto a second line in a narrow window instead of running past the edge.
- Layout findings in locked tabs (reported, not changed): Game DNA scrolls sideways at every width; Games' "Open Folder" and
  launcher labels are clipped; Mods, Hardware and Ready Room have clipped words at 960 pixels; the window's minimum width (960
  points) is wider than a 1280-pixel screen at 150% scaling.
- Checks: `self_check` treats the AI Assistant tab being off by default as expected; the build machine's crash recording
  (Windows Error Reporting) is switched on for the crash check; Game Grave's own memory and CPU are read correctly (64-bit
  handle); manual runs can choose which real-world parts to run and no longer cancel each other.
- Passed on real Windows: Recycle Bin round trip; accented user name with spaces; very long paths; a drive that vanishes;
  locked and read-only files; no internet; MO2 files (reading, change and exact undo, MO2 open, a briefly held list); the
  installed program, upgrade with chats and notes kept, Defender finding nothing, uninstall keeping settings; Game Grave
  noticing a running game, saying "Paused while you play" and holding back its background work; 100,000 old files scanned
  in about 19 seconds; the Medium model at 97% on the question bench with multi-turn follow-ups.
- Fixed (second pass): the process list used by Crash Doctor, Memory Optimizer, the assistant and plans only kept apps in a
  session named "Console", so over Remote Desktop (or on the build machine) a running game was never seen. It now keeps the
  session Game Grave itself runs in. Covered by `tests/test_winpc_session.py`.
- Fixed: Crash Doctor kept relaunching a game that never started (two minutes each, up to 40 times). After two launches in a
  row where the game never appears it stops, puts every mod back and says what to check.
- Checks: the crash part says plainly when the build machine records no crashes at all; the huge library part prints its
  progress and where it is stuck if it hangs.
- Huge library (500 games, 5,000 mods, 100,000 old files), measured on the build machine: Overview, Games, Captures, Other
  Storage, Graveyard and Fix Kit build in under 2 seconds; Ready Room about 3 seconds; Old Files about 68 seconds; Mods about
  178 seconds (`mods_data.build_catalog` checks every mod's folder); Game DNA freezes the window for over 40 minutes, because
  `dna_page.pick_game` runs `game_intelligence.build_game_dna` on the screen's own thread and it resolves every path of every
  game against every mod and file. All of these are locked or protected; reported to the owner, not changed.
- Game Grave's own cost while a stand-in game kept every core busy: under 1% of one CPU core and about 110 MB, unchanged from
  idle; the paused note and every background hold worked.
- Crash Doctor with "Through Steam" and no Steam: stopped after two tries (about 4 minutes) with every mod back. The run of
  Crash Doctor on the real crashing program could not be completed on the build machine (it stopped at a question Crash
  Doctor asks when carrying on); the build machine also records no application crashes at all, so Black Box and the crash
  notice still need a home PC.
- Installer for this round: run 44159170108 (installed-app check 17 of 17).


Registry Cleanup "Couldn't back up ... KyberLauncher_is1, so nothing was changed" (owner report, 2026-11-17: "fix this error
when i use the reg cleanup"). Owner asked for this change in Hardware > Registry Cleanup directly.
- `registry_win.backup`: a key that is already gone since the scan needs no backup and its entries count as done; an
  all-users key your own account can't export is now exported inside the one Windows prompt, before anything under it
  changes, and an entry whose key still can't be backed up there is left alone and counted as couldn't change. Your own
  keys still stop everything if they can't be backed up, and the message now carries Windows' own reason. Exports use the
  64-bit registry view, like the scan. Undo includes the backups made inside the prompt.
- Covered by `tests/test_registry.py` (already-gone key, unreadable all-users key backed up before removal).

Why did it crash? (owner instructions, 2026-11-18: "when a game crashes the app needs to determine why accurately over all",
"Needs to be extensive... looks on the internet if it's a new game for solutions... unknown is unacceptable", "Yup it should also
test your software, hardware, and game itself"; online sources: Steam automatically plus a browser search, as proposed). Fix Kit
only: its first card's main button is now "Find out why" (Check the usual fixes stays), and the "just crashed" notice offers it for
games without mods (modded games keep Find the mod). Black Box in Ready Room is unchanged; the new engine only reads through
`blackbox_core`'s existing functions.
- `gg_desktop/crash_investigate.py` (no Qt, `tests/test_crash_investigate.py`): reads the game's crashes, hangs and .NET errors
  (Application log 1000/1002/1026), Windows Error Reports (ReportArchive/ReportQueue, system and user), the System log (graphics
  driver resets 4101, Kernel-Power 41, unexpected shutdowns, blue screens, WHEA hardware errors, low memory, drive errors), Windows
  Security's protection history for the game folder, Windows Update installs, graphics driver installs, the game's own logs
  (Unreal Saved\Crashes and Logs, Unity LocalLow Player.log and %TEMP% crash folders, Bethesda My Games and script extender crash
  loggers, logs in the install), settings files changed, mod files changed (Black Box's folder scan), Steam's last update time from
  the appmanifest, free space, memory and page file, graphics drivers (Win32_VideoController), drive health (Get-PhysicalDisk),
  overlays running and the Microsoft runtimes. A signature library (crashing file, error code, log text, system events) and "what
  changed just before the first crash" weigh the clues into ranked causes (graphics driver, card stopped responding, overlay,
  missing runtime, damaged game files, memory, video memory, drive, unstable hardware, power, anti-cheat, antivirus, a mod, a game
  update, a Windows update, settings, audio software, the game's own code), each with its evidence and "Very likely / Likely /
  Possible". Never just "unknown": when the clues don't settle it, it lists the tests that will, safest first. It also says what
  was checked and came back fine.
- `gg_desktop/crash_investigate_ui.py`: the window, opened from Fix Kit. Tests by group: Software (close overlays, asked and
  logged; previous driver through Exhume; Hardware > Drivers & Startup; Microsoft's runtime download; Windows Security; the page
  file setting), Hardware (Graveyard for space; drive health from Windows; Windows Memory Diagnostic, asked first and logged;
  Hardware for temperatures; how to remove overclocks, Game Grave never changes the BIOS or clocks), Game (Steam's own verify,
  asked first; Crash Doctor; reset settings: the game's top-level .ini/.cfg files in its My Games folder and Unreal's
  Saved\Config\Windows* are moved into a dated backup folder next to them, asked first, saves never touched, the same button puts
  them back without overwriting, logged; lower graphics settings).
- Online: asks first, then (or with the person's "allow from now on", `investigate_online`) asks Steam's public news API for the
  game's recent posts, sending only the Steam app number; a patch just before the crashes became a clue. Search buttons open the
  person's browser (DuckDuckGo, Steam discussions, Steam news, PCGamingWiki) with the game name, crashing file and error code;
  nothing about the person is included and Game Grave doesn't fetch those pages.
- Covered by `tests/test_crash_investigate.py` (18 causes, never-just-unknown, real report formats), `tools/crash_investigate_smoke.py`
  and the real-PC part of `tools/realworld/crash_real.py`.

Batch Rename (owner instruction, 2026-11-27: the renamer "should of been added to my game grave app not a whole seperate
thing"; the spec: drag files in, type a name, Rename All, no regular expressions or special syntax). Toolbox is reopened for
one new tile in Files and its window; no other tab, the shell or shared styles changed.
- `gg_desktop/rename_core.py` (no Qt, `tests/test_rename.py`): typing "WW" gives WW_01.png, WW_02.png ...; the whole old
  name is replaced and the extension kept. Start number, digits (grow automatically for big batches), and advanced options:
  find and replace (any case), prefix, suffix, remove characters, separator, capitalization, today's date or the file's
  creation date, renaming dropped folders themselves. A dropped folder otherwise adds the files directly inside it (hidden
  and system files left out). New files sort by creation time, oldest first, then natural name order.
- Checks before anything moves: duplicate names in the batch, a name another file already has (a name owned by another file
  in the batch is fine), invalid Windows names, a file gone since it was added, and a file inside a folder being renamed.
  Any of these blocks Rename All and the row says why.
- Writes, NEW: only renames. Every batch is one transaction: each file goes to a unique `.ggbr-<id>-<n>.tmp` name in its
  own folder, then to its final name, with `<config>/Batch Rename/rename-journal.json` written first. The disk is checked
  again right before the move, and the move never replaces a file (Windows `os.rename` refuses an existing target), so a
  file created in the meantime is safe. Any failure puts every file back; after a crash or power cut the next open puts
  files back from the journal. File contents are never opened for writing. No confirmation dialog, by the owner's
  "drag, type, rename": the list itself shows every old and new name before Rename All, and Undo is one click.
- Undo: the last 50 batches in `<config>/Batch Rename/undo-history.json`; Undo last rename works after Game Grave was
  closed. Files moved, renamed or deleted since are named and the rest can be put back after asking.
- Logged: "Batch Rename" and "Batch Rename undo" in the activity log. Preferences (name, numbers, options, advanced open)
  in `<config>/Batch Rename/settings.json`, not in Settings.
- `gg_desktop/rename_ui.py`: a `tools_shell.ToolDialog` like the other Toolbox windows (steps Drop files / Type a name /
  Rename All, result banner, technical details folded). The list takes files and folders dropped from Explorer (also on
  the window), reorders by dragging rows, Delete removes rows from the list only, thumbnails for pictures load on two
  background threads for rows on screen, other files show their Windows icon. Enter renames.
- Not built yet: an Explorer right-click entry (it needs `app.py` startup and single-instance changes, waiting for the
  owner), and the AI Assistant / top search do not know Batch Rename yet (AI Assistant is locked).
- Covered by `tests/test_rename.py` and `tools/batch_rename_smoke.py` on Windows CI (drop, oldest first, thumbnails, live
  preview, a taken name blocking Enter, reorder, advanced prefix, real rename with contents unchanged and logged, Undo, Undo
  after reopening, a 1,500-file batch and its undo). `tests/test_tools.py` and `tools/tools_page_smoke.py` count 21 tiles.
- CI note (2026-11-27): `tools/upkeep_real_check.py` now prints SKIP for its install part when the build machine's Windows
  Update offers no update at all (it failed two runs in a row for that reason alone). The search, every other real part
  and a failed install of an offered update still fail the run. No Hardware code changed.

Deals tab (owner instructions, 2026-11-27: "another tab that finds the game you are looking for at the cheapest possible
prices", answers "Official plus key resellers" and "New Deals tab in Library", then "a way to make a wishlist that scans for
any deals on said games on that list when the app is running and notify's the user subtly"). New sidebar row "Deals" in
Library after Games (`nav_groups`, `ROUTE_SYMBOLS` "tag" with a new `tag` icon, `header_banner` and
`tools/make_banner_art.py deals`: price tag, cart, coins, percent in green). `app.py` gains the route and one install call
for the wishlist watch; no other tab changed.
- `gg_desktop/deals_core.py` (pure, `tests/test_deals.py`), `gg_desktop/deals_net.py` (the only network calls),
  `gg_desktop/deals_page.py` (Qt and the watch).
- Official stores: CheapShark's free public API (www.cheapshark.com, no key): search by name, every store's current price
  cheapest first, usual price, percent off, lowest price ever. Stores CheapShark marks inactive are left out. Prices are in
  US dollars, as CheapShark reports them, and the screen says so. "Open store" opens CheapShark's redirect link to the
  store's own page in the browser; Game Grave never buys anything.
- Key resellers: there is no free public price feed for G2A, Kinguin or Eneba. With the user's own free GG.deals API key
  (asked once, stored encrypted with Windows DPAPI like the Nexus key, sent only to api.gg.deals), GG.deals' current and
  lowest keyshop prices are shown with a link to its offers page. Without a key, buttons search G2A, Kinguin, Eneba and
  GG.deals in the browser and no number is shown. Every reseller line carries `RESELLER_WARNING` (keys can be
  region-locked, resold or revoked).
- Wishlist (`deals_wishlist`, 100 games at most, optional target price): the watch starts 2 minutes after launch, wakes
  every 30 minutes, and asks for prices only when the last check is 6+ hours old (`deals_checked_at`), the list is not
  empty and no game, scan or clean-up is running. Up to 25 games per request, 1.5 s apart. A notice (bell, plus the usual
  pop-up if Pop-up notices is on; three or more drops become one notice) only for a real drop: at or under the target, or
  at least 5% and 50 cents below the last price the user was told about. The same price never notifies twice; a rise
  resets the mark. "Check prices now" asks on demand.
- Honest words: "Cheapest found" (in these sources), never "cheapest anywhere", "safe" or "guaranteed".
- Covered by `tests/test_deals.py` and `tools/deals_smoke.py` on Windows CI (stand-in answers for the screen, the watch and
  the notice; then a REAL CheapShark search, game and batch check so the parsing is proven on live answers; skipped only
  when the service can't be reached). `tests/test_nav_groups.py`, `tools/first_run_smoke.py` and the welcome tour text
  include Deals.

AI Assistant panels and memory, Overview keeps working (owner instructions, 2026-11-27: "fix that white that doesnt match the
theme on the right... there needs to be an option to turn off the assistant with a button so its not eating your ram... auto
shut off after 5 minutes of inactivity", and "overview also needs to continue to work even when i am not in the tab itself").
AI Assistant is reopened for its right-column panel look and the Local AI panel; Overview for its storage measurement only.
- `assistant_page.accent`: the right-column panels (Explain things for, Local AI, Automation, Data Used) use a solid
  #0a1017 fill with the coloured top line. The faint top gradient they had was drawn as a white band on Windows.
- Local AI: the model now shuts off after 5 idle minutes whether the assistant is on screen or not (`KEEP_WHILE_OPEN_MS`
  = `IDLE_STOP_MS`), and still while a game runs. The panel shows "Loaded and ready, using about N GB of memory" (the
  llama-server process's working set, `local_ai_core.process_memory`) with a "Shut off now" button, or "Not loaded: using
  no memory". Shutting off keeps the Local AI switch as it is; the next question starts the model again.
- Overview: the storage measurement belongs to the window (`overview_storage_ui.measure_state`). Leaving Overview no
  longer cancels it; coming back shows its progress, and the result is kept in `_overview_storage_cache` even when Overview
  isn't on screen. Cancel measurement and closing Game Grave still stop it. The PC scan itself already ran in the
  background. Covered by `tools/overview_live_smoke.py` (leave mid-measurement, come back to progress, result kept) and
  `tools/assistant_page_smoke.py` (memory line, Shut off now).

Speed, storefront and fixes (owner instructions, 2026-11-27: "storage overview needs to be faster... it just sits there and
says measuring for too long... the deals tab needs to be more lively... Scan the whole drive slower also doesnt seem to be
clickable... AI assistant on the right panel is still scuffed up"). Reopens Overview (storage measurement), Deals, Old Files
(the whole-drive switch only) and AI Assistant (right column layout only).
- Overview: on Windows each file's identity (for counting hardlinks once) needs its own system call; these now run on up to
  16 worker threads per folder (`overview_storage._lstat_all`), in order, so the result is identical
  (`tests/test_overview_storage.py` compares parallel and one-at-a-time). While measuring, the ring and legend fill in with
  the running totals, labelled "so far" (`render_live`); the finished measurement replaces them.
- Deals: opens on a storefront: "Best deals right now" (CheapShark deal rating), "Free to keep right now" (listed at $0) and
  "Big games, big discounts" (usually $30+), as cards with the Steam header picture (else the store's thumbnail), the
  discount badge, the price and struck-through usual price, the store's icon and Steam's review summary. Loaded once an hour
  while Game Grave runs. Picking a game shows a bigger picture, a deal meter (lowest ever, usual, today, only when all three
  are known) and store icons in the price table, with "Back to deals". Same honesty rules; images over https only.
- Old Files: "Scan the whole drive (slower)" is always clickable. Turned on with "Selected folder" chosen, it picks the
  drive that folder is on (else the first drive). Protected and system places are still left out.
- AI Assistant: the right-column panels size to their own content (no stretched empty gaps), side text is 12 px, and the
  column is up to 340 px wide when there is room.
- Free game alerts and Overview's Today strip (owner answers, 2026-11-27: "I do like the free game alerts... implement that
  where you best think it fits", "Add a Today strip", tagline stays "a caretaker for PC games"; the one-stop hub is the
  app's direction, not a tab). Free game alerts live in Deals' watch: every 6 hours at most, never while a game, scan or
  clean-up runs, CheapShark's $0 list (`deals_net.free_now`); one quiet notice per new giveaway (`deals_free_seen`, 300
  kept), a "Tell me when a game is free to keep" switch (`deals_free_alerts`, default on). Game Grave never claims a game.
  Overview gains one row under its header (`today_core.py` pure, `today_strip.py` Qt, not in the photo-reference preview):
  free games (if the free check ran in the last 2 days), wishlist price drops from the last 7 days (`deals_recent_drops`),
  drives that hold games in the Graveyard's low zone, and official Steam news for your games from the last 3 days; else
  "All quiet: nothing needs you today". Chips only open Deals, Graveyard or Ready Room. Covered by `tests/test_today.py`,
  `tests/test_deals.py`, `tools/deals_smoke.py` and `tools/overview_live_smoke.py`.

Sidebar, organised (owner instruction, 2026-11-27: "it can be overwhelming to first time users looking at the tabs on the
left… any way we can organize them better and look more professional?", then "I like. Implement it" to the proposal, which
named the merges into Home and Free up space). This reopens the shared sidebar and the welcome tour's sidebar screen. Every
tab's page is unchanged: only where it is reached from changed. Route keys are unchanged everywhere in the code.
- `gg_desktop/nav_groups.py` (pure, `tests/test_nav_groups.py`): everyday entries first (Home, Games, Mods, Deals), "Keep it
  running" (Fix a game = Fix Kit, Free up space = Old Files / Other Storage / Graveyard, My PC = Hardware), "More" (Captures,
  Game DNA, Toolbox), and Assistant, Undo (Undo Center) and Settings pinned at the bottom. Home holds Overview and Ready Room.
  16 tabs, 13 entries, 10 visible without the optional assistant. Each tab's plain line is the entry's hover text instead of a
  second line under every row. `GROUPS`, `routes()`, `subtitle()` and `display_name()` keep working for search, numbering and
  the assistant (More Tools is still "Toolbox" there).
- `gg_desktop/nav_rail.py`: one 36 px line per entry (icon and name, a slim red mark and red icon on the active one), quiet
  section labels that never fold, a hub's tabs indented under it only while you are in one, and a click on a hub opens the
  tab you were last on inside it (`nav_hub_last`). The pinned block sits under a thin rule with a Collapse button that shrinks
  the sidebar to icons (64 px; the logo becomes the GG mark; remembered as `nav_collapsed`). The sidebar art is drawn in the
  free space between the menu and the pinned block, never behind a row. The rail stays 219 px wide when open.
- Welcome tour: the sidebar screen describes the three parts; the other screens use the new names. The assistant's Never
  Touch entry says Settings is at the bottom of the sidebar.
- Covered by `tests/test_nav_groups.py`, `tools/shell_polish_smoke.py` (order, pinned bottom, hub rows, last tab remembered,
  collapse and expand, art clear of the pinned block) and the updated Ready Room, Deals and Hardware checks.

Deals, what each game is (owner, 2026-11-27: "also a brief description of what the free games and what not are"). Deals only.
Every storefront card (Best deals, Free to keep right now, and the other rows) shows up to three short lines saying what the
game is: Steam's own store description (`store.steampowered.com/api/appdetails?appids=<n>&filters=basic`, public, no key; only
the Steam app number is sent), plain text, shortened at a word to about 150 characters, the whole line in the hover text.
`deals_core.parse_about` / `about_wanted` (pure, `tests/test_deals.py`), `deals_net.about` (30-day cache `<config>/deals/about.json`,
at most 30 lookups per storefront load, spaced out, network trouble stops quietly), `deals_page.load_about` (background, after
the storefront is drawn). A game not sold on Steam says so instead of a description. Covered by `tools/deals_smoke.py` (faked
answers, and a real Steam answer for Portal 2 when the store is reachable).

Deals, screenshots and trailers (owner, 2026-11-27: "if you can browse photos and videos even better while checking out the
games"). Deals only. A game's page shows Steam's own description at the top and a strip of its trailers (with a play mark) and
screenshots under the price meter (`deals_media.py`; `deals_core.parse_media` / `video_allowed`, pure, `tests/test_deals.py`;
`deals_net.media`, Steam's public appdetails, only the Steam app number sent). Picking one opens a viewer: pictures shown whole
with Back / Next (arrow keys), trailers played inside Game Grave with sound, Pause and a seek bar (QtMultimedia, already in the
build); if a trailer can't play here it opens Steam's page in the browser instead. Links are https on Steam's own hosts only;
pictures go through the Deals picture loader (https, image content, 2 MB at most). Games not on Steam show no strip. Covered by
`tools/deals_smoke.py` (strip with 1 trailer and 3 screenshots, viewer Back / Next).

Deals game page, clearer Back, readable text, and the Old Files "ValueError" (owner, 2026-11-27: "deals section needs to be
prettier... photos and video of said game along with a description of the game that doesnt cut off and a list somewhere
seperate and clean of the prices", "also needs a more clear back button", "also fix that partial scan value error", "some text
on the tabs is like very small... folks wont like that").
- Deals: a game's page is now a store page (`gg_desktop/deals_game.py`). A big rounded "← Back to deals" button (Esc too), the
  title and a line with genres, release date and developer. Left: a 16:9 picture area showing the header, then the first
  screenshot; thumbnails below put a screenshot (shown whole) or a trailer (played there, with Pause; Full view opens the large
  viewer) in that area; the whole Steam description underneath, never shortened (`deals_core.parse_details`); Open on Steam.
  Right (under it below 860 px): a separate price panel: today's best price large, Open, the price bar and lowest-ever line,
  "Every store" as a clean list without grid lines (store, price, % off, Open), the wishlist target and key resellers. The
  results and wishlist column hides while a game is open and comes back with Back. Card descriptions end on a whole word with
  "…" in exactly three lines (`fit_lines`). Games CheapShark lists without a Steam number are matched to Steam by their exact
  name (Steam store search, `deals_core.match_steam`, only the title is sent, cached 30 days), so they get descriptions,
  pictures and trailers too; a game Steam doesn't have says so.
- Text size: every text style under 12 px across the app was raised to 12 px, then REVERTED outside Deals (2026-11-28).
  The real-world layout check showed 89 cut-off failures, and the change reached locked tabs through `theme.py` and their
  own pages without the owner reopening them. Deals keeps 12 px minimum. Raising text in the locked tabs (Ready Room, Mods,
  Old Files, Other Storage, Captures, Graveyard, Game DNA, Undo Center, AI Assistant, Settings, Hardware) and fixing the
  room each needs waits for the owner to reopen those tabs.
- PC scan, Old Files step (`backend.old_files_folder`, `tests/test_old_files_folder.py`): instead of "Old Files folder unavailable
  (ValueError)" when the chosen folder can't be scanned (missing, a drive root, the home folder or a system folder), it scans the
  real Downloads folder (Windows' own answer, so a moved Downloads is found, then the usual place) and says so in plain words;
  with nothing usable it says what to do. The Old Files tab's own whole-drive scan is unchanged.

- Deals Back and Esc: Esc on a game's page now goes back through the window's own Esc shortcut. A price lookup that finishes after Back or Esc no longer pulls the game page back up (each pick gets a number, and Back retires it).
- Deals game page resize loop: reopening a game right after Esc could spin the window forever (the big picture and its 16:9 height kept resizing each other). The picture no longer pushes the page size, the 16:9 height ignores small changes like a scrollbar, and the page re-arranges only when it crosses the narrow width. The Deals smoke now stops with a stack print if it ever hangs.
- Deals viewer: the trailer player (and Windows audio) is now made only when a trailer is actually shown, and the viewer window is freed when closed, so looking at screenshots never starts the video system.
- Deals smoke: its wait helper now processes events in bounded slices (like QTest.qWait), because on Windows an unbounded processEvents call could keep running while the game page settled. The 4-minute hang watchdog stays.
- Deals at 960 px: the hidden game page started in its wide, side-by-side shape, which made the whole Deals area about 200 px wider than the window ("Try again" and the note ran past the edge in the layout check). Now the page that isn't showing (deals or game page) gives up its width in the Deals stack (`deals_page._page`).
- Deals trailers, black box (owner, 2026-11-28: "videos in the deals tabs dont work and they need to"; on their PC the trailer
  area stays black). Checked first on real Windows (`tools/realworld/trailers_real.py`, part `trailers`): Steam's store now
  sends only `hls_h264`, `dash_h264` and `dash_av1` links; Qt's player plays the HLS one with picture and sound, the DASH
  ones not at all. The build machine has no graphics card, so it decodes on the processor; a real graphics card goes through
  Qt's hardware video path, which shows black on some cards and drivers. Now (`deals_media.video_player`, `FrameView`): trailers
  are decoded on the processor (`QT_FFMPEG_DECODING_HW_DEVICE_TYPES=,` and `QT_DISABLE_HW_TEXTURES_CONVERSION=1`, set only
  if the user hasn't set them, before Qt's video part loads) and every frame is drawn by Game Grave itself instead of Qt's
  video widget. If a trailer's time moves past 3 seconds with no picture, it's treated as one that can't play here (the
  message and Steam's page), never a silent black box. The installed program's self-check now presses a real trailer on
  the Deals game page and needs moving time, frames and a picture that isn't black.

Deals starts on its own (owner, 2026-12-04: "deals should automatically start finding things on startup and not only after i
click it"). Deals only (`deals_page.install`, `startup`, `prefetch`, `refresh_front`); no other tab changed.
- About 8 seconds after Game Grave opens, Deals loads today's storefront and, with the tab not open yet, fetches its card
  pictures, store icons and Steam descriptions through the same loader and caches, so the tab is filled the moment it opens.
  The same start also checks the wishlist's prices and the free games once (the six-hour gate still applies to the 30-minute
  watch after that). Never while a game, scan or clean-up runs: it looks again every 30 seconds for about 20 minutes, then
  leaves it to the watch. The storefront is loaded again once it is an hour old (it said so before but only did it on open).
- Notices keep their rules: a drop or a giveaway is announced once. Wording now says "Checked when Game Grave starts and
  every 6 hours". `GAME_GRAVE_DEALS_STARTUP=0` turns the startup pass off (set in CI); `tools/deals_smoke.py` calls it
  directly (not while a game runs, once per start, storefront, picture and description ready before the tab opens, hourly
  refresh).

Deals: follow alerts, Not interested, bigger showcases (owner, 2026-12-12: "if you follow a game when a deal become available and
you have the app open you should recieve some sort of notification or sound effect or both... also if you hover a mouse over
something and click lets say 'not interested' it no longer appears on deals tab", then "free to keep right now and best deals need
to be larger and more eye catching"). Deals only (`deals_core`, `deals_page`, `assets/sounds/deal_chime.wav`); no other tab changed.
- Followed games (the wishlist) are checked every hour (`dc.WISH_HOURS`, the watch wakes every 15 minutes and asks nothing unless
  due); free games stay every 6 hours. A followed game that wasn't sold anywhere when followed and now is on sale is news too.
- Alerts play a short chime (`deals_page.play_chime`: Windows' own `winsound`, asynchronous, the bundled wav, silent on any
  failure) with the usual notice; "Play a sound with deal alerts" (`deals_sound`, default on). Pop-ups still follow Settings'
  Pop-up notices. Never while a game runs, since no check runs then. `GAME_GRAVE_DEALS_SOUND=0` silences it.
- Storefront cards show "+ Follow" / "✓ Following" and "Not interested" on hover, keyboard focus and right-click (Delete key hides).
  Follow adds to the same wishlist at today's price. Not interested (`deals_hidden`, 500 kept) removes the game from every
  storefront row and from free game alerts and Today's free list; search still finds it. An Undo bar shows for 12 seconds, and
  "Hidden games (N): show again…" opens a list to bring any back.
- Best deals and Free to keep are framed showcases (crimson / gold top line, 24 px title, HOT DEALS / FREE · LIMITED TIME pill,
  game count) whose cards fill the row in even columns (`ShowcaseGrid`, 250 to 380 px, bigger price); Best deals shows its top 6
  with "Show N more". Big games, big discounts keeps the normal cards.
- Covered by `tests/test_deals.py` (`FollowAndHide`) and `tools/deals_smoke.py` (hover buttons, follow, chime with a drop, sound
  switch, hide from every row, Undo, Hidden games, never announced as free, showcase fills its row at 960/1280/1600).
- Big games, big discounts is a showcase too (owner, 2026-12-12: "do the same thing with big games big discounts"): blue top line,
  "AAA SALE" pill, big cards that fill the row, top 6 with "Show N more". No storefront row uses the small cards now.
- The wishlist panel opens and closes (owner, 2026-12-12: "the wishlist should be something expandable not just always present
  on the left side"): the side column (search results, wishlist, alert switches) is closed by default; "Wishlist (N)" beside Find
  prices opens it ("Hide wishlist (N)" closes it), and the panel has its own Hide. Remembered in `deals_side_open`. A search with
  results opens it, since the results are listed there. The game page still takes the whole width.

Sidebar Update button (owner instruction, 2026-12-13: "I want an update button like my CB studio on game grave"). Reopens the
shared sidebar for one entry; no tab changed. `gg_desktop/app_update.py` (Qt), pure rules in `update_install_core.py`.
- "Update" sits in the sidebar's pinned group just above Collapse, with "Build <date>" under it (`build_stamp.py`, written by
  the workflow step "Stamp the build" with `preview-run-<run id>` and the build time; from source it falls back to the
  Updater's `installed_tag`). It collapses with the sidebar (`nav_extra_items`).
- Click: check GitHub; up to date says so; a newer build (bigger run number, `verdict`) gets ONE confirmation naming the size,
  the SHA-256 check, close, install and reopen, then the existing `update_install.download` (Updater code, verified) and
  `install_now(ask=False)` (same script: installer /SILENT, record the build, reopen). This replaces the two OKs for this
  button only; Settings' Check for Updates still asks twice. Busy scans or clean-ups wait. Logged as update_download /
  update_install with source "Update button".
- Quiet checks 20 s after start and every 3 hours (`CHECK_HOURS`), never while a game runs, only with a key; a newer build turns
  the entry crimson "Update ready" with "New: <date>". No pop-ups. `GAME_GRAVE_UPDATE_CHECK=0` turns the timers off (CI).
- Key: preview builds are private drafts on a public repo, and GitHub lists drafts only to keys that can write, so the one-time
  key (GitHub's form opens pre-filled: "Game Grave updates", 366 days, contents=write; the owner picks Game-Grave only) needs
  Contents: Read and write. Game Grave only reads releases with it. It is checked before it is kept, and kept encrypted for the
  Windows account (`gg_updater.save_token`: token.dpapi via DPAPI, any plain token.txt removed), where GameGrave-Updater.exe
  reads it too. A refused or expired key brings the setup back.
- Covered by `tests/test_app_update.py` and `tools/app_update_smoke.py`.

Updates made easy (owner instruction, 2026-12-14: "What else can we add to make it less of a nightmare?" then "Do all
proceed", to: no key, faster releases, What's new, roll back, install when I close, signing, no more zips).
- No key: builds are published as normal prereleases on the public repository (job `publish`), so the Update button, the
  Settings check and GameGrave-Updater.exe find them with no key (GitHub allows 60 unsigned checks an hour; checks are
  every 3 hours). A saved key is still used when present, and a refused key is dropped for that check
  (`app_update._releases`). The optional key (right-click Update > Use a GitHub key) is read-only, checked before it is
  kept, removable. Old private drafts stay drafts. The publish job proves, with no key, that the built Updater finds,
  downloads and verifies the new release byte for byte.
- Faster: the workflow is four jobs. `checks` (unit tests and native smokes) and `desktop` (stamp, PyInstaller, Inno,
  install test, signing) run side by side; `publish` needs both. `realchecks` (registry, drivers and Windows Update, local
  AI model, PresentMon for real) runs beside them with `continue-on-error`, so Windows on the build machine (a Defender
  update that won't install) never holds back a release. `realworld` still needs `desktop`.
- What's new: `tools/release_notes.py` turns the commit subjects since the last published build into notes (release body
  and `build_stamp.NOTES`). Write commit subjects for the owner: plain words about what changed. The update question lists
  them; after an update, What's new shows once (`whats_new_seen`); a first install only records the build.
- Update question: "Update now" (download, verify, close, install, reopen) or "When I close Game Grave" (download now,
  the entry reads "Installs when you close"; on quit the same verified script runs without reopening:
  `install_script(reopen=False)`, `install_now(quit=False)`). With a build waiting the window's X really quits, even with
  "Keep running when closed". Right-click: Install now instead, Don't install when I close.
- Go back: right-click Update > Go back to the build before: the newest published build older than this one
  (`previous_release`), same question, same verified download and installer. Settings and data are kept.
- Signing: steps "Sign the app and the Updater" and "Sign the installer" (azure/artifact-signing-action@v2) run only when
  the six secrets exist (`SIGN_READY`); the checksum is taken after signing. Setup for the owner: `docs/SIGNING.md`.
- Covered by `tests/test_app_update.py` (now in the CI test list) and `tools/app_update_smoke.py`.
