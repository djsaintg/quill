# 📜 Changelog

## Unreleased
- **Plume's book, redrawn:** she now holds a half-open book in a V (teal cover, cream pages; teal because aurora turns blue into her skirt's purple): one hand cups the spine from below, the other rests on the outer edge of the far page and lifts its corner to turn it. The old flat strip of white made it look like her hands were on her hips
- **Sprite fixes:** white fingertips on the chin, hip, wave, hands-up and shrug poses so hands stand out from the head and shirt; Quill whistles through a tiny one-pixel "o" that no longer runs into his eye; Quill's foot tap only lifts the toe instead of bending the whole leg
- **Clean `/exit` in Konsole:** `/exit` used to close the window by sending its shell a hang-up signal, and Konsole 26.x treats a shell killed that way as a crash ("Warning: Program '/bin/bash' crashed.", window stays open). `install.sh` now adds a small shell hook (`bin/quill-shell.sh`, bash/zsh) so the shell just runs `exit`; without the hook (fish, or not reinstalled) the old hang-up is still used. Run `./install.sh` again to get it
- **Code blocks wrap:** long commands in a code box now wrap inside the bubble instead of being cut off at its edge (Textual scrolled them sideways with the scrollbar hidden). Drag-select + Ctrl+C still copies the command as one line
- **Grows with the window:** Quill and Plume scale up in whole pixels to fill their side of the screen (up to half the width, the bubble always keeps ~54 columns), so a big window no longer leaves an empty strip beside a tiny robot. The bubble's tail follows their mouth at every size, and the first-start chooser scales too
- **New bodies:** a smaller CRT head on a longer body, with **arms and legs** that pose with the mood: a wave when you say hi or they're happy, a hand up when they have a question, a shrug when something fails, a hand to the chin while thinking, typing while working, hands on hips when proud. Arms and legs are two pixels thick with three-pixel feet, so they match the head and body instead of looking like a stick figure
- **New faces:** sass (raised brow + side-eye; Plume crosses her arms and pops a hip on one leg), huff (Quill's mock grumble, hands on hips, tapping a foot), love (heart eyes, clasped hands, floating hearts for please / thank you), surprised (Esc), proud (after a long job), wink (character switch), sleepy (zzz after 10 quiet minutes), and an idle glance around every half minute
- **Waiting on a long step** (4 s+): Quill whistles (o mouth, music notes, foot tapping), Plume reads a little book and turns the pages
- **Loading eyes, smoother:** a small two-pixel pupil runs round a 3×3 ring, stopping at each of its 8 pixels, while the mouth fills like a loading bar
- **Plume's blush** has its own dusty-rose colour and stays clear of her lipstick, so a wide mouth never runs into her cheeks
- **Manners matter (a little):** say good morning, hey Plume, please or thank you and you get a warm "of course, let's get to work" (and hearts or a wave on screen). Jump straight into the task and Quill gets a bit salty, Plume sassy and blunt, for one line. Then the work is the same as always. A later thank-you warms them right back up, and the mood stays out of urgent or stressful moments and the wrap-up
- **Bonus: Quill on your phone** ([docs/phone.md](docs/phone.md)): a Termux:Widget button SSHes into your computer and opens Quill (or Plume) in `tmux`, in the folder you choose; a KEYBOARD key brings the phone keyboard back. Tested on a Galaxy S25 Ultra
- **Wrap-up on exit:** `/exit`, `/terminal` and Ctrl+Q first ask Claude to bring every changed project's docs up to date and commit/push where your own rules allow; the summary stays up for 30 s (Close now / Stay open, or just type). Esc stops the wrap-up, `/exit now` or Ctrl+Q twice skips it, and a chat where nothing was said closes straight away
- **`config.md` rules:** `~/.config/quill/config.md` is a checklist of rules Claude follows in every chat; you (or your character) tick them on and off, reword them or add your own. Built in: *Wrap up* (on) and *Test repos* (now **off** by default, it was always on). `/rules` shows them
- **Characters have their own voice:** Quill (he/him) is upbeat and practical, Plume (she/her) calm and thoughtful; `/character` mid-chat tells Claude about the switch with your next message. Only the tone changes, never how carefully the work is done
- **New faces:** loading-square eyes while thinking, ✗ eyes for a moment when a step fails (and with a frown when a whole answer fails); pressing Esc no longer looks like a failure
- **Every earlier chat:** `/resume` (also `--resume`, `-r`, `/resume <word>`) lists all chats with their titles, a page at a time, searchable; `/continue` / `-c` opens the last chat in this folder; `quill -r` / `plume --resume [word]` start on that list, `--c` / `--r` work like `-c` / `-r`. The old project list is `/projects`
- **Typing a number** in the project or chat list now picks that row (it used to start a new chat called "2")
- **Read at your own pace:** scrolled up in the bubble, it now updates quietly instead of jumping to the bottom; a new answer or question still brings you down
- **Window title** names whoever's at the desk and stays that way (Claude Code is told not to set titles, and Quill puts its own back every few seconds); your terminal's own title comes back when Quill closes
- Quill always stops its Claude Code when it closes, however it closes
- Under the hood: `app.py` (1,500 lines) split into small parts (`reply`, `face`, `asking`, `commands`, `characters`, `projects`, `remote`, `sudo_ui`, `settings`, `widgets`, `texts`, `style`); 23 tests in `tests/` (`.venv/bin/python -m unittest discover -s tests -t .`), the app ones driving Quill against a fake `claude`
- **Live steps in the bubble:** while Claude works you see each step as it happens (`⠋ Reading app.py…`), then a one-liner once it's done (`✓ Read app.py · 130 lines`, `✗ Ran: … · exit code 2`), with Claude's notes in between; a helper's step shows what the helper is doing

## v0.4.0 — 2026-11-20
- **Plume**, a second character (a feather instead of an antenna), with her own expressions
- First-start chooser: Quill on the left in `classic` colours, Plume on the right in `aurora`; `/character` switches, and the `quill` / `plume` commands open their own character
- Colour schemes per character: `/theme classic|aurora` (aurora = Tokyo Night purples)
- First launch asks your name and suggests the one Claude already knows; `/name`
- Project list in the greeting: the next roadmap item (or where Claude left off) for each recent project; chats started in a folder of projects are filed under the project they worked in; continue the last chat or start fresh
- Multi-line input: `\` + Enter or Ctrl+J
- Permissions: auto mode, like a normal Claude Code session; "don't ask again" covers that level for this chat only and is never saved; several permission requests at once are queued instead of lost
- Sudo asks with a password box even when off ("Run it once")
- Status line shows what's running, for how long, and when Claude's servers go quiet
- Desktop pop-ups when you're needed or a long job finishes (`/notify`)
- `/remote-control` (`/rc`) carries the chat to the Claude app or claude.ai
- `/exit` closes the terminal window too; `/terminal` goes back to the prompt
- Throwaway "test repo" rule built into Claude's instructions
- README: disclaimer, Settings, Privacy

## v0.2.0 — 2026-11-19
- Copy and paste (drag + Ctrl+C, F3), half-size Quill in small windows, wrapped commands in prompts
- Optional sudo with a password prompt in Quill

## v0.1.0 — 2026-11-19
- First version: Quill with a speech bubble, live moods, permission and question buttons, F2 history
