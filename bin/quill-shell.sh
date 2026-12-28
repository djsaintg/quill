# Quill shell hook (bash/zsh), sourced from your shell's rc file by ./install.sh.
# Lets /exit close the terminal window with a normal `exit`, instead of the launcher
# sending the window's shell a hang-up signal. Some terminals (Konsole 26.x) treat a shell
# killed by a signal as a crash: they keep the window open with "Program '/bin/bash' crashed."
# The launcher still decides whether closing is safe; code 77 means "close this window".
quill() { QUILL_HOOK=1 command quill "$@"; local c=$?; [ "$c" -eq 77 ] && exit 0; return "$c"; }
plume() { QUILL_HOOK=1 command plume "$@"; local c=$?; [ "$c" -eq 77 ] && exit 0; return "$c"; }
