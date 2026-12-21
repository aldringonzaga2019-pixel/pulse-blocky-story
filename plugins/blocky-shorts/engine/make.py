"""BLOCKY SHORTS MAKER - part of the free Pulse Rewrite blocky-shorts plugin (do not sell).

One run turns short.json into a finished vertical Short with voice, captions and sound effects:
    blender -b --factory-startup --python make.py -- <short folder> [--preview] [--still]
  --preview  half size (540 x 960), fewer render samples: fast check
  --still    no video: one picture from 70% into every shot, side by side in sheet.png (the contact sheet)

The short folder holds:
  short.json   the story: see SHORT FORMAT below
  voice/       optional: 01.wav (or .mp3), 02.wav ... one file per line. Without it a line lasts its words at 160 a minute.
  cast.json    optional: your own cast (see skills/cast). Without it the default cast is used.
It writes: kit.blend (built once, reused), sfx/, timing.json, short.blend, short.mp4 (or preview.mp4 / sheet.png).

SHORT FORMAT (short.json)
{
  "title": "...",
  "lines": [
    {"text": "In this town, nobody is allowed to sneeze.",       <- what the voice says (also the caption)
     "place": "TOWN SQUARE",                                      <- TOWN SQUARE, BRICK STREET, GLASS TOWER, FISH MARKET, CELLAR, ALLEY, HOME
     "who": [{"name": "Hero", "spot": "centre", "facing": 0},    <- spot names: see SPOTS; facing in degrees, 0 = towards the camera
             {"name": "Kael", "spot": "right", "facing": -30}],
     "face": {"Hero": "shocked"},                                 <- calm happy sad shocked angry thinking
     "do": [{"who": "Kael", "move": "point_at", "target": "Hero"}],   <- MOVES below; "from"/"to" (0..1) = part of the line
     "shot": "TWO SHOT", "camera": "SLOW PUSH IN",               <- shot and camera names of the kit
     "holds": {"Hero": "ball"},                                   <- optional: a person holds a ball, controller, phone or cup in this line
     "sfx": "whoosh"}                                             <- whoosh swish pop thud boing ding sting tick crash gasp
  ]
}
MOVES: walk_to / run_to (to: a spot name or [x, y] in metres from the spot of the line), jump, raise_arms, point_at
(target: a name), wave, fall_over, get_up, sit_down (seat: height in metres), stand_up, hum, talk, turn_head (angle),
face_to (target: a name), pick_up, push (to). The hero is the narrator: its mouth moves with every line.
"""
import bpy
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 24
WPM = 160
GAP = 0.12                      # seconds of air after every line
MIN_FRAMES = 18
CUT_AFTER = 2.6               # seconds: a longer line is cut into two shots

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
FOLDER = os.path.abspath(args[0]) if args else os.getcwd()
PREVIEW = "--preview" in args
STILL = "--still" in args

ns = {}
exec(open(os.path.join(HERE, "kit.py"), encoding="utf-8").read(), ns)
ns["CAST_FILE"] = os.path.join(FOLDER, "cast.json")
sys.path.insert(0, HERE)
import sfx  # noqa: E402

_story_path = os.path.join(FOLDER, "short.json")
if os.path.exists(_story_path):
    story = json.load(open(_story_path, encoding="utf-8"))
elif "--list" in args:
    story = {"lines": []}
else:
    print("[blocky-shorts] No short.json in %s" % FOLDER)
    sys.exit(2)
if isinstance(story, list):                     # a bare list of lines is fine too
    story = {"lines": story}
if not isinstance(story, dict) or not isinstance(story.get("lines"), list) or (not story["lines"] and "--list" not in args):
    print('[blocky-shorts] short.json must be {"title": "...", "lines": [ {...}, {...} ]}')
    sys.exit(2)
lines = story["lines"]


def log(*a):
    print("[blocky-shorts]", *a, flush=True)


