# 📱 Bonus: Quill on your phone

Quill and Plume run on your computer, but you can talk to them from an Android phone. One tap on a home-screen widget opens Quill full screen, right where you left off. Tested on a Galaxy S25 Ultra with Termux.

How it works: the phone SSHes into your computer and runs `quill` inside `tmux`. Close the app or lose signal, and tmux keeps Quill running; the next tap drops you back in.

## What you need
- **On the computer:** Quill installed, `tmux`, and an SSH server that the phone can reach. A private network like [Tailscale](https://tailscale.com) works well, so SSH never faces the open internet. Key-only SSH means no password prompt on every tap.
- **On the phone:**
  - [Termux](https://github.com/termux/termux-app) (terminal)
  - [Termux:Widget](https://github.com/termux/termux-widget) (home-screen buttons)
  - Both must come from the **same place** (both GitHub releases, or both F-Droid), because they have to share a signing key. A mismatched pair won't install.

## 1. SSH from Termux
In Termux:

```bash
pkg install openssh
ssh-keygen -t ed25519            # Enter for no passphrase, or add one as a lock
cat ~/.ssh/id_ed25519.pub        # add this line to ~/.ssh/authorized_keys on the computer
```

Then give the computer a short name in `~/.ssh/config`:

```
Host desk
    HostName 100.x.y.z           # your computer's Tailscale IP or name
    User you
    IdentityFile ~/.ssh/id_ed25519
    ServerAliveInterval 30
```

Check that `ssh desk` logs in without asking for a password.

## 2. The button scripts
Termux:Widget shows every script in `~/.shortcuts/`. Make `~/.shortcuts/Quill`:

```bash
#!/data/data/com.termux/files/usr/bin/bash
echo "Connecting for Quill..."
ssh -t -o ConnectTimeout=10 desk "tmux new -A -s quill -c ~/Projects bash -lc quill"
if [ $? -eq 255 ]; then
  echo
  echo "Couldn't reach the computer. Is Tailscale on and connected?"
  read -p "Press Enter to close."
fi
```

- `tmux new -A -s quill` makes a new session called `quill`, or reattaches to it if it's already running.
- `-c ~/Projects` is the folder Quill starts in. Point it at the folder that holds your projects. It only applies when the session is new.
- `bash -lc quill` runs a login shell, so `~/.local/bin` is on the PATH.
- The `255` check catches SSH failures, so you see a message instead of a blank screen.

For Plume, copy it to `~/.shortcuts/Plume` and change `quill` to `plume` (both the session name and the command). Then `chmod 700 ~/.shortcuts/*`.

## 3. The widget
Long-press the home screen → **Widgets** → **Termux:Widget**, and drag it onto the screen. It lists Quill and Plume; tap one.

## 4. Bring the keyboard back
Quill uses taps for its buttons, so tapping the message box doesn't open the phone keyboard. Add a **KEYBOARD** key to Termux's extra-keys bar in `~/.termux/termux.properties`:

```
extra-keys = [["ESC","/","-","HOME","UP","END","PGUP","KEYBOARD"],["TAB","CTRL","ALT","LEFT","DOWN","RIGHT","PGDN","ENTER"]]
```

Run `termux-reload-settings` (or restart Termux). The bar stays on screen when the keyboard is hidden, so KEYBOARD always brings it back. Swiping in from the left edge also has a KEYBOARD button.

## Good to know
- **Leaving vs. quitting:** swiping Termux away leaves Quill running on the computer. `/exit` or Ctrl+Q ends the session (with the usual wrap-up).
- **Blank screen or "Couldn't reach the computer"?** Check that Tailscale (or your VPN) is connected on the phone.
- `\` + Enter makes a new line, the same as on the desktop.
