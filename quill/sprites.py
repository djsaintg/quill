"""Pixel-art sprites for Quill and Plume, drawn in the Sweetie 16 palette.

Each sprite is a list of equal-length strings; one character = one pixel.
'.' is transparent. Rendered in the terminal with half-block characters,
so two pixel rows fit in one text row and pixels come out square.
"""

PALETTE = {
    "k": "#1a1c2c",  # outline / near-black
    "p": "#5d275d",  # plum
    "r": "#b13e53",  # red
    "o": "#ef7d57",  # orange
    "y": "#ffcd75",  # yellow
    "l": "#a7f070",  # lime
    "g": "#38b764",  # green
    "t": "#257179",  # teal
    "n": "#29366f",  # navy
    "b": "#3b5dc9",  # blue
    "c": "#41a6f6",  # sky
    "a": "#73eff7",  # aqua
    "w": "#f4f4f4",  # white
    "s": "#94b0c2",  # light grey
    "m": "#566c86",  # grey
    "d": "#333c57",  # dark slate
    "h": "#c26a7a",  # blush (Plume's cheeks: softer than her lipstick)
}

# --- Option A: the owl clerk (spectacles, quill tucked behind the ear) ---
OWL = [
    "..k..........k..",
    "..kk........kkww",
    "..kpk......kpkws",
    "..kppkkkkkkppkw.",
    ".kppppppppppppk.",
    ".kpmmmmppmmmmpk.",
    "kpmwwwwmmwwwwmpk",
    "kpmwkkwmmwkkwmpk",
    "kpmwkwwmmwkwwmpk",
    "kpmwwwwmmwwwwmpk",
    "kppmmmmoommmmppk",
    "kpppppkookpppppk",
    "kppyyyyyyyyyyppk",
    "kpyywyywyywyyypk",
    "kpyyyyyyyyyyyypk",
    ".kpyywyywyywypk.",
    "..kkyyyyyyyykk..",
    "...kokk..kkok...",
]

# --- Option B: the living inkwell (quill feather sticking out the top) ---
INKWELL = [
    "...........kk...",
    "..........kwwk..",
    ".........kwswk..",
    "........kwswk...",
    ".......kwswk....",
    "......kkmkk.....",
    ".....kdmddk.....",
    ".....kddddk.....",
    "...kkddddddkk...",
    "..knnnnnnnnnnk..",
    ".knbbbbbbbbbbnk.",
    ".knbwwbbbbwwbnk.",
    ".knbwkbbbbwkbnk.",
    ".knbbbbbbbbbbnk.",
    ".knbbkbbbbkbbnk.",
    ".knnbbkkkkbbnnk.",
    "..knnnnnnnnnnk..",
    "...kkkkkkkkkk...",
]

# --- Option C: the sticky note (folded corner, writing lines) ---
NOTE = [
    ".kkkkkkkkkkkkkk.",
    ".kyyyyyyyyyyyyk.",
    ".kyyyyyyyyyyyyk.",
    ".kyykkyyyykkyyk.",
    ".kyykwyyyykwyyk.",
    ".kyykkyyyykkyyk.",
    ".kyryyyyyyyyryk.",
    ".kyyyykyykyyyyk.",
    ".kyyyyykkyyyyyk.",
    ".kyyyyyyyyyyyyk.",
    ".kymmmmmmmmyyyk.",
    ".kyyyyyyyyyyyyk.",
    ".kymmmmmmyykkkk.",
    ".kyyyyyyyykook..",
    ".kymmmmyyykok...",
    ".kyyyyyyyykk....",
    ".kkkkkkkkkk.....",
    "................",
]

# --- Option D: the desk robot (CRT head, collar and tie) ---
ROBOT = [
    ".......yy.......",
    ".......kk.......",
    "..kkkkkkkkkkkk..",
    ".kssssssssssssk.",
    ".kskkkkkkkkkksk.",
    ".kskttttttttksk.",
    ".ksktaattaatksk.",
    ".ksktaattaatksk.",
    ".kskttttttttksk.",
    ".ksktttaatttksk.",
    ".kskkkkkkkkkksk.",
    ".kssssssssssmsk.",
    "..kkkkkkkkkkkk..",
    "....kddddddk....",
    "...kddwrwdddk...",
    "...kdddrddddk...",
    "...kkkkkkkkkk...",
    "....km....mk....",
]