# ---------------------------------------------------------------- 1. the kit (built once)
kit_blend = os.path.join(FOLDER, "kit.blend")
if os.path.exists(kit_blend):
    bpy.ops.wm.open_mainfile(filepath=kit_blend)
    log("kit loaded")
else:
    log("building the kit once (a few minutes)...")
    ns["build_series"]()
    bpy.ops.wm.save_as_mainfile(filepath=kit_blend)
    log("kit saved", kit_blend)
S = ns["load_series"]()
scene = bpy.context.scene
scene.name = "SHOT"
CAST = S["cast"]
HERO = S["hero"]


def char(name):
    if str(name).lower() in ("hero", "the hero", "narrator"):   # "Hero" always means the story's hero
        return HERO
    if name in CAST:
        return CAST[name]
    for k, v in CAST.items():
        if k.lower() == str(name).lower():
            return v
    raise KeyError("No one called %r. The cast is: %s" % (name, ", ".join(CAST)))


# ---------------------------------------------------------------- 1b. check short.json before any work
MOVES = {"walk_in", "run_in", "walk_out", "run_out", "walk_to", "run_to", "jump", "raise_arms", "point_at", "wave", "fall_over", "get_up", "sit_down",
         "stand_up", "hum", "talk", "turn_head", "face_to", "pick_up", "push"}
SPOTS = {}
for o in bpy.data.objects:
    if o.get("kit_spot") is not None:
        SPOTS.setdefault(str(o.get("kit_place", "")).upper(), set()).add(str(o["kit_spot"]).lower())
if "--list" in args:                       # what short.json may use, read from the kit itself
    print("\n[blocky-shorts] WHAT YOU CAN USE")
    print("CAST: " + ", ".join(CAST) + "   (the hero, %s, tells the story)" % HERO.get("kit_char", HERO.name))
    for p in sorted(SPOTS):
        print("PLACE %s: spots %s" % (p, ", ".join(sorted(SPOTS[p]))))
    print("FACES: " + ", ".join(ns["FACES"]))
    print("MOVES: " + ", ".join(sorted(MOVES)))
    print("SHOTS: " + ", ".join(ns["SHOTS"]))
    print("HOLDS (a line key, one per person): " + ", ".join(ns["PROP_KINDS"]))
    print("CAMERAS: " + ", ".join(ns["CAMERAS"]))
    print("SOUNDS: " + ", ".join(sfx.SOUNDS))
    sys.exit(0)
problems = []


def need(ok, msg):
    if not ok:
        problems.append(msg)


def known(name):
    if str(name).lower() in ("hero", "the hero", "narrator"):
        return True
    return any(k.lower() == str(name).lower() for k in CAST)


