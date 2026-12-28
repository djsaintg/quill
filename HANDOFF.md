# 🤝 Handoff: Quill, 2026-11-20 (evening)

Where things stand for the next chat. The work below was committed and pushed to `main` as 1480184 (2026-11-20). The hand tests and the v0.5.0 release are still to do.
(This repo is public: decide whether this file stays in it.)

## 2026-12-27: Plume's book + sprite fixes (tested live + approved by David, committed)
- All in `quill/sprites.py`. **Book:** `BOOK` is now an 8x4 V (teal `g` cover tips: aurora maps `b` to the skirt's exact purple; cream `w`/`y` pages, spine at the bottom) stamped at (5, 14); arms `spine` (cups the spine from below) and `page`/`turn` (right hand on the far page edge, lifts it); `pose_for` returns `"spine", "page*"`, and `sprite()` picks `turn` + `TURN_PAGE` on the same tick as the turning frame. Cream pages because the hands (`s`) vanished against grey page shading.
- **Fingers:** `FINGERS` dict, one white fingertip pixel per pose (chin, hip, wave1/2, up, shrug), mirrored with the arm. Left off clasp (lands on Quill's tie) and the page hand (white on white).
- **Whistle** eyes moved up a row (row 1); the mouth is one pixel (row 4, col 5), David's pick after the first live test. **Foot tap** (`_legs`, `tap*`): leg and heel stay, only the outer toe pixel lifts.
- Preview without the app: a throwaway PIL script drew `sprite(who, face, tick)` frames to a PNG using `themes.palette(theme)` (always check **both** themes: aurora remaps colours). Then David recorded live clips (End key) and frames came out with `ffmpeg -vf fps=1,crop=...,tile=8x3`.
- **To test:** `plume`, ask for something slow ("run `sleep 12`"): book + page turn after ~4 s. `quill` + same: whistle face, toe tap. Thinking (hand on chin), "hi" (wave), "run `false`" (shrug), a long job (proud, hands on hips).

## 2026-12-24: `/exit` crash in Konsole (fixed; tested by David 2026-12-27, committed)
- **Bug:** on dalaran (Konsole 26.12), `/exit` left the window open with "Warning: Program '/bin/bash' crashed." Cause: `bin/quill` closed the window with `kill -HUP` on the window's shell, and Konsole reports any shell killed by a signal as a crash and keeps the tab. Konsole has no D-Bus "close tab", and `sendText` is blocked ("Security sensitive DBus API is disabled").
- **Fix:** `bin/quill-shell.sh` defines `quill`/`plume` shell functions that run the launcher with `QUILL_HOOK=1` and `exit 0` on code 77. The launcher returns 77 instead of sending HUP only when the hook is set **and** the window's shell is its direct parent; otherwise HUP as before. `install.sh` links it into `~/.bashrc.d/` or adds a source line to `~/.bashrc`/`~/.zshrc`.
- Installed on dalaran (line at the end of `~/.bashrc`). **tecra:** pulled + `./install.sh` run 2026-12-27 (hook line in `~/.bashrc`, no `~/.bashrc.d` there).
- **Tested OK (2026-12-27).** Was: open a new Konsole window, `quill`, then `/exit` (and `/exit now`, Ctrl+Q twice): the window should close with no warning. `/terminal` should still leave you at a prompt. Then commit once David approves.

## What was built this chat
Full list: CHANGELOG.md → *Unreleased*. In short:

1. **Characters have their own voice** (started before this chat): `PERSONAS` + `persona_note()` in `quill/characters.py`. A `/character` switch mid-chat adds a `[Quill note: …]` to the next message, and `sessions.strip_quill_note()` hides it from history.
2. **`config.md` rules**: `quill/settings.py` creates `~/.config/quill/config.md`, a checklist (`- [x] **Name**: words`). Built in: *Wrap up* (on) and *Test repos* (**off** by default now, it used to be always on). The rules that are on go into the system note, along with where the file is so Claude can tick boxes when asked. `/rules` shows them. Deleted built-ins come back; your edits and your own rules are kept.
3. **Wrap-up on exit**: `/exit`, `/terminal` and Ctrl+Q send `[Quill note: the user is closing Quill now, so wrap up. <rule words>]`. When the answer ends, "Close now / Stay open" appears, and the window closes on its own after 30 s (typing or Esc keeps it open). It skips the wrap-up if nothing was said, if the rule is off, or if Claude isn't running. `/exit now` or Ctrl+Q twice closes right away. If the wrap-up fails or is stopped, Quill stays open.
4. **Faces** (`quill/sprites.py`, `quill/face.py`):
   - `load<gap><dots>`: thinking eyes are 2×2 loading squares with a gap going round clockwise, and the dot mouth still fills in.
   - `oops`: X eyes and a frown. `flash("oops")` shows it for 1.2 s when a step fails, even mid-work. `feel("oops")` shows it when a whole answer fails.
   - Esc (`self.stopping`) no longer looks like a failure.
   - Plume's lashes skip any face with eyes in row 0.
5. **Split `app.py`** (1,506 → 668 lines) into mixins: `reply`, `face`, `asking`, `commands`, `characters`, `projects`, `remote`, `sudo_ui`, plus `settings`, `widgets`, `texts`, `style`. ⚠️ Textual only finds `@on(...)` handlers on real MessagePump classes, so `pressed`, `submitted` and `sudo_pw_entered` must stay in `QuillApp` and hand off to the mixins.
6. **Window title**: `write_tty()` opens `/dev/tty` directly (no more private `_driver`), sets OSC 0, puts the title back every 3 s, saves and restores the terminal's own title (`CSI 22;0t` / `23;0t`), and sets `CLAUDE_CODE_DISABLE_TERMINAL_TITLE=1` for the child. **The real cause of the title reverting wasn't confirmed** (no terminal in Claude's shell to test with). These measures cover both likely causes.
7. **Resume commands like Claude Code's** (asked mid-chat):
   - `engine.resume_request()` handles the flags. `-c`/`--c`/`--continue` go on to Claude Code. `-r`/`--r`/`--resume` alone or with a word open Quill's chat list (searched). `--resume <uuid>` goes on to Claude Code.
   - In chat: `/resume [word]`, `--resume`, `-r`, `/continue`, `-c`, and `/projects` (the old picker).
   - `sessions.chats()` lists every chat with its `ai-title`/`custom-title`, reading only the first and last 2 MB of each file, cached in `~/.cache/quill/chats.json` (~1 s cold, 0.03 s warm for 95 chats / 385 MB).
   - A typed number now picks a row in either list. Before, typing "2" started a chat called "2", and one exists in the history.
8. **Bubble scroll** (asked mid-chat): `reply.flush()` only follows the reply if you're at the bottom. `show()` and `new_turn()` set `self.jump`, so new things still bring you down.
9. Quill kills its Claude Code child in `on_unmount`, however it closes.
10. **Tests**: `tests/test_units.py` (15) and `tests/test_app.py` (8, real app headless against `tests/fake_claude.py`, in throwaway config/cache/claude dirs). Run: `.venv/bin/python -m unittest discover -s tests -t .` → **23 OK** at the end of this chat. One test (`test_chat_reply_and_faces`) failed once with a `MountError` at shutdown, which is now caught in `flush()`. It passed in 4 solo runs and 4 full runs after that.

## What to test by hand (in a real terminal)
1. `plume`: the window/task-bar title says **Plume** and stays that way during a long job. It goes back to normal after `/exit`.
2. Ask something that makes Claude think: watch for the **loading-square eyes**. Make a command fail (e.g. "run `false`"): **X eyes** for a moment.
3. `/character`, then ask "who are you?" It should be Quill now. F2 history shouldn't show the `[Quill note…]`.
4. Scroll up in the bubble during a long answer: it shouldn't pull you down.
5. `/rules`, then ask Plume to "turn on the test repos rule" and check `~/.config/quill/config.md`.
6. `/resume`, `/resume quill`, a number, Older/Newer. `/continue`. From a terminal: `plume -r`, `quill --c`.
7. Make a small change in some project, then `/exit`. Watch the wrap-up (docs, commit, summary), then Close now / Stay open / let the 30 s run out. Also try `/exit now`, and Ctrl+Q twice.

## Checked in a second chat (2026-11-20, later)
- Tests: **23 OK**. Every `self.*` the mixins use resolves to something defined (AST check), all files compile.
- Read through items 1–9 above against the code: all there and wired up. The rules system is live (that chat's system note had *Wrap up* on, *Test repos* off, and the `config.md` pointer).
- ⚠️ **One edge case, not fixed:** `/exit` (or Ctrl+Q) *while Claude is still busy* on another answer. `send()` then queues the wrap-up note into the running turn, and `wrapped()` runs on the **next** `result`. If Claude Code answers the queued note as a separate turn, the first `result` (the old answer) starts the 30 s countdown, and Quill could close in the middle of the real wrap-up. Fix idea: in `close_after_wrap_up`, if `self.busy`, either wait for the current turn to end before sending the note, or tell the user "finishing this step first". Check how the installed Claude Code handles a mid-turn message (folded in vs its own turn) before choosing. Test 7 below should include this case.

## Decisions still open
- Commits still go straight to `main` (the 2026-12-16 redesign went in as 1833f6c that way). Still open: branch + PR from now on, since the repo is public? Then probably **v0.5.0**.
- Whether this HANDOFF.md belongs in the public repo.
- Test repos rule now off by default. On this machine that changes nothing, because `~/.claude/CLAUDE.md` has the same rule. Turn it on in `config.md` if Quill should say it too.

## Asked for next (on ROADMAP.md → Next)
- Sent messages (the `#you` line, max 3 rows today) become a wrapping box that grows to 3 rows and then scrolls like the bubble, with the same "don't pull me down while I read" behaviour, so earlier messages can be read back.
- **Send now: Ctrl+X then Ctrl+S** (the user's description of Claude Code's chord). While Quill is busy, a typed message normally waits: it's handed to Claude Code, which reads it once the current step finishes ("Got it. I'll read that as soon as I finish this step"). This chord skips that wait and sends the message straight away. That probably means interrupting the current step (like Esc), then sending at once, and the bubble should say so. Before building, check how the installed Claude Code does it in headless mode, so Quill matches.
- **Up arrow** in the message box recalls your previous message to edit and resend (Claude Code style). It should probably work only when the cursor is on the first line, so moving around a multi-line message still works.

- **Ctrl+V to paste** (asked 2026-11-21). Ctrl+C already copies anything Quill or Plume says (drag + Ctrl+C), but pasting into the message box only works with Ctrl+Shift+V, which the terminal does itself. Likely cause: Textual's `TextArea` maps Ctrl+V to `app.clipboard`, Textual's own in-app clipboard, not the desktop one, so it pastes nothing (or only what Quill copied). Fix idea: in `ChatBox._on_key` (`quill/widgets.py`), catch `ctrl+v` and insert the output of `wl-paste --no-newline` (Wayland) or `xclip -selection clipboard -o` / `xsel --clipboard --output` (X11), the reverse of `copy_to_clipboard()` in `app.py`. Fall back to `app.clipboard` if no tool is found. Test in Konsole (tower) and xfce4-terminal (tecra), with multi-line text too.

## New bodies, poses and faces (2026-12-16, hand-tested and approved by David, committed)
Asked 2026-12-16: robot grows with the window, more proportional body, smoother loading eyes, arms/legs, more expressions, Plume's blush vs lipstick. Full list: CHANGELOG → *Unreleased* (top six lines).
- **`quill/sprites.py`**, v2 section at the bottom: one 18×23 canvas for both characters, built in layers: head (10×8, screen 8×5 at `FACE_X, FACE_Y`), torso (Plume: pearls + skirt), arms and legs from `pose_for(who, face)`, extras (notes / hearts / zzz / book) animated by `tick`. `ARMS` lists the arm on the left of the picture; the other is `_mirror`ed. Crossed arms (`CROSS`) and the hip pop (`legs == "pop"`, shifts everything above the legs 1 px) are special. Face strings: `a` lit, `M` = mouth pixel outside rows 3-4 (Plume paints mouths `r`), blush `h` is skipped next to any mouth pixel. The old `ROBOT`/`PLUME` and the A-C mock-ups are still there for `preview.py`.
- **Limbs (later the same day, after David's first look):** arms and legs were 1 px and read as a stick figure, so every arm is now 2 px thick (`_two()` / `_arm()` build each pose as pairs; shoulders at x 3-4 and 13-14), and both characters' legs are 2 px with 3 px feet. `CROSS` and the hip `pop` were redrawn to match.
- **Size:** `fit_scale()` in `sprites.py`, used by `app.on_resize` (sets `#quill` width and the tail's margin from `MOUTH_ROW`) and the chooser. 80×25 → 1, 90×30 → 2, half 1080p → 3, full 1080p → 4.
- **When each face shows:** `quill/face.py`. Long step (`WAIT_AFTER` 4 s) → whistle / read; idle 10 min → sleepy; `react_to()` on each typed message: please/thanks → love, hi/hey/morning → happy (wave), first message of the window with neither → sass (Plume) / huff (Quill). Esc → surprised, done after 30 s+ → proud, `/character` → wink.
- `render_sprite` pads an odd number of pixel rows. `last_frame` is still `(face, bulb)` (tests read it); `last_art` is what's on screen.
- Tests: **27 OK**. New: loading ring has 8 stops, blush never touches lipstick, every pose fits the canvas, `fit_scale` sizes. The scroll test was flaky before this (4/6 failures on the old code): it scrolled to the bottom mid-render. It now waits for the render, 6/6 OK.
- **To test by hand:** `plume` and `quill` in a small, half-screen and full-screen window (resize live too). Ask for something slow (e.g. "run `sleep 8`"): loading eyes → typing → whistle/book. "run `false`" → shrug. Open with a bare task (sass/huff) vs. "thanks" (hearts). Esc mid-answer (surprised). `/character` (wink).

## Moods (2026-11-24, not committed yet)
`mood_note()` in `quill/characters.py`, added to `persona_note()`, so it's in the system prompt and the `/character` switch note. Each `PERSONAS` entry now has 5 fields: name, pronouns, about, **warm** opener, **cold** opener. Greeted / please / thanks → one warm line. Straight into the task → one salty line (Quill) or sassy, blunt line (Plume). After that line the work is unchanged. Thank-you warms them back up. No mood when the user is stressed or something is urgent, or during the wrap-up. Tests: **24 OK**.
**Testing put off until later (asked 2026-11-24).** Still uncommitted, waiting for that test and an "approved". To test by hand: open `plume`, pick a project, then try "good morning Plume, can you…" vs. a bare task. Same with `quill`. Then a "thanks" afterwards.

## Phone setup (2026-11-22, done and working)
Documented in `docs/phone.md` (README → *Bonus: Quill on your phone*). The user's own S25 setup:
- Termux 0.118.3 + Termux:Widget v0.15.0, both GitHub builds (same signing key).
- `~/.shortcuts/Quill` and `Plume` run `ssh -t -o ConnectTimeout=10 dalaran "tmux new -A -s quill -c /run/media/system/Deep_Storage bash -lc quill"`. Deep_Storage holds GitHub Projects + Claude Projects on dalaran. On SSH failure (255) they say to check Tailscale.
- `~/.termux/termux.properties` has a KEYBOARD key added. Quill captures taps, so tapping the input doesn't open the keyboard.
- Typing works, and leaving/returning to the app works. Still to try: `/exit` from the phone, and the wrap-up countdown there.

## Ideas noted, not started
- Character voices editable in `config.md` (ROADMAP "Later").
- F2 history that updates live while it's open (ROADMAP "Later"). Today it's a snapshot, and log items only arrive when a turn ends.