OPTIONS = {
    "A": ("Owl clerk", OWL),
    "B": ("Inkwell", INKWELL),
    "C": ("Sticky note", NOTE),
    "D": ("Desk robot", ROBOT),
}


# ---------------------------------------------------------------------------
# Quill and Plume (v2, 2026-12-16): the desk robot with a smaller CRT head, a
# longer body, arms and legs. Every frame is built from layers on an 18 x 23
# canvas: head + face, body, arms and legs (a pose), then extras (music notes,
# hearts, z's). Both characters share the canvas so they line up everywhere;
# Quill's antenna is shorter than Plume's feather, so his top rows stay free
# for his music notes.
# ---------------------------------------------------------------------------

W, H = 18, 23
HEAD = ["ssssssssss", "skkkkkkkks"] + ["s" + "." * 8 + "s"] * 5 + ["sssssssmss"]
HEAD_X, HEAD_Y = 4, 4      # the head is 10 x 8
FACE_X, FACE_Y = 5, 6      # the screen (face) is 8 x 5
NECK_Y, TORSO_Y, LEGS_Y = 12, 13, 19
FEET_Y = LEGS_Y + 3
MOUTH_ROW = FACE_Y + 4     # where the speech bubble's tail points

TORSO = {
    "quill": (5, ["dwwrrwwd", "ddwrrwdd", "dddrrddd", "dddrrddd", "dddddddd", "dddddddd"]),
    "plume": (5, ["dwdwwdwd", "dddddddd", "dddddddd", "dddddddd"]),
}
SKIRT = [".pppppppp.", "pppppppppp"]  # Plume's dress, under her pearls

# Faces: 8 x 5. 'a' = lit pixel. 'M' = a mouth pixel outside rows 3-4 (Plume
# paints mouths in lipstick; rows 3-4 are always mouth).
FACES = {
    "idle":    ["tttttttt", "taattaat", "taattaat", "tttttttt", "tttaattt"],
    "blink":   ["tttttttt", "tttttttt", "taattaat", "tttttttt", "tttaattt"],
    "talk1":   ["tttttttt", "taattaat", "taattaat", "tttaattt", "tttaattt"],
    "talk2":   ["tttttttt", "taattaat", "taattaat", "tttttttt", "ttaaaatt"],
    "think1":  ["taattaat", "taattaat", "tttttttt", "tttttttt", "tatttttt"],
    "think2":  ["taattaat", "taattaat", "tttttttt", "tttttttt", "tatatttt"],
    "think3":  ["taattaat", "taattaat", "tttttttt", "tttttttt", "tatatatt"],
    "workL":   ["tttttttt", "aattaatt", "aattaatt", "tttttttt", "tttaattt"],
    "workR":   ["tttttttt", "ttaattaa", "ttaattaa", "tttttttt", "tttaattt"],
    "ask":     ["taattaat", "taattaat", "taattaat", "tttttttt", "ttaaaatt"],
    "happy":   ["tttttttt", "taattaat", "attaatta", "tttttttt", "taaaaaat"],
    "sad":     ["tttttttt", "taattaat", "tttttttt", "ttaaaatt", "tattttat"],
    "oops":    ["atattata", "tattttat", "atattata", "ttaaaatt", "tattttat"],
    # new in v2
    "sass":    ["tttttaat", "aaattttt", "ttattata", "tttttttt", "ttttaaat"],  # brow up, side-eye, smirk
    "love":    ["atattata", "aaattaaa", "tattttat", "tttttttt", "ttaaaatt"],  # heart eyes
    "surprised": ["taattaat", "taattaat", "tttMMttt", "ttattatt", "tttaattt"],  # O mouth
    "sleepy":  ["tttttttt", "tttttttt", "taattaat", "tttttttt", "tttaattt"],
    "wink":    ["tttttttt", "taattttt", "taattaat", "tttttttt", "taaaaaat"],
    "proud":   ["tttttttt", "tattttat", "atattata", "tttttttt", "taaaaaat"],  # ^ ^ eyes
    "whistle": ["tttttttt", "taattaat", "tttttttt", "tttttttt", "tttttatt"],  # eyes shut, tiny o
    "read1":   ["tttttttt", "tttttttt", "aattaatt", "tttttttt", "tttaattt"],  # eyes down, left
    "read2":   ["tttttttt", "tttttttt", "ttaattaa", "tttttttt", "tttaattt"],  # eyes down, right
    "lookL":   ["tttttttt", "aattaatt", "aattaatt", "tttttttt", "tttaattt"],  # idle glance
    "lookR":   ["tttttttt", "ttaattaa", "ttaattaa", "tttttttt", "tttaattt"],
    "huff":    ["atttttta", "taattaat", "ttattatt", "tttttttt", "ttaaaatt"],  # brows down, glare
}