for i, ln in enumerate(lines):
    n = "line %d" % (i + 1)
    need(str(ln.get("text", "")).strip() != "", n + ": no text")
    place = str(ln.get("place", "TOWN SQUARE")).upper()
    need(place in SPOTS, "%s: no place %r. Places: %s" % (n, ln.get("place"), ", ".join(sorted(SPOTS))))
    for w in ln.get("who", []):
        need(known(w.get("name")), "%s: no one called %r. Cast: %s" % (n, w.get("name"), ", ".join(CAST)))
        sp = str(w.get("spot", "centre")).lower()
        if place in SPOTS:
            need(sp in SPOTS[place], "%s: no spot %r in %s. Spots: %s" % (n, sp, place, ", ".join(sorted(SPOTS[place]))))
    for name, face in (ln.get("face") or {}).items():
        need(known(name), "%s: face for unknown %r" % (n, name))
        need(face in ns["FACES"], "%s: no face %r. Faces: %s" % (n, face, ", ".join(ns["FACES"])))
    for mv in ln.get("do", []):
        need(known(mv.get("who")), "%s: move for unknown %r" % (n, mv.get("who")))
        need(mv.get("move") in MOVES, "%s: no move %r. Moves: %s" % (n, mv.get("move"), ", ".join(sorted(MOVES))))
        if mv.get("target"):
            need(known(mv["target"]), "%s: target %r is not in the cast" % (n, mv["target"]))
        to = mv.get("to")
        if isinstance(to, str) and place in SPOTS:
            need(to.lower() in SPOTS[place], "%s: walk target %r is not a spot in %s" % (n, to, place))
    for hn, hk in (ln.get("holds") or {}).items():
        need(known(hn), "%s: holds for unknown %r" % (n, hn))
        need(hk in (None, "") or hk in ns["PROP_KINDS"], "%s: no prop %r. Props: %s" % (n, hk, ", ".join(ns["PROP_KINDS"])))
    need(ln.get("shot") in (None,) + ns["SHOTS"], "%s: no shot %r. Shots: %s" % (n, ln.get("shot"), ", ".join(ns["SHOTS"])))
    need(ln.get("camera") in (None,) + ns["CAMERAS"], "%s: no camera %r. Cameras: %s" % (n, ln.get("camera"), ", ".join(ns["CAMERAS"])))
    need(ln.get("sfx") in (None, "") or ln["sfx"] in sfx.SOUNDS, "%s: no sound %r. Sounds: %s" % (n, ln.get("sfx"), ", ".join(sfx.SOUNDS)))
if problems:
    print("\n[blocky-shorts] short.json has %d problem(s), nothing was made:" % len(problems))
    for p in problems:
        print("  - " + p)
    sys.exit(2)
log("short.json OK: %d lines" % len(lines))

# ---------------------------------------------------------------- 2. timing (from the voice files, or 160 words a minute)
edit = bpy.data.scenes.new("EDIT")
ed = edit.sequence_editor_create()
try:  # captions must come out pure white (the default AgX turns white into grey 209)
    edit.view_settings.view_transform = "Standard"
except TypeError:
    pass
voice_dir = os.path.join(FOLDER, "voice")


def voice_file(i):
    for ext in (".wav", ".mp3", ".m4a", ".ogg", ".flac"):
        p = os.path.join(voice_dir, "%02d%s" % (i + 1, ext))
        if os.path.exists(p):
            return p
    return None


timing, f = [], 1
for i, ln in enumerate(lines):
    vf = voice_file(i)
    if vf:
        tmp = ed.strips.new_sound("measure", vf, 1, 1)
        secs = tmp.frame_final_duration / (edit.render.fps / (edit.render.fps_base or 1.0))
        ed.strips.remove(tmp)
    else:
        secs = len(ln["text"].split()) / WPM * 60.0
    n = max(MIN_FRAMES, int(round((secs + GAP) * FPS)))
    timing.append({"line": i + 1, "first": f, "last": f + n - 1, "voice": vf, "text": ln["text"]})
    f += n
LAST = f - 1
json.dump({"fps": FPS, "last_frame": LAST, "lines": timing}, open(os.path.join(FOLDER, "timing.json"), "w"), indent=1)
log("timing: %d lines, %.1f s" % (len(lines), LAST / FPS))

# ---------------------------------------------------------------- 3. the shots
scene.frame_start, scene.frame_end = 1, LAST
scene.timeline_markers.clear()
for o in [o for o in bpy.data.objects if o.type == "CAMERA"]:
    bpy.data.objects.remove(o)
ns["hide_place_signs"](True)
cast_home = {name: tuple(ch.location) for name, ch in CAST.items()}


def spot_xy(place, spot):
    p = ns["spot_point"](place, spot)
    return (p[0], p[1])


def resolve_to(place, base, to):
    if isinstance(to, str):
        return spot_xy(place, to)
    return (base[0] + float(to[0]), base[1] + float(to[1]))


