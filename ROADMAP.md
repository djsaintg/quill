# 🗺️ Quill roadmap

Quill (and Plume) is a pixel desk-robot face for Claude Code. What's done is in [CHANGELOG.md](CHANGELOG.md).

## Next
- [ ] **Bug (2026-12-31): text before a tool call is lost.** When Claude writes an answer and then runs a tool in the same turn, the bubble shows only the text after the last tool call, so the earlier answer never appears (a whole laptop review vanished behind a screenshot delete). Keep every text block of the turn in the bubble (lesson #370)
- [ ] Check that messages sent from the Claude app or claude.ai during `/rc` (Remote Control) show up in Quill as "you (remote)"
- [ ] `/exit` while Claude is still busy: wait for the current answer before the wrap-up, so the close countdown can't start early
- [ ] Test the Unreleased changes in a real chat (see HANDOFF.md), then release v0.5.0
- [ ] Your sent messages in a wrapping box that grows to 3 rows, then scrolls like the speech bubble, so you can look back over what you've sent
- [ ] **Send now** (Ctrl+X then Ctrl+S, like Claude Code): while Quill is busy, send your message straight away instead of waiting until the current step is done
- [ ] **Up arrow** in the message box brings back your previous message to edit and send again, like Claude Code
- [ ] Paste images into the message box
- [ ] **Ctrl+V pastes** into the message box. Copying already works with Ctrl+C (drag over Quill's or Plume's text), but pasting still needs Ctrl+Shift+V. Ctrl+V should paste from the desktop clipboard too

## Performance (noted 2026-12-19)
- [ ] **Lower Quill's CPU use while it runs.** On tecra (i7-6600U) the `python -m quill` process sat at ~22–34% CPU during a normal chat (`top`, 2026-12-19), enough to keep the fan up and spoil idle measurements for Tecra Fedora. Look into: redrawing only when something changes (no fixed-rate full redraws when idle), a lower frame rate or a pause for idle animation, an idle state when the window isn't focused, and profiling (`py-spy top --pid <pid>`) to find the hot loop

## Sprite fixes (noted 2026-12-17; fixed 2026-12-27, tested live and approved by David)
- [x] **Fingers on the hands** (Quill and Plume): with a hand to the chin while thinking, the hand blends into the chin and shirt because the colours are so close. Give hands simple 8-bit fingers (a pixel or two, maybe a darker outline or knuckle shade) so the pose reads clearly. Check the other hand poses too (wave, clasped, hands on hips)
- [x] **Quill's foot tap** (thinking / whistle / huff): the whole leg bends at the knee, so it looks like stomping. Keep the leg and heel still and only lift the toe pixel(s) up and down
- [x] **Quill's whistle face**: the left eye and the "o" mouth run together into one blob. Move the mouth down/off to the side, or shrink it, so there's at least a pixel of face between eye and mouth
- [x] **Plume's reading book** (David, 2026-12-27): the flat book looked like hands on her waist. Now a half-open V book, one hand on the spine, the other on the page edge (turns the corner)
- [ ] **Quill's foot tap, part 2** (David, 2026-12-31; thinking / whistle / huff): his foot is 3 pixels wide and today
      only the toe pixel lifts 1, so it reads as curling his toes. Lift the toe 1 pixel *and* the middle pixel half a
      pixel, heel stays down, so the whole foot pivots on the heel. The grid has no half pixels, so fake it: e.g. a
      shaded/darker middle pixel on the up frame, a half-block cell if the renderer can, or an extra in-between frame
      (middle up 1 for one tick). Code: `_legs()`, the `tap*` branch (~line 323) only moves `max(_mirror(foot))`
- Where: all in `quill/sprites.py`: `ARMS` (`_arm(... hand=...)`, chin pose ~line 228), `LEGS` + `_legs()` (`tap*`, ~line 298), `FACES["whistle"]` (~line 170)

## Later / ideas
- [ ] Page Up/Down to scroll the bubble from the keyboard (today those keys go to the input box). Also: Matrix Terminal as a wrapper broke mouse-wheel scrolling and drag-select in the bubble on dalaran (2026-12-22, fine once Matrix was off); worth a README note if Matrix ever comes back
- [ ] Bubble follow edge case: pressing End while a long reply is still rendering can leave you a few lines above the bottom until the next new answer (the reply grows after the jump). Fix idea: remember "you're at the bottom" from your own scrolling instead of measuring it at each update
- [ ] More poses: a stretch after waking up, a little dance when a big job finishes
- [ ] A floating Quill/Plume bubble on Android that talks to Claude Code on your computer
- [ ] More colour schemes and characters
- [ ] Character voices (and their greeted / not-greeted moods) editable in `config.md` too (today only the rules are)
- [ ] F2 history that updates live while it's open
- [ ] macOS support (sudo, window closing and pop-ups use Linux tools today)
- [ ] Other AI back ends besides Claude Code
- [ ] **Desktop buddy mode** (David, 2026-12-27; the original Clippy-style idea): when activated, Quill/Plume drop the
      terminal window and stand free on the desktop. Everything but the character, the bubbles and the input goes
      transparent; both bubbles keep their outlines and scroll bars. The header shrinks to a small tag on top of
      Quill's bubble (clear background; the purple bar still shows when `/sudo` is on). The status line, "you:" line and
      key hints stay stuck to David's bubble. Ways to build it: a frameless, transparent Konsole profile (quick, but
      the text stays one rectangle) or a transparent Qt window that draws the robot + bubbles and lets clicks through
      everywhere else (the real thing; KWin on Wayland). Parked in `IDEAS.md`; after v0.5.0

- **Idea (David, 2026-12-25):** the built-in default of the Wrap up rule (`quill/settings.py`) could gain the Lessons
  Learned + project-map step that David's own `config.md` rule now has (add new lessons, `map.sh status` + graphify
  `--update` refresh, report rows + token cost). `/exit` already uses whatever config.md says, so this only matters
  for fresh installs; keep it optional/generic for other users (they won't have the map).
