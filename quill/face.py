"""Quill's face (and arms and legs): which expression and pose to show, a few times a second."""
import re
import time

from textual.css.query import NoMatches
from textual.widgets import Static

from .sprites import BULB, sprite
from .widgets import render_sprite

WAIT_AFTER = 4.0      # a step running this long: Quill whistles, Plume reads
SLEEP_AFTER = 600.0   # nothing from you or Claude for 10 minutes: dozing off

# Manners, for the face only (the words are Claude's, see characters.persona_note).
POLITE = re.compile(r"\b(please|pls|plz|thanks|thank you|thank u|thx|ty|cheers|appreciate it)\b|<3|❤")
GREETING = re.compile(r"^\W*(hi|hiya|hey|hello|howdy|yo|heya|g'?day|good (morning|afternoon|evening)"
                      r"|morning|evening)\b")


class FaceMixin:
    def feel(self, mood, secs=1.5):
        """An expression that lasts a little while once I'm not busy (happy, oops, sad)."""
        self.mood, self.mood_until = mood, time.monotonic() + secs

    def flash(self, face, secs=1.2):
        """A quick reaction that shows even in the middle of work (a step just failed)."""
        self.flash_face, self.flash_until = face, time.monotonic() + secs

    def react_to(self, text):
        """How your message lands: hearts for please/thank you, a wave for hello, and a bit of
        attitude if the first message of the window skips both."""
        low = text.lower()
        if POLITE.search(low):
            self.flash("love", 2.5)
        elif GREETING.search(low):
            self.flash("happy", 2.0)
        elif not self.greeted:
            self.flash("sass" if self.who == "plume" else "huff", 2.5)  # an eyebrow / a mock grumble
        self.greeted = True

    # ---------- animation ----------
    def animate(self):
        self.tick += 1
        self.spin()
        now = time.monotonic()
        if not self.tool_active:
            self.tool_since = 0.0
        elif not self.tool_since:
            self.tool_since = now
        if self.pending or self.dialog:
            face, bulb = "ask", ("ask" if self.tick % 4 < 2 else "off")
        elif self.flash_face and now < self.flash_until:
            face, bulb = self.flash_face, self.flash_face
        elif now - self.last_delta < 0.4:
            face, bulb = ("talk1" if self.tick % 2 else "talk2"), "think"
        elif self.busy and self.tool_active and now - self.tool_since > WAIT_AFTER:
            # a long step: nothing to do but wait for it
            face = "whistle" if self.who != "plume" else f"read{1 + (self.tick // 8) % 2}"
            bulb = "wait"
        elif self.busy and self.tool_active:
            face, bulb = ("workL" if (self.tick // 4) % 2 else "workR"), "work"
        elif self.busy:
            face, bulb = f"load{self.tick % 8}{(self.tick // 8) % 4 + 1}", "think"
        elif self.mood and now < self.mood_until:
            face, bulb = self.mood, self.mood
        elif now - max(self.last_seen, self.last_event) > SLEEP_AFTER:
            face, bulb = "sleepy", "sleep"
        else:  # idle: blink now and then, and glance around about every 30 s
            glance = self.tick % 200
            face = ("lookL" if 100 <= glance < 110 else "lookR" if 110 <= glance < 120
                    else "blink" if self.tick % 28 == 0 else "idle")
            bulb = "idle"
        if bulb not in BULB:
            bulb = {"proud": "happy", "wink": "happy", "surprised": "ask"}.get(bulb, "ask")
        art = sprite(self.who, face, bulb, self.tick)
        if self.last_frame is None or art != self.last_art:  # last_frame = None: draw again
            self.last_frame, self.last_art = (face, bulb), art
            try:
                self.query_one("#quill", Static).update(
                    render_sprite(art, self.scale, self.pal, self.bgc))
            except NoMatches:
                pass  # closing