def screen_tag(cam, words, f0, f1, v=-0.55, letter=1.0 / 15.0, depth=0.3):
    """Big words floating in the picture: they ride with the shot's camera, centred, under the caption (faces sit above)."""
    from mathutils import Vector
    w = depth * cam.data.sensor_width / cam.data.lens
    h = w * scene.render.resolution_y / scene.render.resolution_x
    t = ns["tag"](words, loc=(0, 0, 0), size=h * letter / 0.72)
    bpy.context.view_layer.update()
    xs = [(t.matrix_world @ Vector(c)).x for c in t.bound_box]
    if max(xs) - min(xs) > w * 0.9:
        t.scale = [w * 0.9 / (max(xs) - min(xs))] * 3
    t.parent = cam
    t.matrix_parent_inverse.identity()
    t.location = (0.0, v * h / 2.0, -depth)
    t.rotation_euler = (math.radians(-90), 0.0, 0.0)
    ns["show"](t, f0, f1)
    return t


def lead_target(ch):
    """After walking in, look at the first other person of the line (or the camera side)."""
    for o in _present_now:
        if o is not ch:
            q = where[o.name]                          # where they stand in THIS line (not where they are now)
            return (q[0], q[1], 0.0)
    q = where[ch.name]
    return (q[0], q[1] - 3.0, 0.0)


_present_now = []
_holds_now = {}


def holding(ch):
    """True when this person holds a prop in the line being built (their arms then stay on it while they walk)."""
    return bool(_holds_now.get(ch.name))


recent_shots = []        # the shots built so far: "wide" (the whole body) or "near" (hips up or closer)
WIDE_SHOTS = ("PLACE WIDE", "WIDE FROM ABOVE", "BEHIND THE HERO")


def wide_due():
    """The reference Shorts show the whole body in about one shot in three: never three near shots in a row."""
    return len(recent_shots) >= 2 and recent_shots[-2:] == ["near", "near"]