# Thinking: each eye is a 3x3 ring with a two-pixel "snake" going round it one
# pixel at a time (8 stops), while the mouth fills up like a loading bar.
RING = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (1, 0)]


def _loading(pos, fill):
    rows = [list("tttttttt") for _ in range(5)]
    for x in (0, 5):
        for back, ch in ((1, "b"), (0, "a")):  # dim tail, bright head
            r, c = RING[(pos - back) % 8]
            rows[r][x + c] = ch
    for d in range(fill):
        rows[4][2 + d] = "a"
    return ["".join(r) for r in rows]


LOAD_STEPS, LOAD_FILL = 8, 4
for _pos in range(LOAD_STEPS):
    for _fill in range(1, LOAD_FILL + 1):
        FACES[f"load{_pos}{_fill}"] = _loading(_pos, _fill)

# The antenna bulb / feather tip shows the mood at a glance.
BULB = {"idle": "y", "think": "a", "work": "o", "ask": "r", "off": "m", "happy": "l", "oops": "r",
        "love": "r", "sass": "o", "sleep": "m", "wait": "y"}
PLUME_TIP = {**BULB, "idle": "w"}

# Arms, as (x, y, colour) for the arm on the left of the picture; the right
# arm is the mirror image. Arms are two pixels thick (like Quill's legs), so
# each step below is a pair: `_two(x, y)` fills (x - 1, y) and (x, y).
# Shoulders sit at x 3-4 and 13-14, row 13.
def _two(x, y, c="m"):
    return [(x - 1, y, c), (x, y, c)]


def _arm(*steps, hand):
    """Two-pixel arm: `steps` are (x, y) for the outer edge's partner pixel, `hand` the last pair."""
    return [p for x, y in steps for p in _two(x, y)] + _two(*hand, "s")


ARMS = {
    "down":  _arm((4, 13), (4, 14), (4, 15), (4, 16), hand=(4, 17)),
    "hip":   _arm((4, 13), (3, 14), (3, 15), hand=(5, 16)),
    "up":    _arm((4, 13), (3, 12), (3, 11), (3, 10), (3, 9), hand=(3, 8)),
    "wave1": _arm((4, 13), (3, 12), (3, 11), (3, 10), hand=(3, 9)),
    "wave2": _arm((4, 13), (3, 12), (2, 11), (1, 10), hand=(1, 9)),
    "shrug": _arm((4, 13), (3, 14), (2, 14), (2, 13), hand=(1, 12)),
    "type1": _arm((4, 13), (4, 14), (4, 15), hand=(5, 16)),
    "type2": _arm((4, 13), (4, 14), hand=(5, 15)),
    # reading: one hand cups the book's spine from below, the other rests on the
    # outer edge of the far page, and lifts its corner to turn it
    "spine": _arm((4, 13), (4, 14), (4, 15), (4, 16), (5, 17), (7, 18), hand=(9, 18)),
    "page":  _arm((4, 13), (3, 14), (3, 15), hand=(5, 15)),
    "turn":  _arm((4, 13), (3, 14), (3, 15), hand=(5, 14)),
    # hand on the chin: down, then the forearm comes back up across the body
    "chin":  _arm((4, 13), (4, 14), (5, 15), (6, 15), (7, 14), (7, 13), hand=(8, 12)),
    # hands clasped in front: the forearms run two rows tall to meet in the middle
    "clasp": _arm((4, 13), (4, 14), (5, 15), (6, 15), (6, 16), (7, 16), (8, 16), (7, 15),
                  hand=(8, 15)),
}
# Fingertips: one white pixel past the hand, pointing where the hand points, so
# hands read as hands against the grey head and the dark shirt (left-of-picture
# coordinates, mirrored with the arm).
FINGERS = {
    "chin":  [(8, 11, "w")],           # curled up onto the chin
    "hip":   [(6, 16, "w")],           # resting along the hip
    "wave1": [(2, 8, "w")],
    "wave2": [(0, 8, "w")],
    "up":    [(2, 7, "w")],
    "shrug": [(0, 11, "w")],           # palm up
}
# Crossed arms aren't a mirror pair: one forearm lies over the other.
CROSS = ([p for y in (13, 14, 15) for p in _two(4, y)]               # left upper arm
         + [(x, 15, "m") for x in range(5, 13)] + [(13, 15, "s")]     # its forearm, underneath
         + [p for y in (13, 14, 15, 16) for p in _two(14, y)]         # right upper arm
         + [(x, 16, "m") for x in range(5, 13)] + _two(5, 16, "s"))   # its forearm, on top