MOVE_SIMPLE = {"jump", "raise_arms", "wave", "fall_over", "get_up", "stand_up", "hum", "talk"}
for i, (ln, tm) in enumerate(zip(lines, timing)):
    a, b = tm["first"], tm["last"]
    place = ln.get("place", "TOWN SQUARE")
    who = ln.get("who") or [{"name": HERO["kit_char"], "spot": "centre"}]
    present, where, facings = [], {}, {}
    _holds_now.clear()
    for hn, hk in (ln.get("holds") or {}).items():
        if hk:
            _holds_now[char(hn).name] = hk
    # One person stands on their spot. A group stands together on the first person's spot,
    # about 1 m apart in a row (the kit's spots are metres apart, so two named spots
    # would make a TWO SHOT of two tiny people). "offset" still nudges anyone.
    base_spot = who[0].get("spot") or "centre"
    ROW_GAP = 1.0                                      # side by side, like the channels in this style
    for k, w in enumerate(who):
        ch = char(w["name"])
        off = tuple(w.get("offset", (0.0, 0.0)))
        if len(who) > 1:
            off = (off[0] + (k - (len(who) - 1) / 2.0) * ROW_GAP, off[1])
        facing = float(w.get("facing", 0))
        if len(who) > 1 and abs(facing) > 45.0:        # people in a group turn to each other three-quarters, so the camera
            facing = math.copysign(45.0, facing)       # in front still sees both faces (a full side turn reads as a back)
        where[ch.name] = ns["put"](ch, place, base_spot, frame=a, offset=off, facing=facing)
        facings[ch.name] = facing
        present.append(ch)
    group_base = spot_xy(place, base_spot)
    _present_now[:] = present
    for name, ch in CAST.items():                      # everyone else waits in the cast corner (off camera)
        if ch not in present:
            for k2, v in enumerate(cast_home[name]):
                if a > 1:
                    ns["_hold"](ch, "location", k2, a - 1, interp="CONSTANT")
                ns["_setk"](ch, "location", k2, v, a, interp="CONSTANT")
    for name, face in (ln.get("face") or {}).items():
        ns["set_face"](char(name), face, frame=a)
    busy = set()
    settle = a                                  # the frame where everyone who walks or runs in has arrived and turned
    for mv in ln.get("do", []):
        ch = char(mv["who"])
        busy.add(ch.name)
        length = b - a
        m0 = a + int(length * float(mv.get("from", 0.0)))
        m1 = a + int(length * float(mv.get("to_t", mv.get("until", 1.0))))
        m1 = max(m0 + 8, min(b, m1))
        kind = mv["move"]
        here = tuple(where[ch.name])[:2] if ch.name in where else tuple(ch.location)[:2]
        if kind in ("walk_in", "run_in", "walk_out", "run_out"):
            # in: starts 3.5 m off to one side and comes to their place in the row; out: leaves to that side.
            # Default side = the outer end of the row they stand at, so nobody walks through anyone.
            slot_x = here[0] - group_base[0]
            side = mv.get("side") or ("left" if slot_x < -0.01 else "right" if slot_x > 0.01 else "right")
            vec = {"left": (-3.5, 0.0), "right": (3.5, 0.0), "back": (0.0, 3.5)}[side]
            far = (here[0] + vec[0], here[1] + vec[1])
            travel = ns["run_to" if kind.startswith("run") else "walk_to"]
            if kind.endswith("_in"):
                for k2, v in enumerate(far):
                    if a > 1:
                        ns["_hold"](ch, "location", k2, a - 1, interp="CONSTANT")
                    ns["_setk"](ch, "location", k2, v, a, interp="CONSTANT")
                travel(ch, m0, m1, here, arms=not holding(ch))
                # after arriving, turn back to their set facing (a full turn to the other person reads as a back)
                ns["_from_to"](ch, "rotation_euler", 2, m1, min(b, m1 + 8), math.radians(facings.get(ch.name, 0.0)))
                settle = max(settle, min(b, m1 + 10))
            else:
                travel(ch, m0, m1, far, arms=not holding(ch))
        elif kind in ("walk_to", "run_to"):
            to = mv.get("to", (0.0, -1.5))
            if len(who) > 1 and to in ("left", "right"):     # inside a group, left/right = the ends of the row
                to_xy = (group_base[0] + (-1 if to == "left" else 1) * ROW_GAP * (len(who) + 1) / 2.0, group_base[1])
            else:
                to_xy = resolve_to(place, here, to)
            # never walk into someone: stop 1 m short of anyone else in the shot on the way
            dx, dy = to_xy[0] - here[0], to_xy[1] - here[1]
            dist = math.hypot(dx, dy)
            if dist > 1e-3:
                ux, uy = dx / dist, dy / dist
                for other in present:
                    if other is ch:
                        continue
                    op = where.get(other.name, other.location)
                    ox, oy = op[0] - here[0], op[1] - here[1]
                    along = ox * ux + oy * uy
                    side = abs(-ox * uy + oy * ux)
                    if 0 < along < dist + 1.0 and side < 1.0:
                        dist = max(0.0, min(dist, along - 1.0))
                to_xy = (here[0] + ux * dist, here[1] + uy * dist)
            if dist > 0.05:
                ns[kind](ch, m0, m1, to_xy, arms=not holding(ch))
        elif kind in MOVE_SIMPLE:
            ns[kind](ch, m0, m1 if kind not in ("jump",) else min(m1, m0 + 16))
        elif kind == "point_at":
            ns["point_at"](ch, m0, m1, target=char(mv["target"]) if mv.get("target") else None)
        elif kind == "face_to":
            ns["face_to"](ch, m0, min(m1, m0 + 10), char(mv["target"]))
        elif kind == "turn_head":
            ns["turn_head"](ch, m0, min(m1, m0 + 10), angle=float(mv.get("angle", 45)))
        elif kind == "sit_down":
            ns["sit_down"](ch, m0, min(m1, m0 + 14), seat=float(mv.get("seat", 0.26)))
        elif kind in ("pick_up", "push"):
            ns[kind](ch, m0, m1)
        else:
            raise ValueError("Unknown move %r in line %d" % (kind, i + 1))
    for ch in present:                                  # nobody is ever frozen
        if ch.name not in busy:
            ns["idle"](ch, a, b)
    if HERO in present:
        ns["narrate"](HERO, a + 2, b - 2)
    for pname, kind in (ln.get("holds") or {}).items():        # a person holds a small prop for this line
        if kind:
            thing = ns["story_prop"](kind, HERO.users_collection[0], name="%s.%d" % (pname, i + 1))
            ns["hold_prop"](char(pname), thing, a, b)
    lead = present[0]
    shot = ln.get("shot") or ("TWO SHOT" if len(present) > 1 else "HERO MEDIUM")
    if shot == "HERO MEDIUM" and not ln.get("keep_shot") and wide_due():
        shot = "PLACE WIDE"
        log("line %d: HERO MEDIUM became PLACE WIDE (two near shots just before; \"keep_shot\": true stops this)" % (i + 1))
    cam = ln.get("camera") or "SLOW PUSH IN"
    whos = present[:3] if shot in ("TWO SHOT", "PLACE WIDE") else None
    around = ln.get("around", 0 if len(present) > 1 else None)
    # The channels in this style cut about every 1.5 s, so a line longer than CUT_AFTER seconds gets a second
    # shot halfway: the hero's (or the first person's) face or body, whichever the first shot was not.
    split = (b - a + 1) / FPS > CUT_AFTER and not ln.get("one_shot")
    end1 = (a + b) // 2 if split else b
    if split and settle > end1:                 # keep the first shot until the arrival has landed
        end1 = settle
        if b - end1 < 18:                       # too little left for a second shot
            split, end1 = False, b
    c = ns["add_camera"](shot, cam, lead, a, end1, who=whos, around=around, name="SHOT %02d" % (i + 1))
    recent_shots.append("wide" if shot in WIDE_SHOTS else "near")
    # "tag" (floating words) is accepted in old files but not drawn: the reference Shorts show only the caption
    if split:
        who2 = HERO if HERO in present else lead
        # close, then wide, then close: the second shot shows the whole place after a close one, and the hero
        # close after a wide or group one (the channels in this style mix about one wide shot in three)
        shot2 = ln.get("shot2") or ("PLACE WIDE" if shot in ("HERO MEDIUM", "FACE CLOSE", "THING CLOSE") or wide_due() else "HERO MEDIUM")
        recent_shots.append("wide" if shot2 in WIDE_SHOTS else "near")
        ns["add_camera"](shot2, ln.get("camera2", "SLOW PUSH IN"), who2, end1 + 1, b,
                         who=present[:3] if shot2 == "PLACE WIDE" else None, name="SHOT %02db" % (i + 1))
    log("shot %d/%d built (%s%s, %s)" % (i + 1, len(lines), shot, (" + " + shot2) if split else "", place))

# ---------------------------------------------------------------- 4. sound, voice and captions (in the EDIT scene)
sounds = sfx.make_all(os.path.join(FOLDER, "sfx"))
edit.render.resolution_x, edit.render.resolution_y = (540, 960) if PREVIEW else (1080, 1920)
edit.render.resolution_percentage = 100
edit.render.fps = FPS
edit.frame_start, edit.frame_end = 1, LAST
base = ed.strips.new_scene("picture", scene, 1, 1)
base.scene_camera = None
font_path = None
for cand in (r"C:\Windows\Fonts\ARLRDBD.TTF", "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf",  # rounded, like the channels
             r"C:\Windows\Fonts\arialbd.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
    if os.path.exists(cand):
        font_path = cand
        break
font = bpy.data.fonts.load(font_path) if font_path else None
for i, (ln, tm) in enumerate(zip(lines, timing)):
    a, b = tm["first"], tm["last"]
    if tm["voice"]:
        ed.strips.new_sound("voice %02d" % (i + 1), tm["voice"], 2, a)
    if ln.get("sfx") in sounds:
        sp = ed.strips.new_sound("sfx %02d %s" % (i + 1, ln["sfx"]), sounds[ln["sfx"]], 3, max(1, a - 2))
        sp.volume = 0.55
    # captions like the channels in this style: ONE word at a time, white, lowercase, thin black outline,
    # just under the middle of the picture (shouted words in capitals stay capitals)
    words = ln["text"].split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if True:
            chunks.append(" ".join(cur))
            cur = []
    if cur:
        chunks.append(" ".join(cur))
    speak_end = b - int(GAP * FPS)
    total = sum(len(c) + 2 for c in chunks)
    t = float(a)
    for j, chunk in enumerate(chunks):
        n = max(4, (speak_end - a) * (len(chunk) + 2) / total)
        s0, s1 = int(round(t)), int(round(t + n)) if j < len(chunks) - 1 else b + 1
        t += n
        st = ed.strips.new_effect("cap %02d.%02d" % (i + 1, j + 1), "TEXT", 4 + (j % 2), s0, length=max(1, s1 - s0))
        word = chunk.strip(".,;:?\"")
        st.text = word if (word.rstrip("!").isupper() and len(word) > 1) else word.lower()
        st.font_size = 72 if not PREVIEW else 36
        st.color = (1.0, 1.0, 1.0, 1.0)
        st.use_outline = True
        st.outline_color = (0, 0, 0, 1)
        st.outline_width = 0.1                             # thin: about 4 px at 1080 wide, as measured on the channels
        if hasattr(st, "use_shadow"):
            st.use_shadow = True
            st.shadow_color = (0, 0, 0, 0.45)
        st.use_bold = True
        st.location = (0.5, 0.42)
        st.anchor_x, st.anchor_y = "CENTER", "CENTER"
        st.alignment_x = "CENTER"
        st.wrap_width = 0.9
        if font:
            st.font = font

# ---------------------------------------------------------------- 5. render
r = scene.render
try:
    scene.eevee.taa_render_samples = 4 if PREVIEW else 16    # 8, 16 and 32 look the same at phone size; 16 = ~1.5 s a frame
except Exception:
    pass
r.resolution_x, r.resolution_y = edit.render.resolution_x, edit.render.resolution_y
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(FOLDER, "short.blend"))
if STILL:
    paths = []
    for tm in timing:
        mid = tm["first"] + int((tm["last"] - tm["first"]) * 0.7)   # 70% in: moves have mostly landed
        p = os.path.join(FOLDER, "_still_%02d.png" % tm["line"])
        ns["snap"](p, frame=mid, size=(270, 480))
        paths.append(p)
    ns["sheet"](paths, os.path.join(FOLDER, "sheet.png"), cols=6)
    for p in paths:
        os.remove(p)
    log("contact sheet", os.path.join(FOLDER, "sheet.png"))
else:
    er = edit.render
    if hasattr(er.image_settings, "media_type"):
        er.image_settings.media_type = "VIDEO"
    er.image_settings.file_format = "FFMPEG"
    er.ffmpeg.format = "MPEG4"
    er.ffmpeg.codec = "H264"
    er.ffmpeg.constant_rate_factor = "MEDIUM" if PREVIEW else "HIGH"
    er.ffmpeg.audio_codec = "AAC"
    er.ffmpeg.audio_bitrate = 192
    er.use_sequencer = True
    out = os.path.join(FOLDER, "preview.mp4" if PREVIEW else "short.mp4")
    er.filepath = out
    with bpy.context.temp_override(scene=edit):
        bpy.ops.render.render(animation=True, scene="EDIT")
    log("DONE", out, "%.1f s" % (LAST / FPS))