# A half-open book, held in a shallow V: teal cover edges outside (aurora maps
# blue to her skirt's purple, teal stays clear in both themes), cream pages
# inside (so the grey hands stand out), dipping to the spine at the bottom.
# Only the cover tips reach the top row, so the pages stay clear of her pearls.
# 8 x 4, stamped at (5, 14).
BOOK = [["g......g", "gwy..ywg", ".gwyywg.", "..gggg.."],
        ["g.......", "gwy..yw.", ".gwyywg.", "..gggg.."]]  # turning: the far corner lifts
TURN_PAGE = [(11, 14, "w"), (12, 13, "w"), (12, 14, "g")]  # the lifted corner

# Legs: the leg on the left of the picture, as (x, y, colour); mirrored for the other.
# Both are two pixels thick with a three-pixel foot, so they match the arms.
LEGS = {
    "quill": {"leg": [(x, LEGS_Y + i, "m") for i in range(3) for x in (6, 7)],
              "foot": [(5, FEET_Y, "d"), (6, FEET_Y, "d"), (7, FEET_Y, "d")]},
    "plume": {"leg": [(x, LEGS_Y + i, "m") for i in range(3) for x in (6, 7)],
              "foot": [(5, FEET_Y, "p"), (6, FEET_Y, "p"), (7, FEET_Y, "p")]},
}

NOTE = [".yy", ".y.", "yy.", "yy."]
HEART = ["r.r", "rrr", ".r."]
ZED = ["ssss", "..s.", ".s..", "ssss"]


def _mirror(pixels):
    return [(W - 1 - x, y, c) for x, y, c in pixels]


def _put(g, pixels):
    for x, y, c in pixels:
        if 0 <= x < W and 0 <= y < H:
            g[y][x] = c


def _stamp(g, art, x, y):
    for dy, row in enumerate(art):
        _put(g, [(x + dx, y + dy, c) for dx, c in enumerate(row) if c != "."])


def _shift(pixels, dx=0, dy=0, drop_below=None):
    return [(x + dx, y + dy, c) for x, y, c in pixels if drop_below is None or y < drop_below]


def pose_for(who, face):
    """(left arm, right arm, legs, extra) for a face. Arms/legs may end in '*' = animated."""
    if face.startswith("load") or face.startswith("think"):
        return "down", "chin", "stand", None
    if face.startswith("read"):
        return "spine", "page*", "stand", "book"
    return {
        "happy": ("down", "wave*", "stand", None),
        "wink": ("down", "wave*", "stand", None),
        "ask": ("down", "up", "stand", None),
        "oops": ("shrug", "shrug", "stand", None),
        "surprised": ("up", "up", "stand", None),
        "workL": ("type1", "type2", "stand", None),
        "workR": ("type2", "type1", "stand", None),
        "love": ("clasp", "clasp", "stand", "hearts"),
        "proud": ("hip", "hip", "stand", None),
        "huff": ("hip", "hip", "tap*", None),
        "sass": (("cross", "cross", "pop", None) if who == "plume"
                 else ("hip", "hip", "tap*", None)),
        "whistle": ("down", "down", "tap*", "notes"),
        "sleepy": ("down", "down", "stand", "zzz"),
    }.get(face, ("down", "down", "stand", None))


def _legs(who, kind, tick):
    leg, foot = LEGS[who]["leg"], LEGS[who]["foot"]
    left = leg + foot
    right = _mirror(leg + foot)
    if kind == "tap*" and (tick // 2) % 2:
        toe = max(_mirror(foot))                         # the outermost foot pixel
        right = [p for p in right if p != toe] + [(toe[0], toe[1] - 1, toe[2])]
    elif kind == "pop":  # hip popped left: weight on the left leg, the right knee bent out, foot up
        x, c = W - 1 - max(p[0] for p in leg), foot[0][2]   # inner edge of the right leg
        left = _shift(leg + foot, -1)
        right = ([(x - 1, LEGS_Y, "m"), (x, LEGS_Y, "m"), (x, LEGS_Y + 1, "m"), (x + 1, LEGS_Y + 1, "m")]
                 + [(x + d, LEGS_Y + 2, c) for d in range(3)])
    return left + right


def _face(who, face):
    lines = [list(l) for l in FACES[face]]
    if who != "plume":
        return [["a" if c == "M" else c for c in l] for l in lines]
    if "a" not in lines[0]:
        lines[0][1] = lines[0][6] = "k"                  # lashes, unless the eyes moved up there
    lines = [["r" if c == "M" or (i >= 3 and c == "a") else c for c in l]
             for i, l in enumerate(lines)]              # her mouth is lipstick red
    for col, near in ((0, (0, 1)), (7, (6, 7))):         # blush, only clear of her mouth
        if lines[3][col] == "t" and not any(lines[r][c] == "r" for r in (3, 4) for c in near):
            lines[3][col] = "h"
    return lines


def sprite(who="quill", face="idle", bulb="idle", tick=0):
    """One frame of Quill or Plume: a list of H strings, W pixels each."""
    who = "plume" if who == "plume" else "quill"
    g = [["."] * W for _ in range(H)]
    if who == "quill":
        _stamp(g, [BULB.get(bulb, "y") * 2, "mm"], 8, HEAD_Y - 2)
    else:
        tip = PLUME_TIP.get(bulb, "w")
        _stamp(g, [".." + tip * 3, ".wsww", "wsw..", "w...."], 8, 0)
    _stamp(g, HEAD, HEAD_X, HEAD_Y)
    _stamp(g, ["".join(l) for l in _face(who, face)], FACE_X, FACE_Y)
    _stamp(g, ["mm"], 8, NECK_Y)
    x, torso = TORSO[who]
    _stamp(g, torso, x, TORSO_Y)
    if who == "plume":
        _stamp(g, SKIRT, 4, TORSO_Y + len(torso))

    left, right, legs, extra = pose_for(who, face)
    turning = (tick // 12) % 4 == 3
    if extra == "book":
        _stamp(g, BOOK[turning], 5, 14)
        if turning:
            _put(g, TURN_PAGE)
    if left == "cross":
        _put(g, CROSS)
    else:
        wave = "wave1" if (tick // 3) % 2 else "wave2"
        left = wave if left == "wave*" else left
        if right == "page*":
            right = "turn" if turning else "page"
        right = wave if right == "wave*" else right
        _put(g, ARMS[left] + FINGERS.get(left, []))
        _put(g, _mirror(ARMS[right] + FINGERS.get(right, [])))

    if extra in ("notes", "hearts", "zzz"):
        art = {"notes": NOTE, "hearts": HEART, "zzz": ZED}[extra]
        for k in range(2):  # two of them, rising beside the head and fading out at the top
            phase = (tick // 2 + 5 * k) % 10
            _stamp(g, art, 14 + (phase // 3) % 2, HEAD_Y + 6 - phase)
    if legs == "pop":  # the hip pop leans everything above the legs one pixel over
        for y in range(LEGS_Y):
            g[y] = g[y][1:] + ["."]
    _put(g, _legs(who, legs, tick))
    return ["".join(r) for r in g]


def fit_scale(width, height, keep=54, share=0.5):
    """The biggest whole-pixel size that fits: at most `share` of the `width` while leaving
    `keep` columns for the chat bubble, and no taller than `height` text rows (two pixel
    rows per text row)."""
    by_width = min(int(width * share), width - keep) // W
    by_height = (2 * height) // H
    return max(1, min(by_width, by_height))


def size_at(scale):
    """(columns, rows) a frame takes on screen at this scale."""
    return W * scale, (H * scale + 1) // 2


def check(sprite):
    widths = {len(r) for r in sprite}
    assert len(widths) == 1, f"ragged rows: {widths}"
    bad = {ch for r in sprite for ch in r if ch != "." and ch not in PALETTE}
    assert not bad, f"unknown colours: {bad}"


CHARACTERS = ("quill", "plume")
