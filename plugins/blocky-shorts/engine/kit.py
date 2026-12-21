"""
BLOCKY SHORTS KIT  -  part of the free Pulse Rewrite blocky-shorts plugin (free, do not sell)

HOW TO USE (a new chat reads this first)
  Run this file in Blender:  ns = {}; exec(open(path, encoding="utf-8").read(), ns)
  Running it only DEFINES functions. Nothing is built until you call one.
  New empty file  -> build_series()   builds everything again from nothing.
  File is built   -> load_series()    finds the characters and places again.
  Everything faces -Y. Cameras stand on the -Y side and look towards +Y.
  Frames are whole numbers at 24 a second. Colours are "#rrggbb" or a palette name.

FUNCTION LIST  (read the docstring of a function for all its options)
  helpers
    col(c)                             '#rrggbb', a PALETTE name or an (r,g,b) tuple in sRGB  ->  linear RGBA tuple
  STEP 1 - THE FILE
    clear_scene()                      Deletes every object and every collection
    set_sky(mode)                      Sky that is light at the horizon and deep at the top
    setup_file()                       Sets up the file: metric, 24 fps, 1080x1920, EEVEE, Standard look, soft shadows, sky, lights
    shade(c, f)                        A darker (f < 1) or lighter (f > 1) version of a colour, as '#rrggbb'
    mat(colour, emit, rough, alpha, metal)
                                       Get or make a material: colour, glow strength, roughness, see-through (alpha < 1)
  STEP 2 - ONE CHARACTER MAKER
    part(char, key)                    A named part of a character: body, head, arm.L, arm.R, leg.L, leg.R, hair, eye.L, eye.R, brow.L, ...
    make_character(name, skin, hair, hair_shape, top, bottom, top_style, bottom_style, size, item, shoes, trim, item_colour, loc, collection, hero, chest_print)
                                       Builds one box figure, about 1.3 m tall at size 1, hanging under ONE empty at its feet (returned)
    set_face(char, face, frame, mouth, until)
                                       Sets the face: calm, happy, sad, shocked, angry or thinking
  STEP 3 - MOVES   (every move: character, start frame, end frame, then extras)
    walk_to(char, f0, f1, point, arms) Walks to a point (x, y) between f0 and f1: turns to face it, swings arms and legs, lifts the body...
    run_to(char, f0, f1, point, arms)  Runs to a point (x, y): bigger, faster swings and a forward lean
    face_to(char, f0, f1, target)      Turns the whole character to look at a point or an object
    turn_head(char, f0, f1, angle, nod)
                                       Turns the head to `angle` degrees (+ = to its left, 0 = straight) and nods it `nod` degrees (+ = ...
    raise_arms(char, f0, f1, amount)   Raises both arms up over the head (amount 1) or part of the way (0.5 = straight forward)
    point_at(char, f0, f1, target, arm)
                                       Points one arm forward
    rest(char, f0, f1)                 Brings arms, legs, head and body softly back to standing straight
    sit_down(char, f0, f1, seat)       Sits down: legs go forward, hips go down to the seat height (0 = on the ground, 0.26 = a kit chair)
    stand_up(char, f0, f1)             Stands up again from sitting
    fall_over(char, f0, f1, back)      Falls flat: on its back (back=True) or on its face
    get_up(char, f0, f1)               Gets up again after fall_over
    jump(char, f0, f1, height)         Jumps on the spot: arms fly up, lands softly on the same ground
    let_go(char, thing, frame, at)     The character stops holding the thing on `frame`
    pick_up(char, f0, f1, thing)       Bends down and comes back up with both arms forward
    carry(char, f0, f1, thing)         Holds both arms forward from f0 to f1, as if carrying
    push(char, f0, f1, thing, to)      Leans forward with both arms out and walks to `to` (x, y)
    hum(char, f0, f1)                  Humming: the body sways a little from side to side and the head tips the other way
    wave(char, f0, f1, arm)            Lifts one arm out to the side and waves it, then lowers it again
    talk(char, f0, f1)                 A talking mouth from f0 to f1: it opens and closes every few frames, then goes back to what it was
    sing(char, f0, f1)                 A singing mouth from f0 to f1: wide open, pulsing, then back to what it was
    idle(char, f0, f1, blink_only)     Keeps a character alive from f0 to f1: it blinks, sways a little and moves its head
    spot_point(place, spot)            Where a spot is
    narrate(char, f0, f1)              The hero's mouth moves with the narration (about 4 changes a second)
    fresh_pose(char, frame)            The character stands straight again on that frame (a jump); put() calls it
    put(char, place, spot, frame, offset, facing)
                                       The character JUMPS to a spot on that frame (no sliding)
    show(thing, first, last)           The thing (and everything under it) is visible only from frame `first` to frame `last`
    snap(path, camera, frame, size)    Renders one still picture to `path` (PNG)
    sheet(paths, out_path, cols)       Puts small pictures (all the same size) side by side in one PNG, left to right, top to bottom
  STEP 4 - PLACE PIECES   (every piece: ONE object, origin on the ground, front faces -Y)
    brick_mat(colour, floor, brick)    A material with a drawn brick pattern (walls) or paving pattern (floor=True)
    ground(loc, size, colour, patches, seed, paved, collection, name)
                                       Flat ground with soft patches
    scatter(loc, size, kind, count, seed, keep_clear, collection)
                                       Small stones and / or grass tufts spread on the ground
    road(loc, length, width, rot, colour, lines, collection)
                                       A road along X (turn it with rot)
    house(loc, size, colour, roof, brick, door, windows, lit, sign_board, awning, rot, collection, name)
                                       A board house (brick=True: a brick house) with a roof, board lines, window frames and a door
    tall_block(loc, size, colour, rows, cols, glass, lit, brick, seed, rot, collection, name)
                                       A tall block with rows of windows
    cloud(loc, size, seed, colour, collection, name)
                                       A puffy cloud made of balls
    tree(loc, kind, height, seed, collection)
                                       A chunky tree, or kind="palm" for a palm
    crate(loc, size, colour, rot, collection, name)
                                       A wooden crate with planks and a frame
    barrel(loc, height, colour, collection, name)
                                       A barrel with two metal hoops
    market_stand(loc, colour, goods, width, rot, seed, collection, name)
                                       A market stand with a striped roof
    street_lamp(loc, height, lit, colour, rot, collection, name)
                                       A street lamp with a glowing lantern (lit=False: dark)
    fence(loc, length, height, colour, rot, collection, name)
                                       A picket fence along X (turn it with rot)
    pier(loc, length, width, stone, rot, collection, name)
                                       A pier that runs from loc towards +Y
    boat(loc, length, colour, rot, collection, name)
                                       A small rowing boat with benches (its long side along X)
    table(loc, size, colour, rot, collection, name)
                                       A table
    chair(loc, colour, rot, collection, name)
                                       A chair
    bed(loc, colour, rot, collection, name)
                                       A bed with a pillow and a blanket (its head towards +Y)
    shelf(loc, size, colour, books, seed, rot, collection, name)
                                       A shelf with books (books=False: empty boards)
    room(loc, size, wall, floor, stone, window, lid, collection, name)
                                       A room: three tall walls and a floor, open to the camera (-Y), no ceiling
    door(loc, size, colour, rot, collection, name)
                                       A door with a frame and a knob
    sign(words, loc, size, colour, text_colour, height, rot, posts, collection, name)
                                       A sign with words on it, spelled exactly as given
    screen(words, loc, size, width, colour, text_colour, stand, rot, collection, name)
                                       A screen with glowing words on it
    tag(words, loc, size, colour, text_colour, rot, collection, name)
                                       A floating tag with words on it (a rounded plate with a small point under it)
    crowd(loc, count, spread, seed, look_at, name, collection)
                                       4 to 8 full characters in random colours, standing around loc
    far_crowd(loc, count, spread, seed, collection, name)
                                       A far crowd: simple still people that all share ONE mesh (only their shirt colour differs)
    glow_mat(colour, strength, alpha)  A pure glow: the colour does not depend on the light, so it reads the same by day and by night
    rule_object(loc, char, length, colour, collection, name)
                                       THE RULE OBJECT: one glowing blue shadow, lying on the ground
    rule_pile(loc, count, length, colour, collection, name)
                                       A pile of THE RULE OBJECT: several glowing blue shadows fanned out on the ground
  STEP 5 - CAMERA
    look_check(cam, frame, nx, ny)     Looks through a camera with a grid of rays
    add_camera(shot, camera, spot, f0, f1, who, around, area, foreground, name)
                                       Adds the camera for ONE shot and makes the timeline switch to it at f0 (a marker bound to the cam...
    frame_check(cam, who, frame)       Numbers to check a framing without guessing: for each person the top, eyes and feet as a share of...
    spotlight(loc, target, height, beam, collection, name)
                                       A big spotlight on a tower
    water(loc, size, collection, name) Flat shiny water with a few light ripples
    bench(loc, colour, rot, collection, name)
                                       A park bench (seat 0.26 m high, faces -Y)
    bin_can(loc, colour, collection, name)
                                       A street bin with a lid
    plant_pot(loc, height, seed, collection, name)
                                       A pot with a leafy plant
    rug(loc, size, colour, collection, name)
                                       A flat rug with a border
    stairs(loc, steps, width, rot, colour, collection, name)
                                       Stairs that climb towards +Y (turn with rot), each step 0.25 m high
    hatch(loc, collection, name)       A wooden hatch in the ground with an iron ring
    spray_cans(loc, count, spread, colour, seed, fallen, collection, name)
                                       A group of spray cans (ONE object)
    can_shelf(loc, size, colour, seed, rot, collection, name)
                                       A shelf packed with spray cans
    computer(loc, words, rot, collection, name)
                                       A desk with a computer: a glowing screen (words optional), keyboard, tower and mouse
    chimney(loc, height, smoke, seed, collection, name)
                                       A striped factory chimney with a column of smoke
    glass_wall(loc, length, height, rot, collection, name)
                                       A wall of glass panes in a light frame, along X (turn with rot)
  STEP 6 - BUILD MY SERIES
    build_cast()                       Builds MY HERO and MY CAST, standing together in their own spot, away from the places
    build_town_square()                Place 1: the town square with a big spotlight
    build_brick_street()               Place 2: the brick street with street lamps, and a dark brick alley by the bakery
    build_glass_tower()                Place 3: Mayor Silas's high glass tower above factory smoke
    build_fish_market()                Place 4: the empty fish market by the wet stone pier, with the cellar room full of spray cans and a
    build_series()                     Builds EVERYTHING again from nothing: file setup, my hero + cast, and my four places 40 m apart
    load_series()                      Finds my characters and places again in a file that is already built (no rebuilding)
    count_things(place)                How many separate things a place holds (a whole character counts as one, spots and lights do not ...
    hide_place_signs(hidden, frame)    Hides (or shows again) the kit's own place signs
  STEP 7 - SHOW ME  /  STEP 8 - SAVE
    show_me(folder, other, place)      Renders the five STEP 7 test pictures (540 x 960) into `folder`
    clean_up()                         STEP 8: removes the test cameras, timeline markers and every key, puts the cast back in their own...
"""
import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix, Euler

KIT_VERSION = 1


# ----------------------------------------------------------------------------
# small helpers
# ----------------------------------------------------------------------------
PALETTE = {
    "white": "#e6e6e2", "black": "#1b1b1f", "grey": "#8d9299", "darkgrey": "#4a4e57",
    "red": "#e2423a", "orange": "#f28a2e", "yellow": "#f6c93b", "green": "#3fb85a",
    "teal": "#1fa7a0", "blue": "#2f6fe0", "darkblue": "#1e2f6b", "purple": "#8a4fd0",
    "pink": "#f08fb4", "brown": "#7a4a2b", "sand": "#d9c08f", "khaki": "#b9a26b",
    "cream": "#f3e7c9", "blonde": "#f0d268", "skin_warm": "#a5693f", "skin_light": "#f1c39b",
    "skin_tan": "#cf9765", "skin_dark": "#6e4428", "jeans": "#3f63a8", "glow_blue": "#35b8ff",
    "brick": "#b4553d", "darkbrick": "#5e2f27", "wood": "#b07a45", "darkwood": "#6e4a2a",
    "stone": "#9aa0a6", "wetstone": "#4c5560", "grass": "#63c35a", "water": "#2c8fd6",
    "glass": "#9fd8ee", "smoke": "#7d7f86", "paving": "#cdbfa6",
}


def col(c):
    """'#rrggbb', a PALETTE name or an (r,g,b) tuple in sRGB  ->  linear RGBA tuple."""
    if isinstance(c, str):
        c = PALETTE.get(c, c)
        h = c.lstrip("#")
        rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    else:
        rgb = list(c)[:3]
    lin = [(v / 12.92) if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return (lin[0], lin[1], lin[2], 1.0)


def _node(tree, type_name):
    """Find a node by TYPE (names change with the language of Blender)."""
    for n in tree.nodes:
        if n.type == type_name:
            return n
    return None


def _set_enum(owner, prop, wanted):
    """Set an enum to the first value of `wanted` that Blender accepts. Returns what it is now."""
    for w in wanted:
        try:
            setattr(owner, prop, w)
            if getattr(owner, prop) == w:
                return w
        except (TypeError, AttributeError):
            pass
    return getattr(owner, prop, None)


# ----------------------------------------------------------------------------
# STEP 1 - THE FILE
# ----------------------------------------------------------------------------
SKIES = {
    #        horizon     middle      top       sun colour  sun W  fill colour  fill W  sky strength
    "day":  ("#d6ecff", "#6db6f5", "#1d5ccc", "#fff1d6", 3.4, "#cfe3ff", 1.0, 1.0),
    "dusk": ("#ffb47c", "#c66d8c", "#2b2c70", "#ffb070", 2.4, "#b9a6ff", 1.0, 0.8),
    "night": ("#2a3b6b", "#131d44", "#060a1e", "#9db8ff", 1.1, "#7f93d9", 0.9, 0.7),
}


def clear_scene():
    """Deletes every object and every collection. Meshes, materials and worlds are left alone."""
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for c in list(bpy.data.collections):
        bpy.data.collections.remove(c)
    for m in list(bpy.context.scene.timeline_markers):
        bpy.context.scene.timeline_markers.remove(m)


def _kit_light(name, energy, colour, rot_deg, shadow):
    scene = bpy.context.scene
    ob = bpy.data.objects.get(name)
    if ob is None or ob.type != "LIGHT":
        data = bpy.data.lights.new(name, "SUN")
        ob = bpy.data.objects.new(name, data)
        scene.collection.objects.link(ob)
    L = ob.data
    L.energy = energy
    L.color = col(colour)[:3]
    L.use_shadow = shadow
    ob.rotation_euler = Euler([math.radians(a) for a in rot_deg], "XYZ")
    ob.location = (0, -30, 30)
    ob["kit_light"] = name
    if shadow:
        L.angle = math.radians(7.0)          # a wide sun disc = soft shadow edges
        if hasattr(L, "use_shadow_jitter"):
            L.use_shadow_jitter = True
    return ob


def set_sky(mode="day"):
    """Sky that is light at the horizon and deep at the top. mode: "day", "dusk" or "night"."""
    scene = bpy.context.scene
    hor, mid, top, sun_c, sun_w, fill_c, fill_w, strength = SKIES[mode]
    world = scene.world
    if world is None:
        world = bpy.data.worlds.new("KIT_World")
        scene.world = world
    try:
        world.use_nodes = True
    except Exception:
        pass
    nt = world.node_tree
    ramp = _node(nt, "VALTORGB")
    bg = _node(nt, "BACKGROUND")
    if ramp is None or bg is None:
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        out = nt.nodes.new("ShaderNodeOutputWorld")
        bg = nt.nodes.new("ShaderNodeBackground")
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        tex = nt.nodes.new("ShaderNodeTexCoord")
        for i, n in enumerate((tex, sep, ramp, bg, out)):
            n.location = (i * 220, 0)
        nt.links.new(tex.outputs[0], sep.inputs[0])          # Generated = the direction we look in
        nt.links.new(sep.outputs[2], ramp.inputs[0])         # Z: 0 at the horizon, 1 straight up
        nt.links.new(ramp.outputs[0], bg.inputs[0])
        nt.links.new(bg.outputs[0], out.inputs[0])
    els = ramp.color_ramp.elements
    while len(els) < 3:
        els.new(0.5)
    while len(els) > 3:
        els.remove(els[-1])
    for el, pos, c in zip(els, (0.0, 0.28, 1.0), (hor, mid, top)):
        el.position = pos
        el.color = col(c)
    bg.inputs[1].default_value = strength
    # one warm sun from the camera side (-Y), one soft fill with no shadow
    _kit_light("KIT_Sun", sun_w, sun_c, (52, 0, -28), True)
    _kit_light("KIT_Fill", fill_w, fill_c, (68, 0, 55), False)
    scene["kit_sky"] = mode
    return mode


def setup_file():
    """Sets up the file: metric, 24 fps, 1080x1920, EEVEE, Standard look, soft shadows, sky, lights.
    Returns a small report (also printed)."""
    scene = bpy.context.scene
    r = scene.render
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0
    r.fps = 24
    r.fps_base = 1.0
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
    scene.frame_start, scene.frame_end = 1, 240
    scene.frame_current = 1
    engine = _set_enum(r, "engine", ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"))
    r.film_transparent = False
    _set_enum(r.image_settings, "file_format", ("PNG",))
    vs = scene.view_settings
    look_before = vs.view_transform
    _set_enum(vs, "view_transform", ("Standard",))
    _set_enum(vs, "look", ("None",))
    vs.exposure = 0.0
    vs.gamma = 1.0
    ee = scene.eevee
    for prop, val in (("use_shadows", True), ("taa_render_samples", 32), ("taa_samples", 8),
                      ("shadow_ray_count", 2), ("shadow_step_count", 6), ("use_raytracing", False)):
        if hasattr(ee, prop):
            try:
                setattr(ee, prop, val)
            except Exception:
                pass
    sky = set_sky("day")
    report = {
        "engine": engine,
        "look": vs.view_transform,
        "look_was": look_before,
        "look_ok": vs.view_transform == "Standard",
        "fps": r.fps,
        "size": (r.resolution_x, r.resolution_y),
        "units": scene.unit_settings.system,
        "soft_shadows": bool(getattr(ee, "use_shadows", False)),
        "sky": sky,
    }
    print("KIT setup:", report)
    return report


# ----------------------------------------------------------------------------
# materials + the mesh builder (many boxes -> ONE object)
# ----------------------------------------------------------------------------
def _hex(c):
    if isinstance(c, str):
        return PALETTE.get(c, c).lstrip("#").lower()
    return "%02x%02x%02x" % tuple(max(0, min(255, int(round(v * 255)))) for v in list(c)[:3])


def _lum(c):
    h = _hex(c)
    return sum(int(h[i:i + 2], 16) for i in (0, 2, 4)) / 765.0


def shade(c, f):
    """A darker (f < 1) or lighter (f > 1) version of a colour, as '#rrggbb'."""
    h = _hex(c)
    rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    if f <= 1.0:
        rgb = [v * f for v in rgb]
    else:
        rgb = [v + (1.0 - v) * min(1.0, f - 1.0) for v in rgb]
    return "#%02x%02x%02x" % tuple(int(round(v * 255)) for v in rgb)


def _inp(node, ident):
    for s in node.inputs:
        if s.identifier == ident:
            return s
    return node.inputs.get(ident)


def mat(colour, emit=0.0, rough=0.6, alpha=1.0, metal=0.0):
    """Get or make a material: colour, glow strength, roughness, see-through (alpha < 1)."""
    if isinstance(colour, bpy.types.Material):
        return colour
    key = "KIT_%s" % _hex(colour)
    if emit:
        key += "_e%g" % emit
    if abs(rough - 0.6) > 1e-4:
        key += "_r%g" % rough
    if alpha < 1.0:
        key += "_a%g" % alpha
    if metal:
        key += "_m%g" % metal
    m = bpy.data.materials.get(key)
    if m is not None:
        return m
    m = bpy.data.materials.new(key)
    try:
        m.use_nodes = True
    except Exception:
        pass
    c = col(colour)
    bsdf = _node(m.node_tree, "BSDF_PRINCIPLED")
    _inp(bsdf, "Base Color").default_value = c
    _inp(bsdf, "Roughness").default_value = rough
    _inp(bsdf, "Metallic").default_value = metal
    if emit:
        _inp(bsdf, "Emission Color").default_value = c
        _inp(bsdf, "Emission Strength").default_value = emit
    if alpha < 1.0:
        _inp(bsdf, "Alpha").default_value = alpha
        _set_enum(m, "surface_render_method", ("BLENDED",))
        if hasattr(m, "use_transparent_shadow"):
            m.use_transparent_shadow = True
    m.diffuse_color = (c[0], c[1], c[2], alpha)      # only for the grey viewport
    return m


def _collection(name, parent=None):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(c)
    return c


_SCRATCH = "KIT_scratch"


class Build:
    """Collects boxes, balls, tubes and flat shapes and turns them into ONE object.
    b = Build(); b.box(size, loc, colour); ...; ob = b.finish(name, parent, loc, collection)"""

    def __init__(self):
        self.bm = bmesh.new()
        self.mats = []

    def _slot(self, m):
        m = mat(m)
        if m not in self.mats:
            self.mats.append(m)
        return self.mats.index(m)

    def _merge(self, tmp, m, loc, rot, flat=False):
        if rot is not None:
            e = Euler([math.radians(a) for a in rot], "XYZ")
            bmesh.ops.rotate(tmp, verts=tmp.verts[:], cent=(0, 0, 0), matrix=e.to_matrix())
        bmesh.ops.translate(tmp, verts=tmp.verts[:], vec=Vector(loc))
        slot = self._slot(m)
        for f in tmp.faces:
            f.material_index = slot
            f.smooth = not flat
        me = bpy.data.meshes.get(_SCRATCH) or bpy.data.meshes.new(_SCRATCH)
        tmp.to_mesh(me)
        tmp.free()
        self.bm.from_mesh(me)

    def box(self, size, loc, m, rot=None, bevel=0.012, seg=2, taper=1.0):
        """A box. taper < 1 makes the top narrower, > 1 wider. rot is (x, y, z) in degrees."""
        tmp = bmesh.new()
        bmesh.ops.create_cube(tmp, size=1.0)
        sx, sy, sz = size
        for v in tmp.verts:
            if taper != 1.0 and v.co.z > 0:
                v.co.x *= taper
                v.co.y *= taper
            v.co.x *= sx
            v.co.y *= sy
            v.co.z *= sz
        b = min(bevel, 0.45 * min(sx, sy, sz))
        if b > 0.0008 and seg > 0:
            bmesh.ops.bevel(tmp, geom=tmp.edges[:], offset=b, segments=seg, profile=0.5,
                            affect="EDGES", clamp_overlap=True)
        self._merge(tmp, m, loc, rot, flat=(b <= 0.0008))
        return self

    def ball(self, radius, loc, m, scale=(1, 1, 1), seg=12, rot=None):
        tmp = bmesh.new()
        bmesh.ops.create_uvsphere(tmp, u_segments=seg, v_segments=max(6, seg * 2 // 3), radius=radius)
        for v in tmp.verts:
            v.co.x *= scale[0]
            v.co.y *= scale[1]
            v.co.z *= scale[2]
        self._merge(tmp, m, loc, rot)
        return self

    def cyl(self, radius, depth, loc, m, rot=None, seg=14, radius2=None):
        """A tube standing along Z (turn it with rot). radius2 = the top radius (a cone when different)."""
        tmp = bmesh.new()
        bmesh.ops.create_cone(tmp, cap_ends=True, cap_tris=False, segments=seg, radius1=radius,
                              radius2=radius if radius2 is None else radius2, depth=depth)
        self._merge(tmp, m, loc, rot)
        return self

    def disc(self, rx, rz, loc, m, seg=24, rot=None):
        """A flat oval that faces -Y (the front)."""
        tmp = bmesh.new()
        bmesh.ops.create_circle(tmp, cap_ends=True, segments=seg, radius=1.0)
        for v in tmp.verts:
            v.co.x *= rx
            v.co.y *= rz
        bmesh.ops.rotate(tmp, verts=tmp.verts[:], cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, "X"))
        for f in tmp.faces:
            if f.normal.y > 0:
                f.normal_flip()
        self._merge(tmp, m, loc, rot, flat=True)
        return self

    def strip(self, pts, thick, loc, m):
        """A flat drawn line through (x, z) points, facing -Y, with round ends."""
        tmp = bmesh.new()
        n = len(pts)
        left, right = [], []
        for i, (x, z) in enumerate(pts):
            x0, z0 = pts[max(0, i - 1)]
            x1, z1 = pts[min(n - 1, i + 1)]
            d = Vector((x1 - x0, z1 - z0))
            d = d.normalized() if d.length > 1e-9 else Vector((1, 0))
            nx, nz = -d.y, d.x
            left.append(tmp.verts.new((x + nx * thick / 2, 0, z + nz * thick / 2)))
            right.append(tmp.verts.new((x - nx * thick / 2, 0, z - nz * thick / 2)))
        for i in range(n - 1):
            tmp.faces.new((left[i], left[i + 1], right[i + 1], right[i]))
        bmesh.ops.recalc_face_normals(tmp, faces=tmp.faces[:])
        for f in tmp.faces:
            if f.normal.y > 0:
                f.normal_flip()
        self._merge(tmp, m, loc, None, flat=True)
        for (x, z) in (pts[0], pts[-1]):
            self.disc(thick / 2, thick / 2, (loc[0] + x, loc[1], loc[2] + z), m, seg=10)
        return self

    def finish(self, name, parent=None, loc=(0, 0, 0), collection=None, weighted=True, rot=None):
        for e in self.bm.edges:
            if len(e.link_faces) == 2 and e.calc_face_angle(0.0) > math.radians(40):
                e.smooth = False
        me = bpy.data.meshes.new(name)
        self.bm.to_mesh(me)
        self.bm.free()
        for m in self.mats:
            me.materials.append(m)
        ob = bpy.data.objects.new(name, me)
        ob.location = loc
        if rot is not None:
            ob.rotation_euler = Euler([math.radians(a) for a in rot], "XYZ")
        (collection or _collection("KIT")).objects.link(ob)
        if parent is not None:
            ob.parent = parent
        if weighted:
            mod = ob.modifiers.new("KIT_normals", "WEIGHTED_NORMAL")
            mod.keep_sharp = True
            mod.weight = 100
        return ob


# ----------------------------------------------------------------------------
# keys (Blender 4.4+ keeps curves in action.layers[].strips[].channelbags[].fcurves)
# ----------------------------------------------------------------------------
def _fcurves(ob):
    """Every animation curve of an object, in any Blender version."""
    ad = ob.animation_data
    if ad is None or ad.action is None:
        return []
    act = ad.action
    out = []
    layers = getattr(act, "layers", None)
    if layers is not None:
        handle = getattr(ad, "action_slot_handle", None)
        for layer in layers:
            for strip in layer.strips:
                for bag in getattr(strip, "channelbags", []):
                    if handle is None or bag.slot_handle == handle:
                        out.extend(bag.fcurves)
    if not out and hasattr(act, "fcurves"):
        out = list(act.fcurves)
    return out


def _key(ob, path, frame, index=-1, interp=None):
    """Adds a key at `frame` for the value the object has now. interp: "CONSTANT" (jump), "LINEAR" or None (soft).
    Reads the key back; raises if the interpolation did not stick."""
    ob.keyframe_insert(data_path=path, frame=frame, index=index)
    if interp is None:
        # Blender gives a new key the interpolation of the key before it, so after a CONSTANT hold (fresh_pose, a jump)
        # a walk's leg keys would snap from one pose to the next. Soft keys are set to BEZIER every time.
        interp = "BEZIER"
    found = 0
    for fc in _fcurves(ob):
        if fc.data_path != path or (index != -1 and fc.array_index != index):
            continue
        for kp in fc.keyframe_points:
            if abs(kp.co[0] - frame) < 0.01:
                kp.interpolation = interp
                if kp.interpolation != interp:
                    raise RuntimeError("key on %s.%s did not become %s" % (ob.name, path, interp))
                found += 1
    if found == 0:
        raise RuntimeError("no key found on %s.%s at frame %s" % (ob.name, path, frame))


def _value_at(ob, path, index, frame, default):
    """The animated value of one channel at a frame (or `default` when it has no curve)."""
    for fc in _fcurves(ob):
        if fc.data_path == path and fc.array_index == index:
            return fc.evaluate(frame)
    return default


# ----------------------------------------------------------------------------
# STEP 2 - ONE CHARACTER MAKER
# ----------------------------------------------------------------------------
HIDE = 0.001                      # parts that do not show are shrunk to this, never deleted
MOUTHS = ("smile", "frown", "open", "wavy", "line")
FACE_Y = -0.125                   # the front of the head (head is 0.27 wide, 0.25 deep, 0.27 tall)
EYE_X, EYE_Z, BROW_Z, MOUTH_Z = 0.052, 0.150, 0.198, 0.082

#  face: mouth, brow turn L/R (degrees, + = outer end down), brow lift L/R (m), eye scale (x, z), shocked, eye shift (x, z)
FACES = {
    "calm":     ("line",   0,   0,  0.000,  0.000, (1.0, 1.0), False, (0.0, 0.0)),
    "happy":    ("smile",  5,  -5,  0.008,  0.008, (1.0, 1.0), False, (0.0, 0.0)),
    "sad":      ("frown", 20, -20,  0.000,  0.000, (1.0, 0.9), False, (0.0, -0.004)),
    "shocked":  ("open",   6,  -6,  0.022,  0.022, (1.0, 1.2), False, (0.0, 0.0)),   # small dot eyes + raised brows + O mouth, like the channels (no big white eyes)
    "angry":    ("frown", -22, 22, -0.012, -0.012, (1.0, 0.8), False, (0.0, 0.0)),
    "thinking": ("wavy",  -4, -10,  0.016, -0.004, (1.0, 1.0), False, (0.012, 0.008)),
}


def part(char, key):
    """A named part of a character: body, head, arm.L, arm.R, leg.L, leg.R, hair, eye.L, eye.R, brow.L, brow.R,
    shock.L, shock.R, cheeks, mouth.smile / frown / open / wavy / line, mark, item."""
    for o in char.children_recursive:
        if o.get("kit_part") == key:
            return o
    return None


_FONT = {  # 3 x 5 block letters, rows top to bottom
 "A":"010101111101101","B":"110101110101110","C":"111100100100111","D":"110101101101110","E":"111100110100111",
 "F":"111100110100100","G":"111100101101111","H":"101101111101101","I":"111010010010111","J":"001001001101010",
 "K":"101101110101101","L":"100100100100111","M":"101111111101101","N":"110101101101101","O":"010101101101010",
 "P":"110101110100100","Q":"010101101111011","R":"110101110101101","S":"111100111001111","T":"111010010010010",
 "U":"101101101101111","V":"101101101101010","W":"101101111111101","X":"101101010101101","Y":"101101010010010",
 "Z":"111001010100111"}


def _chest_print(b, text, yf, z, cell, colour):
    """A printed word on the front of a top, built from small boxes (3 x 5 letters)."""
    text = "".join(c for c in text.upper() if c in _FONT)[:5]
    if not text:
        return
    cols = len(text) * 4 - 1
    x0 = -cols * cell / 2 + cell / 2
    for li, ch in enumerate(text):
        g = _FONT[ch]
        for i, v in enumerate(g):
            if v == "1":
                cx = x0 + (li * 4 + i % 3) * cell
                cz = z + (2 - i // 3) * cell
                b.box((cell * 1.02, 0.010, cell * 1.02), (cx, yf - 0.008, cz), colour, bevel=0.0015, seg=1)


def _chest_star(b, cx, z, yf, cell, colour):
    for dx, dz in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.box((cell, 0.010, cell), (cx + dx * cell, yf - 0.008, z + dz * cell), colour, bevel=0.0015, seg=1)


def _series_mark(parent, loc, coll, name):
    """MY SERIES MARK: a small green diamond badge."""
    b = Build()
    b.box((0.066, 0.008, 0.066), (0, 0.003, 0), "#12602b", rot=(0, 45, 0), bevel=0.004)
    b.box((0.052, 0.012, 0.052), (0, 0, 0), mat("#27c552", emit=0.35, rough=0.35), rot=(0, 45, 0), bevel=0.004)
    b.box((0.022, 0.014, 0.022), (0, -0.002, 0.004), mat("#a9f5b6", emit=0.5, rough=0.3), rot=(0, 45, 0), bevel=0.003)
    ob = b.finish(name + ".mark", parent=parent, loc=loc, collection=coll)
    ob["kit_part"] = "mark"
    return ob


def _make_item(name, item, colour, arm_r, head, coll):
    """The one thing a character carries (in the right hand, at hip height, off the ground) or wears."""
    if not item:
        return None
    b = Build()
    parent, loc = arm_r, (-0.145, 0.0, 0.0)       # outer side of the right hand (hand is at z -0.34 .. -0.43)
    dark = "#22242a"
    if item == "umbrella":
        c = colour or "#17181c"
        b.cyl(0.011, 0.50, (0, 0, -0.55), "#3a3d44")
        b.cyl(0.024, 0.36, (0, 0, -0.60), mat(c, rough=0.75), radius2=0.058, seg=10)
        b.cyl(0.060, 0.03, (0, 0, -0.50), "#34363c", seg=10)
        b.cyl(0.012, 0.03, (0, 0, -0.795), "#8d9299")
        b.box((0.032, 0.032, 0.10), (0, 0, -0.30), "darkwood", bevel=0.008)
        b.box((0.032, 0.075, 0.032), (0, -0.022, -0.245), "darkwood", bevel=0.008)
    elif item == "cane":
        c = colour or "glow_blue"
        b.cyl(0.016, 0.47, (0, 0, -0.565), mat(c, emit=4.0))
        b.ball(0.036, (0, 0, -0.31), mat(shade(c, 1.5), emit=3.0))
        b.cyl(0.02, 0.03, (0, 0, -0.805), dark)
        b.cyl(0.022, 0.02, (0, 0, -0.345), "#e8d9a0")
    elif item == "roller":
        c = colour or "#17181c"
        b.cyl(0.02, 0.15, (0, 0, -0.40), dark, seg=10)
        b.cyl(0.008, 0.16, (0, 0, -0.55), "#9aa0a6", seg=8)
        b.cyl(0.008, 0.13, (-0.055, 0, -0.625), "#9aa0a6", rot=(0, 90, 0), seg=8)
        b.cyl(0.008, 0.06, (-0.115, 0, -0.655), "#9aa0a6", seg=8)
        b.cyl(0.046, 0.22, (-0.02, 0, -0.69), mat(c, rough=0.9), rot=(0, 90, 0), seg=14)
        b.cyl(0.03, 0.23, (-0.02, 0, -0.69), "#55585f", rot=(0, 90, 0), seg=10)
    elif item == "flashlight":
        c = colour or "#3a3d44"
        b.cyl(0.028, 0.17, (0, -0.02, -0.39), c, rot=(90, 0, 0), seg=12)
        b.cyl(0.044, 0.06, (0, -0.13, -0.39), shade(c, 0.7), rot=(90, 0, 0), seg=12)
        b.cyl(0.036, 0.012, (0, -0.158, -0.39), mat("#fff3a8", emit=6.0), rot=(90, 0, 0), seg=12)
        b.box((0.02, 0.03, 0.012), (0, -0.03, -0.36), "red", bevel=0.003)
    elif item == "spraycan":
        c = colour or "glow_blue"
        b.cyl(0.032, 0.12, (0, 0, -0.42), c, seg=12)
        b.cyl(0.02, 0.03, (0, 0, -0.345), "white", seg=10)
        b.cyl(0.033, 0.02, (0, 0, -0.47), "#c9ccd2", seg=12)
    elif item == "bag":
        c = colour or "brown"
        b.box((0.07, 0.20, 0.16), (0, 0, -0.56), c, bevel=0.02)
        b.box((0.075, 0.21, 0.04), (0, 0, -0.50), shade(c, 0.75), bevel=0.01)
        b.box((0.012, 0.012, 0.10), (0, -0.06, -0.44), shade(c, 0.6), bevel=0.003)
        b.box((0.012, 0.012, 0.10), (0, 0.06, -0.44), shade(c, 0.6), bevel=0.003)
    elif item == "book":
        c = colour or "red"
        b.box((0.035, 0.13, 0.17), (0, 0, -0.44), c, bevel=0.006)
        b.box((0.027, 0.132, 0.16), (0.006, 0, -0.44), "cream", bevel=0.002)
    elif item == "sunglasses":
        parent, loc = head, (0, 0, 0)
        c = mat(colour or "#101114", rough=0.2)
        for sx in (-1, 1):
            b.box((0.108, 0.012, 0.064), (sx * EYE_X, FACE_Y - 0.016, EYE_Z), c, bevel=0.016)
            b.box((0.012, 0.17, 0.014), (sx * 0.186, -0.085, EYE_Z + 0.012), c, bevel=0.003)
        b.box((0.05, 0.010, 0.014), (0, FACE_Y - 0.016, EYE_Z + 0.012), c, bevel=0.003)
    elif item == "hat":
        parent, loc = head, (0, 0, 0)
        c = colour or "red"
        b.box((0.40, 0.36, 0.09), (0, 0.0, 0.415), c, bevel=0.03)
        b.box((0.36, 0.16, 0.022), (0, -0.25, 0.385), shade(c, 0.8), bevel=0.008)
    else:
        raise ValueError("unknown item %r (use umbrella, cane, roller, flashlight, spraycan, bag, book, sunglasses, hat)" % item)
    ob = b.finish(name + ".item", parent=parent, loc=loc, collection=coll)
    ob["kit_part"] = "item"
    ob["kit_item"] = item
    return ob


def make_character(name, skin="skin_warm", hair="black", hair_shape="short", top="teal", bottom="sand",
                   top_style="tee", bottom_style="trousers", size=1.0, item=None, shoes="#3b3f4a",
                   trim=None, item_colour=None, loc=(0, 0, 0), collection=None, hero=False, chest_print=None):
    """Builds one box figure, about 1.3 m tall at size 1, hanging under ONE empty at its feet (returned).
    hair_shape: short / spiky / long / bun.  top_style: tee / hoodie / shirt / suit / apron (+ armor).
    bottom_style: trousers / shorts / skirt.  item: umbrella, cane, roller, flashlight, spraycan, bag, book,
    sunglasses, hat or None.  The series mark goes on every chest. The face starts calm."""
    coll = collection or _collection("CAST")
    rnd = random.Random("hair-" + name)
    trim = trim or shade(top, 0.78)
    skin_m, top_m, bot_m = mat(skin), mat(top), mat(bottom)

    root = bpy.data.objects.new(name, None)
    root.empty_display_type = "PLAIN_AXES"
    root.empty_display_size = 0.3
    coll.objects.link(root)
    root.location = loc
    root.scale = (size, size, size)
    root["kit_char"] = name
    root["kit_hero"] = bool(hero)
    root["kit_face"] = "calm"

    # ---- body (origin at the hips; arms, head and clothes hang on it) ----
    # Proportions measured on the channels in this style: a square torso, legs as wide as half the torso
    # (no gap), arms as wide as the legs and flush to the torso, a head a bit over half the torso's width.
    # R6 blocky body (unit R6U): torso 2 x 1 x 2, arms and legs 1 x 1 x 2 each, arms reach the bottom of the torso.
    bw, bd, bh = 2 * R6U, R6U, 2 * R6U
    yf = -bd / 2
    b = Build()
    b.box((bw, bd, bh + 0.03), (0, 0, bh / 2 - 0.015), top_m, bevel=0.028)
    belt = bottom_style in ("trousers", "shorts")
    if top_style == "hoodie":
        b.box((bw + 0.014, bd + 0.014, 0.05), (0, 0, 0.02), shade(top, 0.82), bevel=0.012)
        b.box((0.25, 0.016, 0.11), (0, yf - 0.006, 0.135), shade(top, 0.86), bevel=0.012)
        for sx in (-1, 1):
            b.box((0.014, 0.018, 0.085), (sx * 0.108, yf - 0.008, 0.135), shade(top, 0.62), rot=(0, sx * 22, 0), bevel=0.004)
            b.box((0.014, 0.012, 0.10), (sx * 0.036, yf - 0.005, 0.315), "white", bevel=0.004)
            b.box((0.022, 0.016, 0.024), (sx * 0.036, yf - 0.006, 0.258), shade(top, 0.62), bevel=0.004)
        b.box((0.30, 0.10, 0.16), (0, bd / 2 + 0.03, 0.36), shade(top, 0.86), bevel=0.035)
        b.box((0.24, 0.016, 0.035), (0, yf - 0.005, 0.40), shade(top, 0.82), bevel=0.008)
        # the big printed word and stars (the reference hoodie has them); chest_print="" turns it off
        word = "STAR" if chest_print is None else chest_print
        if word:
            _chest_print(b, word, yf, 0.205, 0.0165, "#f4f4ee")
            _chest_star(b, -0.155, 0.345, yf, 0.016, "#f4f4ee")
            _chest_star(b, 0.155, 0.345, yf, 0.016, "#f4f4ee")
        belt = False
    elif top_style == "tee":
        b.box((0.19, 0.014, 0.032), (0, yf - 0.004, 0.40), trim, bevel=0.008)
        b.box((0.085, 0.012, 0.075), (-0.115, yf - 0.004, 0.265), shade(top, 0.86), bevel=0.008)
        b.box((0.085, 0.014, 0.014), (-0.115, yf - 0.005, 0.30), trim, bevel=0.003)
    elif top_style == "shirt":
        for sx in (-1, 1):
            b.box((0.095, 0.018, 0.05), (sx * 0.058, yf - 0.007, 0.395), shade(top, 1.35), rot=(0, sx * 20, 0), bevel=0.008)
        b.box((0.036, 0.012, 0.36), (0, yf - 0.003, 0.20), shade(top, 1.15), bevel=0.004)
        for z in (0.10, 0.20, 0.30):
            b.box((0.02, 0.012, 0.02), (0, yf - 0.008, z), "white", bevel=0.005)
        b.box((0.085, 0.012, 0.075), (-0.115, yf - 0.004, 0.265), shade(top, 0.86), bevel=0.008)
    elif top_style == "suit":
        b.box((0.12, 0.012, 0.23), (0, yf - 0.002, 0.305), "#fbfbf8", bevel=0.004)
        b.box((0.036, 0.014, 0.17), (0, yf - 0.006, 0.29), trim, bevel=0.006)
        b.box((0.05, 0.018, 0.035), (0, yf - 0.007, 0.39), trim, bevel=0.008)
        for sx in (-1, 1):
            b.box((0.07, 0.018, 0.25), (sx * 0.082, yf - 0.008, 0.30), shade(top, 0.86), rot=(0, sx * -15, 0), bevel=0.008)
            b.box((0.10, 0.012, 0.016), (sx * 0.125, yf - 0.004, 0.10), shade(top, 0.8), bevel=0.003)
        for z in (0.065, 0.13):
            b.box((0.024, 0.014, 0.024), (0.0, yf - 0.006, z), "#c9a53a", bevel=0.006)
        b.box((0.012, 0.012, 0.19), (0, yf - 0.003, 0.095), shade(top, 0.8), bevel=0.002)
    elif top_style == "apron":
        cream = "cream"
        b.box((0.25, 0.014, 0.19), (0, yf - 0.006, 0.285), cream, bevel=0.01)
        b.box((0.36, 0.014, 0.36), (0, yf - 0.006, 0.03), cream, bevel=0.01)
        for sx in (-1, 1):
            b.box((0.028, 0.012, 0.07), (sx * 0.095, yf - 0.005, 0.395), shade(cream, 0.8), bevel=0.004)
        b.box((0.16, 0.014, 0.08), (0, yf - 0.014, 0.06), shade(cream, 0.86), bevel=0.008)
        b.box((bw + 0.012, bd + 0.012, 0.03), (0, 0, 0.19), shade(cream, 0.78), bevel=0.008)
        belt = False
    elif top_style == "armor":
        plate = mat(shade(top, 1.3), rough=0.35, metal=0.3)
        b.box((0.35, 0.022, 0.27), (0, yf - 0.009, 0.265), plate, bevel=0.02)
        b.box((0.35, 0.026, 0.012), (0, yf - 0.010, 0.20), shade(top, 0.6), bevel=0.002)
        b.box((0.012, 0.026, 0.19), (0, yf - 0.010, 0.30), shade(top, 0.6), bevel=0.002)
        for sx in (-1, 1):
            for z in (0.16, 0.37):
                b.box((0.02, 0.028, 0.02), (sx * 0.145, yf - 0.011, z), "#d8dbe0", bevel=0.006)
        b.box((0.26, bd + 0.03, 0.035), (0, 0, 0.405), shade(top, 0.6), bevel=0.01)
    else:
        raise ValueError("unknown top_style %r" % top_style)
    if belt:
        b.box((bw + 0.012, bd + 0.012, 0.04), (0, 0, 0.02), "#3a2a20", bevel=0.008)
        b.box((0.055, 0.02, 0.045), (0, yf - 0.01, 0.02), "#e2b93b", bevel=0.008)
    if bottom_style == "skirt":
        b.box((0.52, 0.34, 0.27), (0, 0, -0.115), bot_m, bevel=0.03, taper=0.8)
        b.box((0.53, 0.35, 0.03), (0, 0, -0.245), shade(bottom, 0.8), bevel=0.01)
        b.box((bw + 0.012, bd + 0.012, 0.035), (0, 0, 0.02), trim, bevel=0.008)
    body = b.finish(name + ".body", parent=root, loc=(0, 0, HIP_Z), collection=coll)
    body["kit_part"] = "body"
    _series_mark(body, ((-0.17, yf - 0.024, 0.40) if top_style == "hoodie" else (0.135, yf - 0.024, 0.30)), coll, name)

    # ---- arms (origin at the shoulder, as thick as the legs) ----
    aw, ad = R6U, R6U
    long_sleeve = top_style in ("hoodie", "shirt", "suit", "armor")
    cuff = "#fbfbf8" if top_style == "suit" else shade(top, 0.78)
    arms = {}
    for side, sx in (("L", 1), ("R", -1)):
        a = Build()
        if long_sleeve:
            a.box((aw, ad, 0.39), (0, 0, -0.175), top_m, bevel=0.03)
            a.box((aw + 0.006, ad + 0.006, 0.03), (0, 0, -0.36), cuff, bevel=0.008)
            a.box((aw - 0.012, ad - 0.012, 0.10), (0, 0, -0.42), skin_m, bevel=0.03)
        else:
            a.box((aw, ad, 0.17), (0, 0, -0.065), top_m, bevel=0.03)
            a.box((aw - 0.012, ad - 0.012, 0.32), (0, 0, -0.31), skin_m, bevel=0.03)
        if top_style == "armor":
            a.box((aw + 0.04, ad + 0.04, 0.10), (sx * 0.01, 0, -0.02), mat(shade(top, 1.3), rough=0.35, metal=0.3), bevel=0.02)
        arm = a.finish("%s.arm.%s" % (name, side), parent=body, loc=(sx * (bw / 2 + aw / 2 + 0.004), 0, bh - 0.02), collection=coll)
        arm["kit_part"] = "arm." + side
        arms[side] = arm

    # ---- legs + shoes (origin at the hip) ----
    lw, ld = R6U - 0.002, R6U
    for side, sx in (("L", 1), ("R", -1)):
        g = Build()
        if bottom_style == "trousers":
            g.box((lw, ld, 0.44), (0, 0, -0.22), bot_m, bevel=0.03)
        elif bottom_style == "shorts":
            g.box((lw, ld, 0.22), (0, 0, -0.11), bot_m, bevel=0.03)
            g.box((lw - 0.012, ld - 0.012, 0.24), (0, 0, -0.33), skin_m, bevel=0.03)
        elif bottom_style == "skirt":
            g.box((lw - 0.012, ld - 0.012, 0.44), (0, 0, -0.22), skin_m, bevel=0.03)
        else:
            raise ValueError("unknown bottom_style %r" % bottom_style)
        g.box((lw + 0.004, ld + 0.03, 0.07), (0, -0.015, -0.465), mat(shoes), bevel=0.025)
        leg = g.finish("%s.leg.%s" % (name, side), parent=root, loc=(sx * (lw / 2 + 0.002), 0, HIP_Z), collection=coll)
        leg.data.transform(Matrix.Scale(HIP_Z / 0.50, 4, Vector((0, 0, 1))))   # legs are built 0.50 long, then shortened
        leg.data.update()
        leg["kit_part"] = "leg." + side

    # ---- head: a rounded box (origin at the neck) ----
    hw, hd, hh = 0.27, 0.25, 0.27
    h = Build()
    h.box((0.13, 0.12, 0.03), (0, 0, 0.0), skin_m, bevel=0.01)            # a short neck
    h.box((hw, hd, hh), (0, 0, hh / 2 + 0.012), skin_m, bevel=0.075, seg=4)
    head = h.finish(name + ".head", parent=body, loc=(0, 0, bh), collection=coll)
    head.scale = (HEAD_SCALE, HEAD_SCALE, HEAD_SCALE)       # the face, hair and hats are children and grow with it
    head["kit_part"] = "head"

    # ---- hair: one smooth, rounded cap (like a moulded toy), plus the shape's own extra ----
    hb = Build()
    hm, hm2 = mat(hair), mat(shade(hair, 1.12) if _lum(hair) < 0.33 else shade(hair, 0.9))
    top = hh + 0.012                                  # top of the head
    long_hair = hair_shape == "long"
    hb.box((hw + 0.03, hd + 0.03, 0.10), (0, 0.004, top - 0.03), hm, bevel=0.045, seg=3)      # the cap
    back_h = 0.30 if long_hair else 0.17
    hb.box((hw + 0.028, 0.07, back_h), (0, hd / 2 - 0.012, top - 0.02 - back_h / 2), hm, bevel=0.03, seg=2)
    for sx in (-1, 1):                               # short sides down to the ears
        hb.box((0.035, hd * 0.55, 0.10 if not long_hair else 0.22), (sx * (hw / 2 + 0.006), 0.04, top - 0.07 - (0.06 if long_hair else 0.0)), hm, bevel=0.015)
    hb.box((hw * 0.82, 0.04, 0.045), (rnd.uniform(-0.02, 0.02), -(hd / 2 + 0.004), top - 0.045), hm2, rot=(0, rnd.uniform(-5, 5), 0), bevel=0.018)  # fringe
    if hair_shape == "spiky":
        for i in range(7):
            x = -0.10 + i * 0.033
            hb.box((0.06, 0.06, 0.09), (x, rnd.uniform(-0.04, 0.05), top + 0.035), hm2 if i % 2 else hm,
                   rot=(rnd.uniform(-12, 12), x * 140 + rnd.uniform(-8, 8), rnd.uniform(-20, 20)), bevel=0.012, taper=0.4)
    if long_hair:
        hb.box((hw + 0.02, 0.06, 0.12), (0, hd / 2 + 0.01, top - 0.36), hm2, bevel=0.03)
    if hair_shape == "bun":
        hb.box((0.13, 0.13, 0.11), (0, 0.06, top + 0.05), hm, rot=(8, 0, 12), bevel=0.045, seg=3)
    hair_ob = hb.finish(name + ".hair", parent=head, collection=coll)
    hair_ob["kit_part"] = "hair"

    # ---- the face: MY OWN drawn face, flat shapes just in front of the head ----
    ink = "#1c1a1f"
    for side, sx in (("L", 1), ("R", -1)):
        s = Build()
        s.disc(0.045, 0.045, (0, 0.0015, 0), "#2a2630", seg=28)
        s.disc(0.040, 0.040, (0, 0, 0), mat("#ffffff", emit=0.15), seg=28)
        sh = s.finish("%s.shock.%s" % (name, side), parent=head, loc=(sx * EYE_X, FACE_Y - 0.003, EYE_Z), collection=coll, weighted=False)
        sh["kit_part"] = "shock." + side
        sh.scale = (HIDE, HIDE, HIDE)
        e = Build()
        e.disc(0.019, 0.027, (0, 0, 0), ink, seg=24)
        e.disc(0.0065, 0.0072, (0.006, -0.0015, 0.010), mat("#ffffff", emit=0.2), seg=14)
        eye = e.finish("%s.eye.%s" % (name, side), parent=head, loc=(sx * EYE_X, FACE_Y - 0.0055, EYE_Z), collection=coll, weighted=False)
        eye["kit_part"] = "eye." + side
        w = Build()
        w.box((0.050, 0.008, 0.011), (0, 0, 0), shade(hair, 0.55) if _lum(hair) > 0.33 else ink, bevel=0.004)
        brow = w.finish("%s.brow.%s" % (name, side), parent=head, loc=(sx * EYE_X, FACE_Y - 0.005, BROW_Z), collection=coll, weighted=False)
        brow["kit_part"] = "brow." + side
    ch = Build()
    for sx in (-1, 1):
        ch.disc(0.016, 0.016, (sx * 0.082, 0, 0), mat(shade(skin, 0.93)), seg=20)   # only a hint of cheek
    cheeks = ch.finish(name + ".cheeks", parent=head, loc=(0, FACE_Y - 0.002, 0.106), collection=coll, weighted=False)
    cheeks["kit_part"] = "cheeks"
    cheeks.scale = (HIDE, HIDE, HIDE)                     # a clean face like the channels in this style (the part stays)
    mouth_ink = "#2b1414"
    arc = [(-1 + i / 6.0) for i in range(13)]
    shapes = {
        "smile": lambda m: m.strip([(0.040 * t, -0.016 * (1 - t * t) + 0.007) for t in arc], 0.009, (0, 0, 0), mouth_ink),
        "frown": lambda m: m.strip([(0.036 * t, 0.015 * (1 - t * t) - 0.008) for t in arc], 0.009, (0, 0, 0), mouth_ink),
        "wavy": lambda m: m.strip([(0.040 * t, 0.006 * math.sin(t * math.pi * 1.5)) for t in arc], 0.009, (0, 0, 0), mouth_ink),
        "line": lambda m: m.strip([(-0.026, 0.0), (0.026, 0.0)], 0.009, (0, 0, 0), mouth_ink),
    }
    for mname in MOUTHS:
        m = Build()
        if mname == "open":
            m.disc(0.026, 0.030, (0, 0, -0.003), mouth_ink, seg=24)
            m.disc(0.016, 0.011, (0, -0.0015, -0.019), "#e8607a", seg=16)
        else:
            shapes[mname](m)
        mo = m.finish("%s.mouth.%s" % (name, mname), parent=head, loc=(0, FACE_Y - 0.004, MOUTH_Z), collection=coll, weighted=False)
        mo["kit_part"] = "mouth." + mname
        if mname != "line":
            mo.scale = (HIDE, HIDE, HIDE)

    _make_item(name, item, item_colour, arms["R"], head, coll)
    hold = bpy.data.objects.new(name + ".hold", None)       # where a carried thing sits: in front of the belly
    hold.empty_display_size = 0.05
    coll.objects.link(hold)
    hold.parent = body
    hold.location = (0, -0.36, 0.25)
    hold["kit_part"] = "hold"
    hand = bpy.data.objects.new(name + ".hand", None)       # the right hand: a one-handed prop (a ball, a cup, a phone) rides here
    hand.empty_display_size = 0.05
    coll.objects.link(hand)
    hand.parent = arms["R"]
    hand.location = (0.0, -0.06, -0.47)
    hand["kit_part"] = "hand"
    return root


def set_face(char, face="calm", frame=None, mouth=None, until=None):
    """Sets the face: calm, happy, sad, shocked, angry or thinking. With a frame, the face JUMPS on that frame
    (constant keys, read back). Without a frame it is just set, with no keys.
    mouth = "talk" or "sing" with until=frame gives a talking / singing mouth from `frame` to `until`.
    mouth = smile / frown / open / wavy / line swaps the mouth shape of that face."""
    mname, rot_l, rot_r, dz_l, dz_r, eye_s, shocked, eye_d = FACES[face]
    mouth_move = mouth if mouth in ("talk", "sing") else None
    if mouth in MOUTHS:
        mname = mouth
    todo = []      # (object, path, value)
    for m in MOUTHS:
        s = 1.0 if m == mname else HIDE
        todo.append((part(char, "mouth." + m), "scale", (s, s, s)))
    for side, sx, rot, dz in (("L", 1, rot_l, dz_l), ("R", -1, rot_r, dz_r)):
        s = 1.0 if shocked else HIDE
        todo.append((part(char, "shock." + side), "scale", (s, s, s)))
        todo.append((part(char, "eye." + side), "scale", (eye_s[0], 1.0, eye_s[1])))
        todo.append((part(char, "eye." + side), "location", (sx * EYE_X + eye_d[0], FACE_Y - 0.0055, EYE_Z + eye_d[1])))
        todo.append((part(char, "brow." + side), "rotation_euler", (0.0, math.radians(rot), 0.0)))
        todo.append((part(char, "brow." + side), "location", (sx * EYE_X, FACE_Y - 0.005, BROW_Z + dz)))
    for ob, path, value in todo:
        if ob is None:
            continue
        if frame is not None and frame > 0 and not _fcurves_for(ob, path):
            _key(ob, path, 0, interp="CONSTANT")         # keep the face it had before this frame
        setattr(ob, path, value)
        if frame is not None:
            _key(ob, path, frame, interp="CONSTANT")
    char["kit_face"] = face
    if mouth_move and frame is not None and until is not None:
        (sing if mouth_move == "sing" else talk)(char, frame, until)
    return face


# ----------------------------------------------------------------------------
# STEP 3 - MOVES   (every move: character, start frame, end frame, then extras)
# ----------------------------------------------------------------------------
R6U = 0.235           # the R6 blocky body unit: legs, torso 2 units tall; torso 2 wide; arms and legs 1 x 1
HIP_Z = 2 * R6U       # legs are 2 units tall
HEAD_SCALE = 1.09     # head about 1.25 units, like an R6 head


def _setk(ob, path, index, value, frame, interp=None):
    """Sets one channel and keys it."""
    v = getattr(ob, path)
    v[index] = value
    _key(ob, path, frame, index=index, interp=interp)


def _from_to(ob, path, index, f0, f1, value, interp=None):
    """Holds what the channel is at f0, reaches `value` at f1 (soft start and stop)."""
    cur = _value_at(ob, path, index, f0, getattr(ob, path)[index])
    _setk(ob, path, index, cur, f0, interp)
    if f1 > f0:
        _setk(ob, path, index, value, f1, interp)
    return cur


def _hold(ob, path, index, frame, interp=None):
    """Keys the value the channel has at `frame`, so later keys do not bend what came before."""
    cur = _value_at(ob, path, index, frame, getattr(ob, path)[index])
    _setk(ob, path, index, cur, frame, interp)
    return cur


def _point(p, z=None):
    """A spot as a Vector: takes (x, y), (x, y, z), a Vector or an object."""
    if hasattr(p, "matrix_world"):
        v = p.matrix_world.translation.copy()
    else:
        v = Vector((p[0], p[1], p[2] if len(p) > 2 else (0.0 if z is None else z)))
    return v


def _heading(char, f0, target_xy):
    """The turn (radians, around Z) that makes the character look at a point, nearest to its turn at f0."""
    x0 = _value_at(char, "location", 0, f0, char.location[0])
    y0 = _value_at(char, "location", 1, f0, char.location[1])
    dx, dy = target_xy[0] - x0, target_xy[1] - y0
    cur = _value_at(char, "rotation_euler", 2, f0, char.rotation_euler[2])
    if math.hypot(dx, dy) < 0.01:
        return cur
    h = math.atan2(dx, -dy)
    while h - cur > math.pi:
        h -= math.tau
    while h - cur < -math.pi:
        h += math.tau
    return h


def _leg_lift(theta):
    """How far a swung leg must be lifted so its shoe does not dip under the ground."""
    if abs(theta) < 1e-4:
        return 0.0
    low = min(y * math.sin(theta) - HIP_Z * math.cos(theta) for y in (-0.17, 0.105))
    return max(0.0, -low - HIP_Z) + 0.012


def _limbs(char):
    return (part(char, "body"), part(char, "head"), part(char, "arm.L"), part(char, "arm.R"),
            part(char, "leg.L"), part(char, "leg.R"))


def _travel(char, f0, f1, point, leg_deg, arm_deg, bob, lean_deg, period, arms=True, turn=True):
    """Moves like the reference block-game walk: brisk steps (period = frames for two steps), wide swings,
    ONE steady speed. The character covers the distance at its natural pace and, if it gets there early,
    stops and stands alive until f1 (it never shuffles slowly). If the time is too short it steps faster.
    The steps are sized to the distance, so the foot on the ground stays put. Returns the arrival frame."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    p = _point(point, z=_value_at(char, "location", 2, f0, char.location[2]))
    x0 = _value_at(char, "location", 0, f0, char.location[0])
    y0 = _value_at(char, "location", 1, f0, char.location[1])
    dist = math.hypot(p[0] - x0, p[1] - y0)
    leg_len = HIP_Z * char.scale[0]
    step_f = period / 2.0
    stride_max = 2.0 * leg_len * math.sin(math.radians(leg_deg))
    steps = max(2, int(math.ceil(dist / stride_max))) if dist > 0.05 else 2
    end = f1
    if steps * step_f < (f1 - f0):
        end = int(round(f0 + steps * step_f))
    if turn:
        h = _heading(char, f0, p)
        _from_to(char, "rotation_euler", 2, f0, min(end, f0 + 4), h)
    for i in (0, 1):
        _from_to(char, "location", i, f0, end, p[i], interp="LINEAR")
    swing = math.degrees(math.asin(min(0.95, dist / steps / (2.0 * leg_len)))) if dist > 0.05 else 12.0
    swing = max(12.0, min(leg_deg, swing))
    arm_swing = arm_deg * swing / leg_deg
    n, last = steps, None
    for i in range(n + 1):
        f = int(round(f0 + (end - f0) * i / n))
        if f == last:
            continue
        s = 0 if i in (0, n) else (1 if i % 2 else -1)
        for leg, sign in ((leg_l, 1), (leg_r, -1)):
            th = math.radians(swing) * s * sign
            if i == 0:
                _hold(leg, "rotation_euler", 0, f)
                _hold(leg, "location", 2, f)
            else:
                _setk(leg, "rotation_euler", 0, th, f)
                _setk(leg, "location", 2, HIP_Z + _leg_lift(th), f)
        if arms:
            for arm, sign in ((arm_l, -1), (arm_r, 1)):
                if i == 0:
                    _hold(arm, "rotation_euler", 0, f)
                    _hold(arm, "rotation_euler", 1, f)
                else:
                    _setk(arm, "rotation_euler", 0, math.radians(arm_swing) * s * sign, f)
                    _setk(arm, "rotation_euler", 1, 0.0, f)
        if i == 0:
            _hold(body, "location", 2, f)
            _hold(body, "rotation_euler", 0, f)
        else:
            _setk(body, "location", 2, HIP_Z, f)
            _setk(body, "rotation_euler", 0, 0.0 if i == n else math.radians(lean_deg), f)
            if last is not None and f - last >= 2:
                _setk(body, "location", 2, HIP_Z + bob, (f + last) // 2)
        last = f
    if f1 - end >= 12:
        idle(char, end + 1, f1)
    return end


def walk_to(char, f0, f1, point, arms=True):
    """Walks to a point (x, y): turns to face it, brisk steps (4 a second), arms and legs swing about 35 degrees,
    the body lifts a little each step. Arrives early and stands if the shot is long. Returns the arrival frame."""
    return _travel(char, f0, f1, point, 35, 34, 0.028, 3, 12, arms=arms)


def run_to(char, f0, f1, point, arms=True):
    """Runs to a point (x, y): 6 steps a second, big swings (legs 50, arms 60 degrees), forward lean, bounce."""
    return _travel(char, f0, f1, point, 50, 60, 0.06, 12, 8, arms=arms)


def face_to(char, f0, f1, target):
    """Turns the whole character to look at a point or an object."""
    h = _heading(char, f0, _point(target))
    _from_to(char, "rotation_euler", 2, f0, f1, h)


def turn_head(char, f0, f1, angle=45, nod=0):
    """Turns the head to `angle` degrees (+ = to its left, 0 = straight) and nods it `nod` degrees (+ = down)."""
    head = part(char, "head")
    _from_to(head, "rotation_euler", 2, f0, f1, math.radians(angle))
    _from_to(head, "rotation_euler", 0, f0, f1, math.radians(nod))


def raise_arms(char, f0, f1, amount=1.0):
    """Raises both arms up over the head (amount 1) or part of the way (0.5 = straight forward). 0 lowers them."""
    for key, sx in (("arm.L", 1), ("arm.R", -1)):
        arm = part(char, key)
        _from_to(arm, "rotation_euler", 0, f0, f1, math.radians(-168 * amount))
        _from_to(arm, "rotation_euler", 1, f0, f1, math.radians(-10 * sx * amount))


def point_at(char, f0, f1, target=None, arm="R"):
    """Points one arm forward. With a target (point or object) the character first turns to it."""
    a = part(char, "arm." + arm)
    reach = min(f1, f0 + 8)
    pitch = -90.0
    if target is not None:
        t = _point(target, z=0.9 * char.scale[0])
        face_to(char, f0, min(f1, f0 + 5), t)
        x0 = _value_at(char, "location", 0, f0, char.location[0])
        y0 = _value_at(char, "location", 1, f0, char.location[1])
        z0 = _value_at(char, "location", 2, f0, char.location[2])
        d = max(0.2, math.hypot(t.x - x0, t.y - y0))
        pitch = -90.0 - math.degrees(math.atan2(t.z - (z0 + 0.9 * char.scale[0]), d))
    _from_to(a, "rotation_euler", 0, f0, reach, math.radians(pitch))
    _setk(a, "rotation_euler", 0, math.radians(pitch), f1)


def rest(char, f0, f1):
    """Brings arms, legs, head and body softly back to standing straight."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    for ob in (body, head, arm_l, arm_r, leg_l, leg_r):
        for i in range(3):
            _from_to(ob, "rotation_euler", i, f0, f1, 0.0)
    for ob in (body, leg_l, leg_r):
        _from_to(ob, "location", 2, f0, f1, HIP_Z)


def sit_down(char, f0, f1, seat=0.0):
    """Sits down: legs go forward, hips go down to the seat height (0 = on the ground, 0.26 = a kit chair)."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    _sit_move(char, f0, f1, math.radians(-90), seat / max(0.001, char.scale[0]) + 0.108)
    for arm in (arm_l, arm_r):
        _from_to(arm, "rotation_euler", 0, f0, f1, math.radians(-28))


def _hip_floor(theta):
    """The lowest the hips may be with the legs turned by theta, so no shoe goes under the ground."""
    pts = ((-0.17, -HIP_Z), (0.105, -HIP_Z), (0.10, 0.0), (-0.10, 0.0))
    return -min(y * math.sin(theta) + z * math.cos(theta) for y, z in pts)


def _sit_move(char, f0, f1, a1, z1):
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    a0 = _value_at(leg_l, "rotation_euler", 0, f0, leg_l.rotation_euler[0])
    z0 = _value_at(body, "location", 2, f0, body.location[2])
    n = max(1, min(4, (f1 - f0) // 2))
    for i in range(n + 1):
        t = i / n
        s = t * t * (3 - 2 * t)
        f = int(round(f0 + (f1 - f0) * t))
        a = a0 + (a1 - a0) * s
        z = z0 if i == 0 else (z1 if i == n else max(z0 + (z1 - z0) * s, _hip_floor(a) + 0.004))
        for ob in (body, leg_l, leg_r):
            _setk(ob, "location", 2, z, f)
        for leg in (leg_l, leg_r):
            _setk(leg, "rotation_euler", 0, a, f)


def stand_up(char, f0, f1):
    """Stands up again from sitting."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    _sit_move(char, f0, f1, 0.0, HIP_Z)
    for ob in (arm_l, arm_r):
        _from_to(ob, "rotation_euler", 0, f0, f1, 0.0)


def fall_over(char, f0, f1, back=True):
    """Falls flat: on its back (back=True) or on its face. The figure ends lying on the ground, not in it."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    size = char.scale[0]
    end = math.radians(-90 if back else 90)
    z0 = _from_to(char, "location", 2, f0, f1, 0.0)
    _setk(char, "location", 2, z0 + (0.20 if back else 0.19) * size, f1)
    _from_to(char, "rotation_euler", 0, f0, f1, end)
    mid = f0 + int((f1 - f0) * 0.55)
    if f0 < mid < f1:
        _setk(char, "rotation_euler", 0, end * 0.28, mid)        # slow first, then fast
        _setk(char, "location", 2, z0 + 0.05 * size, mid)
    for arm in (arm_l, arm_r):
        _from_to(arm, "rotation_euler", 0, f0, f1, math.radians(-150 if back else -165))


def get_up(char, f0, f1):
    """Gets up again after fall_over."""
    cur = _from_to(char, "rotation_euler", 0, f0, f1, 0.0)
    z = _value_at(char, "location", 2, f0, char.location[2])
    _from_to(char, "location", 2, f0, f1, z - (0.20 if cur < 0 else 0.19) * char.scale[0])
    for key in ("arm.L", "arm.R"):
        _from_to(part(char, key), "rotation_euler", 0, f0, f1, 0.0)


def jump(char, f0, f1, height=0.45):
    """Jumps on the spot: arms fly up, lands softly on the same ground."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    mid = (f0 + f1) // 2
    z0 = _from_to(char, "location", 2, f0, f1, 0.0)
    _setk(char, "location", 2, z0, f1)
    if f0 < mid < f1:
        _setk(char, "location", 2, z0 + height, mid)
    for arm in (arm_l, arm_r):
        a0 = _from_to(arm, "rotation_euler", 0, f0, f1, 0.0)
        _setk(arm, "rotation_euler", 0, a0, f1)
        if f0 < mid < f1:
            _setk(arm, "rotation_euler", 0, math.radians(-150), mid)
    for leg, sign in ((leg_l, 1), (leg_r, -1)):
        _from_to(leg, "rotation_euler", 0, f0, f1, 0.0)
        if f0 < mid < f1:
            _setk(leg, "rotation_euler", 0, math.radians(-18 * sign), mid)


def _attach(char, thing, frame, point="hold"):
    """From `frame` on, the thing sits in the character's hands (a constraint switched on with a jump)."""
    hold = part(char, point)
    name = "KIT_hold_" + char.name
    con = thing.constraints.get(name)
    if con is None:
        con = thing.constraints.new("COPY_LOCATION")
        con.name = name
        con.target = hold
        con.influence = 0.0
        if frame > 1:
            _key(thing, 'constraints["%s"].influence' % name, max(0, frame - 1), interp="CONSTANT")
    con.influence = 1.0
    _key(thing, 'constraints["%s"].influence' % name, frame, interp="CONSTANT")


def let_go(char, thing, frame, at=None):
    """The character stops holding the thing on `frame`. It lands at `at` (x, y) or just in front of the feet."""
    name = "KIT_hold_" + char.name
    con = thing.constraints.get(name)
    if con is not None:
        con.influence = 0.0
        _key(thing, 'constraints["%s"].influence' % name, frame, interp="CONSTANT")
    if at is None:
        x = _value_at(char, "location", 0, frame, char.location[0])
        y = _value_at(char, "location", 1, frame, char.location[1])
        h = _value_at(char, "rotation_euler", 2, frame, char.rotation_euler[2])
        at = (x + math.sin(h) * 0.45, y - math.cos(h) * 0.45)
    p = _point(at, z=thing.location[2])
    for i in range(3):
        if frame > 1:
            _hold(thing, "location", i, frame - 1, interp="CONSTANT")
        _setk(thing, "location", i, p[i], frame, interp="CONSTANT")


def pick_up(char, f0, f1, thing=None):
    """Bends down and comes back up with both arms forward. With a thing, it is in the hands from the middle frame."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    mid = (f0 + f1) // 2
    _from_to(body, "rotation_euler", 0, f0, f1, 0.0)
    if f0 < mid < f1:
        _setk(body, "rotation_euler", 0, math.radians(58), mid)
    for arm in (arm_l, arm_r):
        _from_to(arm, "rotation_euler", 0, f0, f1, math.radians(-52))
        if f0 < mid < f1:
            _setk(arm, "rotation_euler", 0, math.radians(-78), mid)
    if thing is not None:
        _attach(char, thing, mid)


PROP_KINDS = ("ball", "controller", "phone", "cup")
PROP_HOLD = {"ball": ("hand", 1), "cup": ("hand", 1), "phone": ("hand", 1), "controller": ("hold", 2)}   # point, hands


def story_prop(kind, collection, name="prop"):
    """A small thing a person holds in a line of the story: ball, controller, phone or cup."""
    if kind not in PROP_KINDS:
        raise ValueError("unknown prop %r (use %s)" % (kind, ", ".join(PROP_KINDS)))
    b = Build()
    if kind == "ball":
        r = 0.135
        b.ball(r, (0, 0, 0), mat("#e8731a", rough=0.7), seg=14)
        for rot in ((90, 0, 0), (0, 90, 0), (0, 0, 0)):
            b.cyl(r * 1.004, 0.012, (0, 0, 0), "#3a1f10", rot=rot, seg=20)
    elif kind == "controller":
        b.box((0.27, 0.11, 0.05), (0, 0, 0), "#23252b", bevel=0.02)
        for sx in (-1, 1):
            b.box((0.085, 0.115, 0.075), (sx * 0.115, 0, -0.012), "#23252b", bevel=0.03)
            b.cyl(0.02, 0.02, (sx * 0.06, 0, 0.03), "white", seg=10)
    elif kind == "phone":
        b.box((0.10, 0.014, 0.19), (0, 0, 0), "#17181c", bevel=0.012)
        b.box((0.086, 0.004, 0.17), (0, -0.008, 0), mat("#8fd3ff", emit=0.6), bevel=0.004)
    elif kind == "cup":
        b.cyl(0.068, 0.15, (0, 0, 0), "#f2f2ee", radius2=0.055, seg=14)
        b.cyl(0.06, 0.014, (0, 0, 0.068), "#6b3f22", seg=14)
    ob = b.finish("%s.%s" % (name, kind), collection=collection)
    ob["kit_part"] = "prop"
    ob["kit_prop"] = kind
    return ob


def hold_prop(char, thing, f0, f1):
    """From frame f0 to f1 the person holds the prop (one hand low at the side, or both arms forward) and it shows only then."""
    kind = thing["kit_prop"]
    point, hands = PROP_HOLD[kind]
    s = char.scale[0]
    thing.scale = (s, s, s)
    if kind == "controller":
        thing.rotation_euler = (math.radians(-62), 0, 0)         # the buttons face the camera
    elif kind == "phone":
        thing.rotation_euler = (math.radians(-15), 0, 0)
    show(thing, f0, f1)
    char["kit_holds"] = list(char.get("kit_holds", [])) + [f0, f1]   # the camera keeps the prop in the picture
    own = next((o for o in char.children_recursive if o.get("kit_part") == "item" and o.get("kit_item") not in ("hat", "sunglasses")), None)
    if own is not None:                                   # their own hand item (umbrella, cane ...) is put away meanwhile
        for ob in [own] + list(own.children_recursive):
            for f, hidden in ((f0 - 1, False), (f0, True), (f1 + 1, False)):
                if f < 0:
                    continue
                ob.hide_render = hidden
                ob.hide_viewport = hidden
                _key(ob, "hide_render", f, interp="CONSTANT")
                _key(ob, "hide_viewport", f, interp="CONSTANT")
    _attach(char, thing, f0, point)
    if hands == 2:
        keys = (("arm.L", -63), ("arm.R", -63))
    else:
        keys = (("arm.R", -24 if kind == "ball" else -58),)
    for key, deg in keys:
        arm = part(char, key)
        _from_to(arm, "rotation_euler", 0, f0, min(f1, f0 + 6), math.radians(deg))
        _setk(arm, "rotation_euler", 0, math.radians(deg), f1)
        _setk(arm, "rotation_euler", 0, 0.0, f1 + 5)
    if hands == 1 and kind != "ball":                       # swing the hand in front of the chest, where the camera sees it
        arm = part(char, "arm.R")
        _from_to(arm, "rotation_euler", 2, f0, min(f1, f0 + 6), math.radians(30))
        _setk(arm, "rotation_euler", 2, math.radians(30), f1)
        _setk(arm, "rotation_euler", 2, 0.0, f1 + 5)


def carry(char, f0, f1, thing=None):
    """Holds both arms forward from f0 to f1, as if carrying. With a thing, it rides in the hands."""
    for key in ("arm.L", "arm.R"):
        arm = part(char, key)
        _from_to(arm, "rotation_euler", 0, f0, min(f1, f0 + 6), math.radians(-52))
        _setk(arm, "rotation_euler", 0, math.radians(-52), f1)
    if thing is not None:
        _attach(char, thing, f0)


def push(char, f0, f1, thing=None, to=None):
    """Leans forward with both arms out and walks to `to` (x, y). A thing given here slides along in front."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    for arm in (arm_l, arm_r):
        _from_to(arm, "rotation_euler", 0, f0, min(f1, f0 + 5), math.radians(-82))
        _setk(arm, "rotation_euler", 0, math.radians(-82), f1)
    if to is None:
        _from_to(body, "rotation_euler", 0, f0, min(f1, f0 + 5), math.radians(12))
        _setk(body, "rotation_euler", 0, math.radians(12), f1)
        return
    x0 = _value_at(char, "location", 0, f0, char.location[0])
    y0 = _value_at(char, "location", 1, f0, char.location[1])
    p = _point(to)
    _travel(char, f0, f1, p, 26, 0, 0.015, 14, 14, arms=False)
    if thing is not None:
        for i, d in ((0, p.x - x0), (1, p.y - y0)):
            cur = _value_at(thing, "location", i, f0, thing.location[i])
            _from_to(thing, "location", i, f0, f1, cur + d)


def hum(char, f0, f1):
    """Humming: the body sways a little from side to side and the head tips the other way."""
    body, head = part(char, "body"), part(char, "head")
    _hold(body, "rotation_euler", 1, f0)
    _hold(head, "rotation_euler", 1, f0)
    f, s = f0 + 10, 1
    while f < f1 - 4:
        _setk(body, "rotation_euler", 1, math.radians(4.5 * s), f)
        _setk(head, "rotation_euler", 1, math.radians(-6 * s), f)
        f += 12
        s = -s
    _setk(body, "rotation_euler", 1, 0.0, f1)
    _setk(head, "rotation_euler", 1, 0.0, f1)


def wave(char, f0, f1, arm="L"):
    """Lifts one arm out to the side and waves it, then lowers it again."""
    a = part(char, "arm." + arm)
    sx = 1 if arm == "L" else -1
    up = min(f1, f0 + 7)
    _from_to(a, "rotation_euler", 1, f0, up, math.radians(-150 * sx))
    f, s = up + 4, 1
    while f < f1 - 7:
        _setk(a, "rotation_euler", 1, math.radians((-150 + 22 * s) * sx), f)
        f += 4
        s = -s
    if f1 - 7 > up:
        _setk(a, "rotation_euler", 1, math.radians(-150 * sx), f1 - 7)
    _setk(a, "rotation_euler", 1, 0.0, f1)


def _mouth_at(char, frame):
    best, best_s = "line", -1.0
    for m in MOUTHS:
        ob = part(char, "mouth." + m)
        s = _value_at(ob, "scale", 0, frame, ob.scale[0])
        if s > best_s:
            best, best_s = m, s
    return best


def _show_mouth(char, mname, frame, scale=(1.0, 1.0, 1.0)):
    for m in MOUTHS:
        ob = part(char, "mouth." + m)
        ob.scale = scale if m == mname else (HIDE, HIDE, HIDE)
        _key(ob, "scale", frame, interp="CONSTANT")


def talk(char, f0, f1):
    """A talking mouth from f0 to f1: it opens and closes every few frames, then goes back to what it was."""
    before = _mouth_at(char, f0 - 1)
    if f0 > 1:
        _show_mouth(char, before, f0 - 1)
    closed = "line" if before == "open" else before
    f, i = f0, 0
    while f < f1:
        if i % 2 == 0:
            _show_mouth(char, "open", f, (0.8, 1.0, 0.55 if i % 4 else 0.8))
        else:
            _show_mouth(char, closed, f)
        f += 5
        i += 1
    _show_mouth(char, before, f1)


def narrate(char, f0, f1):
    """The story is told in the hero's voice, so while it plays the hero's mouth moves with it (about 4 changes
    a second): the mouth of the face it has, a small open mouth, a big open mouth, now and then a smile.
    The face it had comes back at f1. Call it in every shot where the hero's face is seen."""
    rnd = random.Random("narrate-%s-%d" % (char.name, f0))
    plan, f = [], f0
    while f < f1 - 3:
        plan.append(f)
        f += rnd.randint(4, 7)
    bases = {g: _mouth_at(char, g) for g in plan + [f1]}
    for i, g in enumerate(plan):
        base = bases[g]
        if base == "open":                       # a shocked face keeps its open mouth, only its size moves
            _show_mouth(char, "open", g, (1.0, 1.0, 1.0 if i % 2 else 0.7))
            continue
        pick = i % 4
        if pick == 1:
            _show_mouth(char, "open", g, (0.7, 1.0, 0.5))
        elif pick == 3:
            _show_mouth(char, "open", g, (0.85, 1.0, 0.8) if rnd.random() < 0.7 else (0.6, 1.0, 0.35))
        else:
            _show_mouth(char, base, g)
    _show_mouth(char, bases[f1], f1)


def sing(char, f0, f1):
    """A singing mouth from f0 to f1: wide open, pulsing, then back to what it was."""
    before = _mouth_at(char, f0 - 1)
    if f0 > 1:
        _show_mouth(char, before, f0 - 1)
    f, i = f0, 0
    while f < f1:
        _show_mouth(char, "open", f, (1.0, 1.0, 1.15) if i % 2 == 0 else (0.85, 1.0, 0.7))
        f += 5
        i += 1
    _show_mouth(char, before, f1)


def _blink(char, frame):
    for side in ("L", "R"):
        eye = part(char, "eye." + side)
        busy = False
        for fc in _fcurves(eye):
            if fc.data_path == "scale":
                for kp in fc.keyframe_points:
                    if frame - 1 <= kp.co[0] <= frame + 4:
                        busy = True
        if busy:
            continue
        sx = _value_at(eye, "scale", 0, frame - 1, eye.scale[0])
        sz = _value_at(eye, "scale", 2, frame - 1, eye.scale[2])
        for f, z in ((frame - 1, sz), (frame, sz * 0.08), (frame + 3, sz)):
            eye.scale = (sx, 1.0, z)
            _key(eye, "scale", f, interp="CONSTANT")


def idle(char, f0, f1, blink_only=False):
    """Keeps a character alive from f0 to f1: it blinks, breathes, shifts its weight, lets its arms sway and
    looks around a little. Nobody is ever frozen."""
    rnd = random.Random("%s-%d" % (char.name, f0))
    f = f0 + rnd.randint(6, 22)
    while f + 4 <= f1:
        _blink(char, f)
        f += rnd.randint(38, 80)
    if blink_only:
        return
    body, head, arm_l, arm_r = part(char, "body"), part(char, "head"), part(char, "arm.L"), part(char, "arm.R")
    _hold(body, "rotation_euler", 1, f0)
    _hold(head, "rotation_euler", 2, f0)
    _hold(head, "rotation_euler", 0, f0)
    for arm in (arm_l, arm_r):
        _hold(arm, "rotation_euler", 1, f0)
    f, s = f0 + rnd.randint(8, 14), rnd.choice((-1, 1))
    while f < f1 - 6:
        _setk(body, "rotation_euler", 1, math.radians(3.0 * s), f)
        _setk(head, "rotation_euler", 2, math.radians(rnd.uniform(6, 14) * s), f)
        _setk(head, "rotation_euler", 0, math.radians(rnd.uniform(-4, 5)), f)
        _setk(arm_l, "rotation_euler", 1, math.radians(rnd.uniform(2, 6)), f)
        _setk(arm_r, "rotation_euler", 1, math.radians(-rnd.uniform(2, 6)), f)
        f += rnd.randint(18, 28)
        s = -s
    _setk(body, "rotation_euler", 1, 0.0, f1)
    _setk(head, "rotation_euler", 2, 0.0, f1)
    _setk(head, "rotation_euler", 0, 0.0, f1)
    for arm in (arm_l, arm_r):
        _setk(arm, "rotation_euler", 1, 0.0, f1)


def spot_point(place, spot=None):
    """Where a spot is. place + spot are names (see load_series), or `place` is a point / object itself."""
    if not isinstance(place, str):
        return _point(place)
    want_p = place.strip().lower()
    want_s = (spot or "centre").strip().lower()
    for o in bpy.data.objects:
        if o.get("kit_spot") is not None and str(o.get("kit_place", "")).lower() == want_p and str(o["kit_spot"]).lower() == want_s:
            return o.matrix_world.translation.copy()
    raise KeyError("no spot %r in place %r" % (spot, place))


def fresh_pose(char, frame):
    """On `frame` the character stands straight again (arms down, legs straight, hips at their height), as a JUMP.
    Every cut where a character jumps to a new place calls this, so no sitting, raised arm or half step
    from an earlier shot carries over into the new one."""
    body, head, arm_l, arm_r, leg_l, leg_r = _limbs(char)
    rest_vals = [(ob, "rotation_euler", i, 0.0) for ob in (body, head, arm_l, arm_r, leg_l, leg_r) for i in range(3)]
    rest_vals += [(ob, "location", 2, HIP_Z) for ob in (body, leg_l, leg_r)]
    for ob, path, i, v in rest_vals:
        if ob is None:
            continue
        if frame > 1:
            _hold(ob, path, i, frame - 1, interp="CONSTANT")
        _setk(ob, path, i, v, frame)


def put(char, place, spot=None, frame=1, offset=(0.0, 0.0), facing=None):
    """The character JUMPS to a spot on that frame (no sliding). offset = metres from the spot (x, y).
    facing = degrees: 0 looks at the camera side (-Y), 90 looks to +X, 180 looks away."""
    p = spot_point(place, spot)
    target = (p.x + offset[0], p.y + offset[1], p.z)
    fresh_pose(char, frame)
    for i in range(3):
        if frame > 1:
            _hold(char, "location", i, frame - 1, interp="CONSTANT")
        _setk(char, "location", i, target[i], frame, interp="CONSTANT")
    if facing is not None:
        if frame > 1:
            _hold(char, "rotation_euler", 2, frame - 1, interp="CONSTANT")
        _setk(char, "rotation_euler", 2, math.radians(facing), frame, interp="CONSTANT")
    return Vector(target)


def show(thing, first, last):
    """The thing (and everything under it) is visible only from frame `first` to frame `last`."""
    obs = [thing] + list(thing.children_recursive)
    for ob in obs:
        steps = [(first, False), (last + 1, True)]
        if first > 0 and not _fcurves_for(ob, "hide_render"):
            steps.insert(0, (0, True))
        for f, hidden in steps:
            ob.hide_render = hidden
            ob.hide_viewport = hidden
            _key(ob, "hide_render", f, interp="CONSTANT")
            _key(ob, "hide_viewport", f, interp="CONSTANT")


def _fcurves_for(ob, path):
    return [fc for fc in _fcurves(ob) if fc.data_path == path]


# ----------------------------------------------------------------------------
# pictures (small test renders)
# ----------------------------------------------------------------------------
def snap(path, camera=None, frame=None, size=(540, 960)):
    """Renders one still picture to `path` (PNG). Returns the name of the camera the render REALLY used
    (a timeline marker bound to a camera wins over the camera you pick, so always read this)."""
    scene = bpy.context.scene
    r = scene.render
    keep = (r.resolution_x, r.resolution_y, r.resolution_percentage, r.filepath, scene.frame_current, scene.camera)
    if frame is not None:
        scene.frame_set(int(frame))
    if camera is not None:
        scene.camera = camera
    r.resolution_x, r.resolution_y, r.resolution_percentage = int(size[0]), int(size[1]), 100
    r.filepath = path
    bpy.ops.render.render(write_still=True)
    used = scene.camera.name if scene.camera else None
    r.resolution_x, r.resolution_y, r.resolution_percentage, r.filepath = keep[0], keep[1], keep[2], keep[3]
    scene.frame_set(keep[4])
    scene.camera = keep[5]
    return used


def sheet(paths, out_path, cols=3):
    """Puts small pictures (all the same size) side by side in one PNG, left to right, top to bottom."""
    import numpy as np
    tiles = []
    for p in paths:
        img = bpy.data.images.load(p, check_existing=False)
        w, h = img.size
        px = np.empty(w * h * 4, dtype=np.float32)
        img.pixels.foreach_get(px)
        tiles.append(px.reshape(h, w, 4))
        bpy.data.images.remove(img)
    h, w = tiles[0].shape[:2]
    rows = (len(tiles) + cols - 1) // cols
    big = np.ones((rows * h, cols * w, 4), dtype=np.float32)
    for i, t in enumerate(tiles):
        r, c = divmod(i, cols)
        y0 = (rows - 1 - r) * h                      # Blender pictures start at the bottom row
        big[y0:y0 + h, c * w:(c + 1) * w, :] = t
    out = bpy.data.images.new("KIT_sheet", cols * w, rows * h, alpha=False)
    out.pixels.foreach_set(big.ravel())
    out.filepath_raw = out_path
    out.file_format = "PNG"
    out.save()
    bpy.data.images.remove(out)
    return out_path


# ----------------------------------------------------------------------------
# STEP 4 - PLACE PIECES   (every piece: ONE object, origin on the ground, front faces -Y)
# ----------------------------------------------------------------------------
FLAT_WORLD = True


def brick_mat(colour="brick", floor=False, brick=(0.5, 0.25)):
    """FLAT colour (the reference Short has no brick or paving pattern). Set FLAT_WORLD = False for the drawn pattern."""
    if FLAT_WORLD:
        return mat(shade(colour, 0.92) if floor else colour, rough=0.9)
    key = "KIT_brick_%s_%s_%g" % (_hex(colour), "f" if floor else "w", brick[0])
    m = bpy.data.materials.get(key)
    if m is not None:
        return m
    m = bpy.data.materials.new(key)
    try:
        m.use_nodes = True
    except Exception:
        pass
    nt = m.node_tree
    bsdf = _node(nt, "BSDF_PRINCIPLED")
    tex = nt.nodes.new("ShaderNodeTexBrick")
    co = nt.nodes.new("ShaderNodeTexCoord")
    obj_out = next(o for o in co.outputs if o.identifier == "Object")
    if floor:
        nt.links.new(obj_out, tex.inputs[0])
    else:
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        add = nt.nodes.new("ShaderNodeMath")
        comb = nt.nodes.new("ShaderNodeCombineXYZ")
        nt.links.new(obj_out, sep.inputs[0])
        nt.links.new(sep.outputs[0], add.inputs[0])
        nt.links.new(sep.outputs[1], add.inputs[1])
        nt.links.new(add.outputs[0], comb.inputs[0])
        nt.links.new(sep.outputs[2], comb.inputs[1])
        nt.links.new(comb.outputs[0], tex.inputs[0])
    for ident, val in (("Color1", col(colour)), ("Color2", col(shade(colour, 0.86))), ("Mortar", col(shade(colour, 0.55))),
                       ("Scale", 1.0), ("Mortar Size", 0.018), ("Brick Width", brick[0]), ("Row Height", brick[1])):
        s = _inp(tex, ident)
        if s is not None:
            s.default_value = val
    nt.links.new(tex.outputs[0], _inp(bsdf, "Base Color"))
    _inp(bsdf, "Roughness").default_value = 0.8
    c = col(colour)
    m.diffuse_color = (c[0], c[1], c[2], 1.0)
    return m


def _place(b, name, loc, rot, collection, weighted=True):
    ob = b.finish(name, loc=loc, collection=collection, weighted=weighted)
    ob.rotation_euler = (0, 0, math.radians(rot))
    ob["kit_piece"] = name
    return ob


def _prism(b, w, d, h, loc, m):
    """A roof shape: a triangle roof with its ridge along X."""
    tmp = bmesh.new()
    v = [tmp.verts.new(p) for p in ((-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0),
                                    (-w / 2, 0, h), (w / 2, 0, h))]
    for idx in ((0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (3, 2, 1, 0)):
        tmp.faces.new([v[i] for i in idx])
    bmesh.ops.recalc_face_normals(tmp, faces=tmp.faces[:])
    b._merge(tmp, m, loc, None, flat=True)


def _window(b, x, y, z, w, h, frame="#f4f4f0", glass="#8fd0f0", lit=False, axis="y"):
    """A window with a frame and a cross, on a wall that faces -Y (axis 'y') or +-X (axis 'x')."""
    g = mat("#ffd978", emit=1.1) if lit else mat(glass, rough=0.15)
    if axis == "y":
        b.box((w + 0.12, 0.06, h + 0.12), (x, y, z), frame, bevel=0.01, seg=1)
        b.box((w, 0.07, h), (x, y - 0.005, z), g, bevel=0)
        b.box((0.04, 0.08, h), (x, y - 0.01, z), frame, bevel=0)
        b.box((w, 0.08, 0.04), (x, y - 0.01, z), frame, bevel=0)
        b.box((w + 0.22, 0.12, 0.05), (x, y - 0.03, z - h / 2 - 0.07), frame, bevel=0.01, seg=1)
    else:
        b.box((0.06, w + 0.12, h + 0.12), (x, y, z), frame, bevel=0.01, seg=1)
        b.box((0.07, w, h), (x, y, z), g, bevel=0)
        b.box((0.08, 0.04, h), (x, y, z), frame, bevel=0)
        b.box((0.08, w, 0.04), (x, y, z), frame, bevel=0)


def _door_on(b, x, y, z, w=0.9, h=1.9, colour="#7a4a2b", frame="#f4f4f0"):
    b.box((w + 0.16, 0.07, h + 0.08), (x, y, z + h / 2 + 0.04), frame, bevel=0.01, seg=1)
    b.box((w, 0.09, h), (x, y - 0.01, z + h / 2), colour, bevel=0.015)
    for dz in (0.28, 0.72):
        b.box((w * 0.66, 0.1, h * 0.3), (x, y - 0.015, z + h * dz), shade(colour, 0.82), bevel=0.012)
    b.ball(0.045, (x + w * 0.36, y - 0.08, z + h * 0.48), "#e2b93b", seg=8)
    b.box((w + 0.3, 0.3, 0.08), (x, y - 0.13, z + 0.04), "stone", bevel=0.01, seg=1)


def ground(loc=(0, 0, 0), size=(24, 24), colour="grass", patches=16, seed=1, paved=False, collection=None, name="ground"):
    """Flat ground with soft patches. paved=True draws paving stones. size = (x, y) metres."""
    rnd = random.Random(seed)
    b = Build()
    m = brick_mat(colour, floor=True, brick=(0.9, 0.45)) if paved else mat(colour, rough=0.9)
    b.box((size[0], size[1], 0.4), (0, 0, -0.2), m, bevel=0)
    for i in range(patches):
        r = rnd.uniform(0.5, 1.6)
        x, y = rnd.uniform(-size[0] / 2 + r, size[0] / 2 - r), rnd.uniform(-size[1] / 2 + r, size[1] / 2 - r)
        b.cyl(r, 0.012, (x, y, 0.004 + i * 0.0004), mat(shade(colour, rnd.choice((0.9, 0.94, 1.1, 1.16))), rough=0.9), seg=16)
    return _place(b, name, loc, 0, collection, weighted=False)


def scatter(loc=(0, 0, 0), size=(10, 10), kind="both", count=40, seed=1, keep_clear=None, collection=None):
    """Small stones and / or grass tufts spread on the ground. kind: stones, grass or both.
    keep_clear = (x, y, radius) around a spot (relative to loc) that stays empty."""
    rnd = random.Random(seed)
    b = Build()
    for i in range(count):
        x, y = rnd.uniform(-size[0] / 2, size[0] / 2), rnd.uniform(-size[1] / 2, size[1] / 2)
        if keep_clear and math.hypot(x - keep_clear[0], y - keep_clear[1]) < keep_clear[2]:
            continue
        stone = kind == "stones" or (kind == "both" and i % 2 == 0)
        if stone:
            s = rnd.uniform(0.07, 0.2)
            b.box((s, s * rnd.uniform(0.7, 1.2), s * 0.6), (x, y, s * 0.25), shade("stone", rnd.uniform(0.75, 1.15)),
                  rot=(rnd.uniform(-10, 10), rnd.uniform(-10, 10), rnd.uniform(0, 90)), bevel=s * 0.2, seg=1)
        else:
            g = shade("grass", rnd.uniform(0.7, 1.0))
            for k in range(3):
                b.box((0.035, 0.035, rnd.uniform(0.12, 0.26)), (x + (k - 1) * 0.04, y + rnd.uniform(-0.02, 0.02), 0.09), g,
                      rot=(rnd.uniform(-18, 18), (k - 1) * 20, 0), bevel=0, taper=0.3)
            if i % 5 == 0:
                b.ball(0.035, (x, y + 0.03, 0.2), rnd.choice(("#ffd84a", "#ff8fb1", "#ffffff")), seg=6)
    return _place(b, "scatter", loc, 0, collection, weighted=False)


def road(loc=(0, 0, 0), length=24, width=5, rot=0, colour="#565a63", lines=True, collection=None):
    """A road along X (turn it with rot). Dashed middle line and kerbs."""
    b = Build()
    b.box((length, width, 0.05), (0, 0, 0.012), mat(colour, rough=0.85), bevel=0)
    for sy in (-1, 1):
        b.box((length, 0.22, 0.14), (0, sy * (width / 2 + 0.11), 0.05), "#c9ccd2", bevel=0.02, seg=1)
    if lines:
        n = int(length // 2.4)
        for i in range(n):
            b.box((1.2, 0.14, 0.012), (-length / 2 + 1.2 + i * 2.4, 0, 0.042), "#f3e7c9", bevel=0)
    return _place(b, "road", loc, rot, collection, weighted=False)


def house(loc=(0, 0, 0), size=(4.5, 3.6, 3.0), colour="cream", roof="#c9523d", brick=False, door=True, windows=2,
          lit=False, sign_board=None, awning=None, rot=0, collection=None, name="house"):
    """A board house (brick=True: a brick house) with a roof, board lines, window frames and a door.
    awning = a colour gives a striped shop awning over the front."""
    w, d, h = size
    b = Build()
    wall = brick_mat(colour) if brick else mat(colour, rough=0.8)
    b.box((w, d, h), (0, 0, h / 2), wall, bevel=0.03, seg=1)
    b.box((w + 0.1, d + 0.1, 0.25), (0, 0, 0.125), shade(colour, 0.7), bevel=0.02, seg=1)
    if not brick:
        z = 0.5
        while z < h - 0.1:
            b.box((w + 0.03, d + 0.03, 0.025), (0, 0, z), shade(colour, 0.84), bevel=0)
            z += 0.32
    for sx in (-1, 1):
        b.box((0.14, 0.14, h), (sx * w / 2, -d / 2, h / 2), shade(colour, 0.75 if brick else 1.25), bevel=0.02, seg=1)
    _prism(b, w + 0.5, d + 0.6, min(1.6, w * 0.32), (0, 0, h), mat(roof, rough=0.8))
    b.box((w + 0.56, d + 0.66, 0.1), (0, 0, h + 0.02), shade(roof, 0.75), bevel=0.02, seg=1)
    b.box((0.45, 0.45, 1.0), (w * 0.28, d * 0.15, h + 0.75), shade("brick", 0.9), bevel=0.02, seg=1)
    b.box((0.55, 0.55, 0.12), (w * 0.28, d * 0.15, h + 1.28), "#4a4e57", bevel=0.02, seg=1)
    yf = -d / 2 - 0.02
    door_x = -w * 0.22 if (door and windows) else 0.0
    if door:
        _door_on(b, door_x, yf, 0.0, colour=shade(roof, 0.8))
    if windows:
        xs = [w * 0.22] if windows == 1 else [w * 0.24, -w * 0.24 if not door else None]
        for x in xs:
            if x is not None:
                _window(b, x, yf, 1.45, 0.8, 0.9, lit=lit)
        if h > 4.2:
            for x in (-w * 0.24, w * 0.24):
                _window(b, x, yf, 3.6, 0.8, 0.9, lit=lit)
        _window(b, w / 2 + 0.02, 0, 1.5, 0.8, 0.9, lit=lit, axis="x")
        _window(b, -w / 2 - 0.02, 0, 1.5, 0.8, 0.9, lit=lit, axis="x")
    if awning:
        n = max(4, int(w / 0.45))
        sw = (w * 0.9) / n
        for i in range(n):
            b.box((sw, 1.0, 0.05), (-w * 0.45 + sw * (i + 0.5), -d / 2 - 0.45, 2.45), awning if i % 2 == 0 else "#f7f3ea",
                  rot=(-16, 0, 0), bevel=0)
            b.box((sw, 0.04, 0.16), (-w * 0.45 + sw * (i + 0.5), -d / 2 - 0.93, 2.24), awning if i % 2 == 0 else "#f7f3ea", bevel=0)
    return _place(b, name, loc, rot, collection)


def tall_block(loc=(0, 0, 0), size=(5, 4, 11), colour="#c8ccd6", rows=6, cols=3, glass=False, lit=0.0, brick=False,
               seed=1, rot=0, collection=None, name="tall_block"):
    """A tall block with rows of windows. glass=True: a shiny glass tower. lit = share of windows that glow (0 to 1)."""
    rnd = random.Random(seed)
    w, d, h = size
    b = Build()
    if glass:
        wall = mat("#7fc4e6", rough=0.12, metal=0.25)
    else:
        wall = brick_mat(colour) if brick else mat(colour, rough=0.8)
    b.box((w, d, h), (0, 0, h / 2), wall, bevel=0.04, seg=1)
    b.box((w + 0.3, d + 0.3, 0.3), (0, 0, h + 0.1), shade(colour, 0.7), bevel=0.03, seg=1)
    b.box((w + 0.15, d + 0.15, 0.4), (0, 0, 0.2), shade(colour, 0.65), bevel=0.02, seg=1)
    b.box((w * 0.3, d * 0.3, 0.7), (w * 0.15, 0, h + 0.55), shade(colour, 0.8), bevel=0.03, seg=1)
    yf = -d / 2 - 0.02
    cw, rh = w / cols, (h - 1.4) / rows
    for r in range(rows):
        for c in range(cols):
            x, z = -w / 2 + cw * (c + 0.5), 1.2 + rh * (r + 0.5)
            if glass:
                b.box((cw - 0.1, 0.05, rh - 0.1), (x, yf, z), mat("#b9e6fa" if (r + c) % 2 else "#93d3f2", rough=0.08, metal=0.3), bevel=0)
            else:
                _window(b, x, yf, z, cw * 0.5, rh * 0.52, lit=rnd.random() < lit)
    if glass:
        for c in range(cols + 1):
            b.box((0.08, 0.1, h - 0.3), (-w / 2 + cw * c, yf, h / 2 + 0.2), "#e9f4fa", bevel=0)
        for r in range(rows + 1):
            b.box((w, 0.1, 0.07), (0, yf, 1.2 + rh * r), "#e9f4fa", bevel=0)
    _door_on(b, 0, yf, 0.0, w=1.1, h=1.0 if glass else 0.95, colour="#3d4756")
    return _place(b, name, loc, rot, collection)


def cloud(loc=(0, 0, 12), size=2.0, seed=1, colour="#ffffff", collection=None, name="cloud"):
    """A puffy cloud made of balls. A grey colour makes smoke."""
    rnd = random.Random(seed)
    b = Build()
    m = mat(colour, emit=0.25 if _lum(colour) > 0.8 else 0.0, rough=1.0)
    n = rnd.randint(5, 7)
    for i in range(n):
        t = (i - (n - 1) / 2) / n
        r = size * rnd.uniform(0.28, 0.46) * (1 - abs(t) * 0.7)
        b.ball(r, (t * size * 1.9, rnd.uniform(-0.2, 0.2) * size, r * 0.75 + rnd.uniform(0, 0.12) * size), m, seg=10)
    b.ball(size * 0.3, (0, 0, size * 0.1), m, scale=(2.6, 1.0, 0.5), seg=10)
    return _place(b, name, loc, 0, collection, weighted=False)


def tree(loc=(0, 0, 0), kind="tree", height=3.6, seed=1, collection=None):
    """A chunky tree, or kind="palm" for a palm."""
    rnd = random.Random(seed)
    b = Build()
    if kind == "palm":
        x, z = 0.0, 0.0
        seg_h = height / 6
        for i in range(6):
            b.box((0.3 - i * 0.02, 0.3 - i * 0.02, seg_h * 1.08), (x, 0, z + seg_h / 2), shade("#a9793f", 0.9 + (i % 2) * 0.15),
                  rot=(0, i * 3.0, 0), bevel=0.04, seg=1)
            x += math.sin(math.radians(i * 3.0)) * seg_h
            z += seg_h
        for i in range(7):
            a = i / 7 * 360 + rnd.uniform(-10, 10)
            rad = math.radians(a)
            b.box((1.7, 0.42, 0.07), (x + math.cos(rad) * 0.8, math.sin(rad) * 0.8, z - 0.12), shade("#3fae4c", rnd.uniform(0.8, 1.1)),
                  rot=(0, 20, a), bevel=0.02, seg=1)
        for i in range(3):
            b.ball(0.13, (x + math.cos(i * 2.1) * 0.2, math.sin(i * 2.1) * 0.2, z - 0.2), "#6b4226", seg=8)
    else:
        b.box((0.38, 0.38, height * 0.5), (0, 0, height * 0.25), "#8a5a33", bevel=0.05, seg=1, taper=0.75)
        for i in range(rnd.randint(5, 7)):
            s = height * rnd.uniform(0.26, 0.4)
            b.box((s, s, s * 0.85), (rnd.uniform(-0.55, 0.55) * height * 0.18 * (i > 0) * 1.6, rnd.uniform(-0.5, 0.5) * height * 0.18 * (i > 0) * 1.6,
                                     height * (0.62 + rnd.uniform(-0.08, 0.2))), shade("#44b356", rnd.uniform(0.78, 1.12)),
                  rot=(rnd.uniform(-12, 12), rnd.uniform(-12, 12), rnd.uniform(0, 90)), bevel=s * 0.22, seg=2)
    return _place(b, kind, loc, rnd.uniform(0, 360) if kind == "tree" else 0, collection)


def crate(loc=(0, 0, 0), size=0.6, colour="wood", rot=0, collection=None, name="crate"):
    """A wooden crate with planks and a frame."""
    s = size
    b = Build()
    b.box((s * 0.94, s * 0.94, s * 0.94), (0, 0, s / 2), colour, bevel=0.01, seg=1)
    f = shade(colour, 0.72)
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.box((s * 0.12, s * 0.12, s), (sx * s * 0.44, sy * s * 0.44, s / 2), f, bevel=0.008, seg=1)
        b.box((s, s * 0.12, s * 0.12), (0, sx * s * 0.44, s * 0.94), f, bevel=0.008, seg=1)
        b.box((s, s * 0.12, s * 0.12), (0, sx * s * 0.44, s * 0.06), f, bevel=0.008, seg=1)
    b.box((s * 0.1, s * 0.02, s * 1.2), (0, -s * 0.48, s / 2), f, rot=(0, 45, 0), bevel=0)
    return _place(b, name, loc, rot, collection)


def barrel(loc=(0, 0, 0), height=0.9, colour="#9a6a3a", collection=None, name="barrel"):
    """A barrel with two metal hoops."""
    b = Build()
    r = height * 0.33
    b.cyl(r, height * 0.34, (0, 0, height * 0.17), colour, radius2=r * 1.14, seg=14)
    b.cyl(r * 1.14, height * 0.34, (0, 0, height * 0.5), shade(colour, 1.08), seg=14)
    b.cyl(r * 1.14, height * 0.34, (0, 0, height * 0.83), colour, radius2=r, seg=14)
    for z in (0.3, 0.7):
        b.cyl(r * 1.17, height * 0.05, (0, 0, height * z), "#4a4e57", seg=14)
    b.cyl(r * 0.9, 0.02, (0, 0, height), shade(colour, 0.7), seg=14)
    return _place(b, name, loc, 0, collection)


def market_stand(loc=(0, 0, 0), colour="red", goods=True, width=2.4, rot=0, seed=1, collection=None, name="market_stand"):
    """A market stand with a striped roof. goods=False leaves the trays empty."""
    rnd = random.Random(seed)
    w = width
    b = Build()
    b.box((w, 1.0, 0.1), (0, 0, 0.85), "wood", bevel=0.02, seg=1)
    b.box((w - 0.1, 0.9, 0.7), (0, 0, 0.45), shade("wood", 0.8), bevel=0.02, seg=1)
    for i in range(int(w / 0.3)):
        b.box((0.02, 0.92, 0.66), (-w / 2 + 0.2 + i * 0.3, 0, 0.45), shade("wood", 0.62), bevel=0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.box((0.09, 0.09, 2.3), (sx * (w / 2 - 0.06), sy * 0.45, 1.15), shade("wood", 0.7), bevel=0.012, seg=1)
    n = max(4, int(w / 0.4))
    sw = (w + 0.3) / n
    for i in range(n):
        c = colour if i % 2 == 0 else "#f7f3ea"
        b.box((sw, 1.5, 0.05), (-(w + 0.3) / 2 + sw * (i + 0.5), -0.05, 2.38), c, rot=(-12, 0, 0), bevel=0)
        b.box((sw, 0.04, 0.18), (-(w + 0.3) / 2 + sw * (i + 0.5), -0.8, 2.14), c, bevel=0)
    for i in range(3):
        x = -w / 2 + w * (i + 0.5) / 3
        b.box((w / 3 - 0.14, 0.6, 0.12), (x, -0.1, 0.96), "#d9dde3" if not goods else shade("wood", 1.2), bevel=0.012, seg=1)
        b.box((w / 3 - 0.22, 0.5, 0.03), (x, -0.1, 1.01), "#aab2bd" if not goods else shade("wood", 0.6), bevel=0)
        if goods:
            gc = rnd.choice(("#f28a2e", "#e2423a", "#63c35a", "#f6c93b", "#8a4fd0"))
            for k in range(6):
                b.ball(0.085, (x + (k % 3 - 1) * 0.17, -0.2 + (k // 3) * 0.2, 1.08), gc, seg=8)
    return _place(b, name, loc, rot, collection)


def street_lamp(loc=(0, 0, 0), height=3.3, lit=True, colour="#2f333b", rot=0, collection=None, name="street_lamp"):
    """A street lamp with a glowing lantern (lit=False: dark)."""
    b = Build()
    b.cyl(0.16, 0.3, (0, 0, 0.15), colour, radius2=0.1, seg=10)
    b.cyl(0.06, height, (0, 0, height / 2), colour, seg=10)
    b.box((0.75, 0.07, 0.07), (0.33, 0, height - 0.05), colour, bevel=0.015, seg=1)
    b.box((0.07, 0.07, 0.3), (0.2, 0, height - 0.2), colour, rot=(0, 45, 0), bevel=0.01, seg=1)
    b.box((0.34, 0.34, 0.07), (0.66, 0, height - 0.1), colour, bevel=0.02, seg=1)
    b.box((0.26, 0.26, 0.32), (0.66, 0, height - 0.3), mat("#ffe9a0", emit=5.0 if lit else 0.0), bevel=0.03, seg=1, taper=1.25)
    b.box((0.36, 0.36, 0.05), (0.66, 0, height - 0.48), colour, bevel=0.015, seg=1)
    return _place(b, name, loc, rot, collection)


def fence(loc=(0, 0, 0), length=4.0, height=0.9, colour="#f4f4f0", rot=0, collection=None, name="fence"):
    """A picket fence along X (turn it with rot)."""
    b = Build()
    n = max(2, int(length / 0.26))
    for i in range(n + 1):
        x = -length / 2 + length * i / n
        post = i % 5 == 0
        b.box((0.13 if post else 0.09, 0.1 if post else 0.04, height * (1.12 if post else 1.0)), (x, 0, height * (0.56 if post else 0.5)),
              colour, bevel=0.02, seg=1, taper=0.6 if not post else 1.0)
    for z in (0.3, 0.72):
        b.box((length, 0.05, 0.08), (0, 0.03, height * z), shade(colour, 0.85), bevel=0)
    return _place(b, name, loc, rot, collection)


def pier(loc=(0, 0, 0), length=10.0, width=3.2, stone=False, rot=0, collection=None, name="pier"):
    """A pier that runs from loc towards +Y. stone=True: a wet stone pier with bollards."""
    b = Build()
    if stone:
        wet = mat("wetstone", rough=0.12)
        n = int(length / 1.25)
        for i in range(n):
            for j in range(3):
                b.box((width / 3 - 0.03, length / n - 0.03, 0.5), (-width / 3 + j * width / 3, length * (i + 0.5) / n, 0.2 + ((i + j) % 2) * 0.012),
                      wet if (i + j) % 3 else mat(shade("wetstone", 1.25), rough=0.1), bevel=0.03, seg=1)
        for i in range(n // 2 + 1):
            for sx in (-1, 1):
                y = 0.5 + i * (length - 1.0) / max(1, n // 2)
                b.cyl(0.14, 0.4, (sx * (width / 2 - 0.25), y, 0.65), "#2c3138", radius2=0.11, seg=10)
                b.cyl(0.17, 0.08, (sx * (width / 2 - 0.25), y, 0.87), "#2c3138", seg=10)
        b.cyl(0.6, 0.014, (0.3, length * 0.4, 0.468), mat("#8fb6d4", rough=0.02), seg=14)
        b.cyl(0.4, 0.014, (-0.6, length * 0.75, 0.468), mat("#8fb6d4", rough=0.02), seg=14)
    else:
        n = int(length / 0.34)
        for i in range(n):
            b.box((width, length / n - 0.03, 0.08), (0, length * (i + 0.5) / n, 0.42), shade("wood", 0.9 + (i % 3) * 0.08), bevel=0.01, seg=1)
        for i in range(int(length / 2.2) + 1):
            for sx in (-1, 1):
                b.cyl(0.13, 1.6, (sx * (width / 2 - 0.15), 0.3 + i * 2.2, 0.0), shade("wood", 0.6), seg=8)
    return _place(b, name, loc, rot, collection)


def boat(loc=(0, 0, 0), length=3.2, colour="#e2423a", rot=0, collection=None, name="boat"):
    """A small rowing boat with benches (its long side along X)."""
    b = Build()
    L = length
    b.box((L * 0.7, L * 0.36, 0.42), (0, 0, 0.21), colour, bevel=0.06, seg=2, taper=1.18)
    b.box((L * 0.26, L * 0.34, 0.42), (L * 0.43, 0, 0.23), colour, rot=(0, -12, 0), bevel=0.06, seg=2, taper=1.1)
    b.box((L * 0.66, L * 0.3, 0.06), (0, 0, 0.3), shade("wood", 0.85), bevel=0)
    b.box((L * 0.92, L * 0.4, 0.06), (0.05 * L, 0, 0.43), "#f7f3ea", bevel=0.02, seg=1)
    b.box((L * 0.84, L * 0.3, 0.07), (0.04 * L, 0, 0.44), shade("wood", 0.6), bevel=0)
    for x in (-0.2, 0.12):
        b.box((0.24, L * 0.34, 0.05), (x * L, 0, 0.42), "wood", bevel=0.01, seg=1)
    return _place(b, name, loc, rot, collection)


def table(loc=(0, 0, 0), size=(1.3, 0.75, 0.72), colour="wood", rot=0, collection=None, name="table"):
    """A table."""
    w, d, h = size
    b = Build()
    b.box((w, d, 0.07), (0, 0, h - 0.035), colour, bevel=0.015)
    b.box((w - 0.16, d - 0.16, 0.08), (0, 0, h - 0.11), shade(colour, 0.8), bevel=0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.box((0.08, 0.08, h - 0.07), (sx * (w / 2 - 0.08), sy * (d / 2 - 0.08), (h - 0.07) / 2), shade(colour, 0.75), bevel=0.012, seg=1)
    return _place(b, name, loc, rot, collection)


def chair(loc=(0, 0, 0), colour="wood", rot=0, collection=None, name="chair"):
    """A chair. The seat is 0.26 m high (sit_down(..., seat=0.26)). It faces -Y; turn it with rot."""
    b = Build()
    b.box((0.5, 0.5, 0.06), (0, 0, 0.23), colour, bevel=0.015)
    b.box((0.5, 0.06, 0.55), (0, 0.22, 0.53), colour, bevel=0.015)
    b.box((0.36, 0.07, 0.12), (0, 0.215, 0.66), shade(colour, 0.78), bevel=0.01, seg=1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.box((0.06, 0.06, 0.2), (sx * 0.2, sy * 0.2, 0.1), shade(colour, 0.75), bevel=0.01, seg=1)
    return _place(b, name, loc, rot, collection)


def bed(loc=(0, 0, 0), colour="blue", rot=0, collection=None, name="bed"):
    """A bed with a pillow and a blanket (its head towards +Y)."""
    b = Build()
    b.box((1.1, 2.1, 0.22), (0, 0, 0.2), "wood", bevel=0.02, seg=1)
    b.box((1.0, 2.0, 0.2), (0, 0, 0.4), "#f4f4f0", bevel=0.05)
    b.box((1.04, 1.25, 0.14), (0, -0.36, 0.5), colour, bevel=0.05)
    b.box((1.04, 0.16, 0.15), (0, 0.3, 0.5), shade(colour, 1.35), bevel=0.04)
    b.box((0.72, 0.4, 0.14), (0, 0.72, 0.55), "#ffffff", bevel=0.05)
    b.box((1.16, 0.1, 0.95), (0, 1.07, 0.48), shade("wood", 0.8), bevel=0.03, seg=1)
    b.box((1.16, 0.1, 0.5), (0, -1.07, 0.25), shade("wood", 0.8), bevel=0.03, seg=1)
    return _place(b, name, loc, rot, collection)


def shelf(loc=(0, 0, 0), size=(1.3, 0.34, 1.9), colour="darkwood", books=True, seed=1, rot=0, collection=None, name="shelf"):
    """A shelf with books (books=False: empty boards)."""
    rnd = random.Random(seed)
    w, d, h = size
    b = Build()
    b.box((w, 0.04, h), (0, d / 2 - 0.02, h / 2), shade(colour, 0.75), bevel=0)
    for sx in (-1, 1):
        b.box((0.06, d, h), (sx * (w / 2 - 0.03), 0, h / 2), colour, bevel=0.01, seg=1)
    rows = max(2, int(h / 0.42))
    for r in range(rows + 1):
        z = 0.04 + r * (h - 0.08) / rows
        b.box((w, d, 0.05), (0, 0, z), colour, bevel=0.008, seg=1)
        if books and r < rows:
            x = -w / 2 + 0.1
            while x < w / 2 - 0.14:
                bw = rnd.uniform(0.04, 0.09)
                bh = rnd.uniform(0.2, 0.31)
                if rnd.random() < 0.88:
                    b.box((bw, d * 0.72, bh), (x + bw / 2, -0.02, z + 0.025 + bh / 2),
                          rnd.choice(("#e2423a", "#2f6fe0", "#3fb85a", "#f6c93b", "#8a4fd0", "#f28a2e", "#1fa7a0", "#f3e7c9")),
                          rot=(0, rnd.choice((0, 0, 0, 7)), 0), bevel=0.006, seg=1)
                x += bw + 0.008
    return _place(b, name, loc, rot, collection)


def room(loc=(0, 0, 0), size=(7.0, 6.0, 5.0), wall="#f1dfc0", floor="wood", stone=False, window=True, lid=None,
         collection=None, name="room"):
    """A room: three tall walls and a floor, open to the camera (-Y), no ceiling. size = (wide, deep, wall height).
    The floor is at z 0 and the room runs from y = -deep/2 to +deep/2 around loc. stone=True: brick walls.
    lid = a colour adds a one-sided lid for cellars: you see it from inside, it lets the sun through and
    it is invisible from above (so WIDE FROM ABOVE still works)."""
    if lid is not None:
        key = "KIT_lid_%s" % _hex(lid)
        lm = bpy.data.materials.get(key)
        if lm is None:
            lm = mat(lid, rough=0.95).copy()
            lm.name = key
            lm.use_backface_culling = True
        tmp = bmesh.new()
        ww, dd, hh = size
        vs = [tmp.verts.new(p) for p in ((-ww / 2 - 0.2, -dd / 2, hh), (-ww / 2 - 0.2, dd / 2 + 0.2, hh),
                                         (ww / 2 + 0.2, dd / 2 + 0.2, hh), (ww / 2 + 0.2, -dd / 2, hh))]
        face = tmp.faces.new(vs)
        face.normal_update()
        if face.normal.z > 0:
            face.normal_flip()
        lb = Build()
        lb._merge(tmp, lm, (0, 0, 0), None, flat=True)
        lid_ob = lb.finish(name + " lid", loc=loc, collection=collection, weighted=False)
        lid_ob.visible_shadow = False
        lid_ob["kit_piece"] = "lid"
    w, d, h = size
    b = Build()
    wm = brick_mat(wall, brick=(0.6, 0.3)) if stone else mat(wall, rough=0.9)
    if stone:
        b.box((w, d, 0.2), (0, 0, -0.1), brick_mat(floor, floor=True, brick=(0.8, 0.8)), bevel=0)
    else:
        b.box((w, d, 0.2), (0, 0, -0.1), mat(floor, rough=0.7), bevel=0)
        n = int(w / 0.5)
        for i in range(1, n):
            b.box((0.02, d, 0.01), (-w / 2 + i * w / n, 0, 0.004), shade(floor, 0.75), bevel=0)
    b.box((w + 0.4, 0.2, h), (0, d / 2 + 0.1, h / 2), wm, bevel=0)
    for sx in (-1, 1):
        b.box((0.2, d, h), (sx * (w / 2 + 0.1), 0, h / 2), wm, bevel=0)
        b.box((0.05, d, 0.16), (sx * (w / 2 - 0.02), 0, 0.08), shade(wall, 0.6), bevel=0)
    b.box((w, 0.05, 0.16), (0, d / 2 - 0.02, 0.08), shade(wall, 0.6), bevel=0)
    if not stone:
        b.box((w, 0.04, 0.07), (0, d / 2 - 0.02, 1.05), shade(wall, 0.82), bevel=0)
        b.box((w, 0.04, 1.0), (0, d / 2 - 0.015, 0.55), shade(wall, 0.9), bevel=0)
    if window:
        _window(b, w * 0.22, d / 2 - 0.03, 2.0, 1.2, 1.1)
    return _place(b, name, loc, 0, collection, weighted=False)


def door(loc=(0, 0, 0), size=(0.95, 2.0), colour="#7a4a2b", rot=0, collection=None, name="door"):
    """A door with a frame and a knob. Stand it just in front of a wall."""
    b = Build()
    _door_on(b, 0, 0, 0, w=size[0], h=size[1], colour=colour)
    return _place(b, name, loc, rot, collection)


def _text(words, name, size, colour, emit, parent=None, loc=(0, 0, 0), collection=None, thick=None):
    """Real 3D text that stands up and faces -Y. Returns (object, width)."""
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = words
    cu.size = size
    cu.extrude = size * 0.1 if thick is None else thick
    cu.offset = size * 0.012
    cu.resolution_u = 3
    _set_enum(cu, "align_x", ("CENTER",))
    _set_enum(cu, "align_y", ("CENTER",))
    cu.materials.append(mat(colour, emit=emit))
    ob = bpy.data.objects.new(name, cu)
    (collection or _collection("KIT")).objects.link(ob)
    ob.rotation_euler = (math.radians(90), 0, 0)
    ob.location = loc
    if parent is not None:
        ob.parent = parent
    ob["kit_words"] = words
    bpy.context.view_layer.update()
    lines = words.split("\n")
    width = max(ob.dimensions.x, 0.3 * size)
    return ob, width, len(lines)


def sign(words, loc=(0, 0, 0), size=0.42, colour="#f3e7c9", text_colour="#2a2a33", height=2.6, rot=0, posts=True,
         collection=None, name=None):
    """A sign with words on it, spelled exactly as given. Real 3D text, thick, facing -Y. Returns the board."""
    name = name or "sign " + words.replace("\n", " ")
    probe, width, nl = _text(words, name + ".text", size, text_colour, 0.0, collection=collection)
    bw, bh = width + size * 1.1, size * (1.25 * nl + 0.75)
    b = Build()
    b.box((bw + 0.14, 0.1, bh + 0.14), (0, 0.02, height), shade(colour, 0.6), bevel=0.03, seg=1)
    b.box((bw, 0.12, bh), (0, 0, height), colour, bevel=0.03, seg=1)
    if posts:
        for sx in (-1, 1):
            b.box((0.12, 0.12, height), (sx * (bw / 2 - 0.25), 0.08, height / 2), "#6e4a2a", bevel=0.02, seg=1)
    board = _place(b, name, loc, rot, collection)
    probe.parent = board
    probe.location = (0, -0.065, height)
    board["kit_sign"] = words
    return board


def screen(words, loc=(0, 0, 0), size=0.2, width=None, colour="#0e1a2e", text_colour="#6fe3ff", stand=0.0, rot=0,
           collection=None, name=None):
    """A screen with glowing words on it. stand = height of its foot (0 = it hangs / sits where you put it)."""
    name = name or "screen " + words.replace("\n", " ")
    probe, tw, nl = _text(words or " ", name + ".text", size, text_colour, 3.0, collection=collection, thick=size * 0.03)
    w = width or (tw + size * 1.4)
    h = max(w * 0.56, size * (1.3 * nl + 0.9))
    b = Build()
    b.box((w + 0.1, 0.09, h + 0.1), (0, 0.02, stand + h / 2 + 0.05), "#22242a", bevel=0.025, seg=1)
    b.box((w, 0.1, h), (0, 0, stand + h / 2 + 0.05), mat(colour, emit=0.6, rough=0.2), bevel=0.01, seg=1)
    if stand > 0:
        b.box((0.1, 0.08, stand), (0, 0.04, stand / 2), "#22242a", bevel=0.01, seg=1)
        b.box((w * 0.45, 0.3, 0.04), (0, 0.04, 0.02), "#22242a", bevel=0.01, seg=1)
    board = _place(b, name, loc, rot, collection)
    probe.parent = board
    probe.location = (0, -0.056, stand + h / 2 + 0.05)
    board["kit_screen"] = words
    return board


def tag(words, loc=(0, 0, 2.0), size=0.26, colour="#ffffff", text_colour="#1c1a1f", rot=0, collection=None, name=None):
    """A floating tag with words on it (a rounded plate with a small point under it). loc = its middle."""
    name = name or "tag " + words.replace("\n", " ")
    probe, tw, nl = _text(words, name + ".text", size, text_colour, 0.0, collection=collection)
    w, h = tw + size * 0.9, size * (1.25 * nl + 0.6)
    b = Build()
    b.box((w + 0.07, 0.05, h + 0.07), (0, 0.012, 0), shade(text_colour, 1.0), bevel=min(0.1, h * 0.3), seg=3)
    b.box((w, 0.06, h), (0, 0, 0), mat(colour, emit=0.3), bevel=min(0.09, h * 0.28), seg=3)
    b.box((size * 0.42, 0.05, size * 0.42), (0, 0.004, -h / 2), mat(colour, emit=0.3), rot=(0, 45, 0), bevel=0)
    plate = _place(b, name, loc, rot, collection)
    probe.parent = plate
    probe.location = (0, -0.034, 0)
    plate["kit_tag"] = words
    return plate


CROWD_LOOKS = {
    "skin": ("skin_warm", "skin_light", "skin_tan", "skin_dark", "#e0ac7e", "#8b5a3c"),
    "hair": ("black", "brown", "blonde", "#b5482a", "#3a2a22", "grey", "#e8e8ea"),
    "top": ("red", "orange", "yellow", "green", "blue", "purple", "pink", "#ff6f61", "#4ac6d6", "#f4f4f0", "#7bd389"),
    "bottom": ("jeans", "khaki", "#3a3d44", "#7a4a2b", "#b24a6a", "#2f8f6b", "sand"),
}


def crowd(loc=(0, 0, 0), count=6, spread=(5.0, 2.5), seed=1, look_at=None, name="Crowd", collection=None):
    """4 to 8 full characters in random colours, standing around loc. look_at = a point they all turn to.
    Returns the list of characters (each can use every move and face)."""
    rnd = random.Random(seed)
    count = max(4, min(8, count))
    spots, out = [], []
    tries = 0
    while len(spots) < count and tries < 400:
        tries += 1
        p = (rnd.uniform(-spread[0] / 2, spread[0] / 2), rnd.uniform(-spread[1] / 2, spread[1] / 2))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.95 for q in spots):
            spots.append(p)
    for i, (x, y) in enumerate(spots):
        top_style = rnd.choice(("tee", "tee", "shirt", "hoodie", "apron"))
        bottom_style = rnd.choice(("trousers", "trousers", "shorts", "skirt"))
        ch = make_character("%s%d_%d" % (name, seed, i + 1), skin=rnd.choice(CROWD_LOOKS["skin"]), hair=rnd.choice(CROWD_LOOKS["hair"]),
                            hair_shape=rnd.choice(("short", "spiky", "long", "bun")), top=rnd.choice(CROWD_LOOKS["top"]),
                            bottom=rnd.choice(CROWD_LOOKS["bottom"]), top_style=top_style, bottom_style=bottom_style,
                            size=rnd.uniform(0.9, 1.06), item=rnd.choice((None, None, None, "bag", "book", "hat")),
                            item_colour=rnd.choice(CROWD_LOOKS["top"]), loc=(loc[0] + x, loc[1] + y, loc[2] if len(loc) > 2 else 0),
                            collection=collection)
        if look_at is not None:
            ch.rotation_euler[2] = math.atan2(look_at[0] - ch.location.x, -(look_at[1] - ch.location.y))
        else:
            ch.rotation_euler[2] = math.radians(rnd.uniform(-35, 35))
        set_face(ch, rnd.choice(("calm", "calm", "happy")))
        ch["kit_crowd"] = True
        out.append(ch)
    return out


def far_crowd(loc=(0, 0, 0), count=24, spread=(12.0, 3.0), seed=1, collection=None, name="far_crowd"):
    """A far crowd: simple still people that all share ONE mesh (only their shirt colour differs). Returns them."""
    rnd = random.Random(seed)
    me = bpy.data.meshes.get("KIT_far_person")
    if me is None:
        shirt = bpy.data.materials.get("KIT_far_shirt")
        if shirt is None:
            shirt = bpy.data.materials.new("KIT_far_shirt")
            try:
                shirt.use_nodes = True
            except Exception:
                pass
            nt = shirt.node_tree
            info = nt.nodes.new("ShaderNodeObjectInfo")
            colour_out = next(o for o in info.outputs if o.identifier == "Color")
            nt.links.new(colour_out, _inp(_node(nt, "BSDF_PRINCIPLED"), "Base Color"))
        b = Build()
        b.box((0.4, 0.22, 0.42), (0, 0, 0.71), shirt, bevel=0.03, seg=1)
        b.box((0.17, 0.2, 0.44), (0.3, 0, 0.7), shirt, bevel=0.03, seg=1)
        b.box((0.17, 0.2, 0.44), (-0.3, 0, 0.7), shirt, bevel=0.03, seg=1)
        b.box((0.38, 0.2, 0.5), (0, 0, 0.25), "jeans", bevel=0.03, seg=1)
        b.box((0.34, 0.3, 0.32), (0, 0, 1.09), "skin_tan", bevel=0.05, seg=2)
        b.box((0.37, 0.33, 0.12), (0, 0.01, 1.25), "#3a2a22", bevel=0.03, seg=1)
        tmp = b.finish("KIT_far_person_tmp", collection=collection, weighted=False)
        me = tmp.data
        me.name = "KIT_far_person"
        bpy.data.objects.remove(tmp, do_unlink=True)
    coll = collection or _collection("KIT")
    out = []
    for i in range(count):
        ob = bpy.data.objects.new("%s_%d_%d" % (name, seed, i + 1), me)
        coll.objects.link(ob)
        ob.location = (loc[0] + rnd.uniform(-spread[0] / 2, spread[0] / 2), loc[1] + rnd.uniform(-spread[1] / 2, spread[1] / 2),
                       loc[2] if len(loc) > 2 else 0)
        ob.rotation_euler[2] = math.radians(rnd.uniform(-30, 30))
        s = rnd.uniform(0.9, 1.08)
        ob.scale = (s, s, s)
        c = col(rnd.choice(CROWD_LOOKS["top"]))
        ob.color = c
        ob["kit_far"] = True
        out.append(ob)
    return out


# ---- THE RULE OBJECT: a glowing blue shadow ---------------------------------
SHADOW_TURN = -28.0        # the glowing shadow lies the way the sun's own shadows fall


def glow_mat(colour="glow_blue", strength=1.4, alpha=1.0):
    """A pure glow: the colour does not depend on the light, so it reads the same by day and by night."""
    key = "KIT_glow_%s_%g_%g" % (_hex(colour), strength, alpha)
    m = bpy.data.materials.get(key)
    if m is not None:
        return m
    m = mat(colour, emit=strength, alpha=alpha).copy()
    m.name = key
    _inp(_node(m.node_tree, "BSDF_PRINCIPLED"), "Base Color").default_value = (0, 0, 0, 1)
    _inp(_node(m.node_tree, "BSDF_PRINCIPLED"), "Roughness").default_value = 1.0
    return m


def _shadow_shape(b, length, z, m_glow, m_core):
    """A blocky person's shadow, lying along +Y from the feet: legs, body, arms, head."""
    L = length
    parts = (  # (x, y from, y to, width)
        (-0.105, 0.00, 0.40, 0.17), (0.105, 0.00, 0.40, 0.17),           # legs
        (0.0, 0.38, 0.71, 0.44),                                          # body
        (-0.305, 0.40, 0.70, 0.17), (0.305, 0.40, 0.70, 0.17),            # arms
        (0.0, 0.70, 0.97, 0.38), (0.0, 0.93, 1.02, 0.30),                 # head + hair
    )
    for m, g, dz in ((m_glow, 0.07, 0.0), (m_core, 0.0, 0.004)):
        for x, y0, y1, w in parts:
            b.box((w + 2 * g, (y1 - y0) * L + 2 * g, 0.006), (x, (y0 + y1) / 2 * L, z + dz), m, bevel=0)


def rule_object(loc=(0, 0, 0), char=None, length=1.5, colour="glow_blue", collection=None, name=None):
    """THE RULE OBJECT: one glowing blue shadow, lying on the ground. With char=..., it follows that character
    (it stays under the feet and keeps pointing the way real shadows fall)."""
    b = Build()
    _shadow_shape(b, length, 0.012, glow_mat(shade(colour, 1.25), 0.9, alpha=0.5), glow_mat(colour, 1.4))
    name = name or ("glow shadow " + (char.name if char is not None else "1"))
    ob = b.finish(name, loc=loc, collection=collection or (char.users_collection[0] if char is not None else None), weighted=False)
    ob.rotation_euler = (0, 0, math.radians(SHADOW_TURN))
    ob["kit_rule"] = True
    ob.visible_shadow = False
    if char is not None:
        con = ob.constraints.new("COPY_LOCATION")
        con.name = "KIT_follow"
        con.target = char
        con.use_z = False
        ob.location = (0, 0, char.location.z)
        s = char.scale[0]
        ob.scale = (s, s, 1)
        ob["kit_rule_of"] = char.name
    return ob


def rule_pile(loc=(0, 0, 0), count=5, length=1.3, colour="glow_blue", collection=None, name="glow shadow pile"):
    """A pile of THE RULE OBJECT: several glowing blue shadows fanned out on the ground."""
    b = Build()
    for i in range(count):
        tmp = Build()
        _shadow_shape(tmp, length * (0.85 + 0.08 * (i % 3)), 0.012 + i * 0.01, glow_mat(shade(colour, 1.25), 0.9, alpha=0.5),
                      glow_mat(shade(colour, 1.0 if i % 2 else 0.8), 1.4))
        ang = -55 + i * (110.0 / max(1, count - 1))
        bmesh.ops.rotate(tmp.bm, verts=tmp.bm.verts[:], cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(-ang), 3, "Z"))
        me = bpy.data.meshes.get(_SCRATCH) or bpy.data.meshes.new(_SCRATCH)
        slots = [b._slot(m) for m in tmp.mats]
        for f in tmp.bm.faces:
            f.material_index = slots[f.material_index]
        tmp.bm.to_mesh(me)
        tmp.bm.free()
        b.bm.from_mesh(me)
    ob = _place(b, name, loc, 0, collection, weighted=False)
    ob["kit_rule"] = True
    ob.visible_shadow = False
    return ob


# ----------------------------------------------------------------------------
# STEP 5 - CAMERA
# ----------------------------------------------------------------------------
SHOTS = ("WIDE FROM ABOVE", "PLACE WIDE", "TWO SHOT", "HERO MEDIUM", "FACE CLOSE", "THING CLOSE", "BEHIND THE HERO")
CAMERAS = ("SLOW PUSH IN", "SLOW PULL BACK", "RISE UP", "SINK DOWN", "FOLLOW", "SMALL SIDE DRIFT", "STILL")
LENS = {"WIDE FROM ABOVE": 20, "PLACE WIDE": 20, "BEHIND THE HERO": 20, "HERO MEDIUM": 24, "TWO SHOT": 24,
        "FACE CLOSE": 35, "THING CLOSE": 35}
CAPTION_V = -0.16           # the one-word caption sits just under the middle: faces and signs stay above this line
                            # (picture height runs from v = -1 at the bottom to v = +1 at the top)


def _aspect():
    r = bpy.context.scene.render
    return r.resolution_x / float(r.resolution_y)


def _char_state(char, frame):
    loc = Vector([_value_at(char, "location", i, frame, char.location[i]) for i in range(3)])
    h = _value_at(char, "rotation_euler", 2, frame, char.rotation_euler[2])
    return loc, h, char.scale[0]


def _char_points(char, frame, z0=0.0, z1=1.29, half_w=0.47):
    """The corners of a box around (a slice of) a character at a frame: z0..z1 metres of a size-1 figure."""
    loc, h, s = _char_state(char, frame)
    rot = Matrix.Rotation(h, 3, "Z")
    dy = max(0.17, half_w * 0.7)                          # deep enough that a side view (swinging arms) still fits
    front = dy
    hs = [int(v) for v in char.get("kit_holds", [])]
    if any(a <= frame <= b for a, b in zip(hs[0::2], hs[1::2])):
        front = max(dy, 0.42)                              # a held prop at the end of a forward arm stays in the picture
    return [loc + rot @ Vector((x * s, y * s, z * s)) for x in (-half_w, half_w) for y in (-front, dy) for z in (z0, z1)]


def _thing_points(ob):
    bpy.context.view_layer.update()
    pts = []
    for o in [ob] + list(ob.children_recursive):
        if o.type in ("MESH", "FONT", "CURVE"):
            pts.extend(o.matrix_world @ Vector(c) for c in o.bound_box)
    return pts or [ob.matrix_world.translation.copy()]


def _cam_dir(az_deg, el_deg):
    """The direction from what we look at towards the camera. az 0 = the camera stands on the -Y side."""
    az, el = math.radians(az_deg), math.radians(el_deg)
    return Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))


def _look_rot(direction):
    """Camera turn (a matrix) for a camera that sits along `direction` from its target and looks back at it."""
    return (-direction).to_track_quat("-Z", "Y").to_matrix()


def _project(cam_loc, rot, lens, p):
    """A world point -> (u, v): u -1..1 across the width, v -1..1 up the height. None when behind the camera."""
    v = rot.inverted() @ (p - cam_loc)
    if v.z > -1e-4:
        return None
    k = lens / 18.0
    return ((v.x / -v.z) * k, (v.y / -v.z) * k * _aspect())


def _fit(points, az, el, lens, fill_w, fill_h, v_rule=("centre", 0.0), start=3.0):
    """Finds where the camera must stand so the points fill the picture as asked.
    v_rule: ("centre", v) puts their middle at v; ("bottom", v) puts their lowest point at v; ("top", v) their highest."""
    d = _cam_dir(az, el)
    rot = _look_rot(d)
    right, up = rot @ Vector((1, 0, 0)), rot @ Vector((0, 1, 0))
    aim = sum(points, Vector()) / len(points)
    dist = start
    for _ in range(40):
        cam = aim + d * dist
        uv = [_project(cam, rot, lens, p) for p in points]
        if any(q is None for q in uv):
            dist *= 1.5
            continue
        us, vs = [q[0] for q in uv], [q[1] for q in uv]
        grow = max((max(us) - min(us)) / (2.0 * fill_w), (max(vs) - min(vs)) / (2.0 * fill_h))
        dist = max(0.12, dist * (1.0 + (grow - 1.0) * 0.8))
        depth = dist * 18.0 / lens
        du = (max(us) + min(us)) / 2.0
        if v_rule[0] == "bottom":
            dv = min(vs) - v_rule[1]
        elif v_rule[0] == "top":
            dv = max(vs) - v_rule[1]
        else:
            dv = (max(vs) + min(vs)) / 2.0 - v_rule[1]
        aim = aim + right * (du * depth * 0.8) + up * (dv * depth / _aspect() * 0.8)
    return aim + d * dist, aim, dist, d


def look_check(cam, frame=None, nx=13, ny=23):
    """Looks through a camera with a grid of rays. Returns the share of the picture that is sky, the share that is
    bare ground, and the name of the camera a render at that frame would really use."""
    scene = bpy.context.scene
    if frame is not None:
        scene.frame_set(int(frame))
    dg = bpy.context.evaluated_depsgraph_get()
    mw = cam.matrix_world
    rot = mw.to_3x3()
    k = 18.0 / cam.data.lens
    sky = bare = 0
    for iy in range(ny):
        for ix in range(nx):
            u = -1 + (ix + 0.5) * 2.0 / nx
            v = -1 + (iy + 0.5) * 2.0 / ny
            d = (rot @ Vector((u * k, v * k / _aspect(), -1.0))).normalized()
            hit, loc, normal, index, ob, mat_ = scene.ray_cast(dg, mw.translation, d)
            if not hit:
                sky += 1
            elif ob is not None and ob.get("kit_piece") in ("ground", "road", "water"):
                bare += 1
    n = float(nx * ny)
    return {"sky": sky / n, "bare_ground": bare / n, "camera": scene.camera.name if scene.camera else None}


def _foreground(cam_loc, rot, lens, aim, f0, f1, collection, indoor=False):
    """Something small in the two bottom corners of a PLACE WIDE, so the ground in front is not bare."""
    fwd = rot @ Vector((0, 0, -1))
    flat = Vector((fwd.x, fwd.y, 0)).normalized()
    side = Vector((flat.y, -flat.x, 0))
    made = []
    for sgn, kind in ((-1, "crate"), (1, "grass")):
        base = Vector((cam_loc.x, cam_loc.y, aim.z if indoor else 0.0)) + flat * 0.62 + side * (sgn * 0.5)
        base.z = 0.0
        b = Build()
        if kind == "crate" or indoor:
            b.box((0.3, 0.3, 0.3), (0, 0, 0.15), "wood", rot=(0, 0, 20), bevel=0.012, seg=1)
            b.box((0.2, 0.2, 0.2), (0.05 * sgn, 0.3, 0.1), shade("wood", 0.8), rot=(0, 0, -15), bevel=0.012, seg=1)
        else:
            rnd = random.Random(int(f0))
            for i in range(9):
                x, y = rnd.uniform(-0.3, 0.3), rnd.uniform(-0.25, 0.3)
                b.box((0.04, 0.04, rnd.uniform(0.16, 0.34)), (x, y, 0.1), shade("grass", rnd.uniform(0.65, 0.95)),
                      rot=(rnd.uniform(-15, 15), rnd.uniform(-15, 15), 0), bevel=0, taper=0.3)
            b.box((0.2, 0.16, 0.12), (0.12 * -sgn, 0.05, 0.05), "stone", rot=(5, 8, 30), bevel=0.03, seg=1)
            b.ball(0.04, (0.1, 0.1, 0.28), "#ffd84a", seg=6)
        ob = b.finish("KIT_fg_%d_%s" % (f0, kind), loc=base, collection=collection)
        ob["kit_fg"] = True
        show(ob, f0, f1)
        made.append(ob)
    return made


def add_camera(shot, camera, spot, f0, f1, who=None, around=None, area=(12.0, 14.0), foreground=False, name=None):
    """Adds the camera for ONE shot and makes the timeline switch to it at f0 (a marker bound to the camera).
    shot:   WIDE FROM ABOVE / PLACE WIDE / TWO SHOT / HERO MEDIUM / FACE CLOSE / THING CLOSE / BEHIND THE HERO
    camera: SLOW PUSH IN / SLOW PULL BACK / RISE UP / SINK DOWN / FOLLOW / SMALL SIDE DRIFT / STILL
    spot:   what the shot is about: a character, a thing, a point (x, y, z) or ("place name", "spot name")
    who:    the people that must be in the picture (TWO SHOT needs two). A character given as spot counts as who.
    around: degrees the camera walks around the subject (0 = straight from the -Y side, + = towards +X).
    area:   (wide, deep) metres of ground that WIDE FROM ABOVE must show when no people are given.
    The camera is placed by what must be IN the picture (it projects the subject and moves until the framing is
    true), sensor fit is horizontal, and faces stay above the caption line. Returns the camera."""
    shot, camera = shot.upper().strip(), camera.upper().strip()
    if shot not in SHOTS:
        raise ValueError("SHOT must be one of %s" % (SHOTS,))
    if camera not in CAMERAS:
        raise ValueError("CAMERA must be one of %s" % (CAMERAS,))
    scene = bpy.context.scene
    f0, f1 = int(f0), int(f1)
    mid = (f0 + f1) // 2
    scene.frame_set(mid)            # a thing shown only in this shot is hidden at other frames, and a hidden
    bpy.context.view_layer.update() # thing is not placed by Blender: its corners would read as the world centre
    lens = LENS[shot]
    who = list(who) if who else []
    subject = None
    if isinstance(spot, tuple) and len(spot) == 2 and isinstance(spot[0], str):
        centre = spot_point(spot[0], spot[1])
    elif hasattr(spot, "matrix_world"):
        subject = spot
        if spot.get("kit_char") is not None:
            if spot not in who:
                who.insert(0, spot)
            centre = _char_state(spot, mid)[0]
        else:
            bpy.context.view_layer.update()
            centre = spot.matrix_world.translation.copy()
    else:
        centre = _point(spot)
    lead = who[0] if who else None

    def facing_az(ch):
        h = math.degrees(_char_state(ch, mid)[1])
        h = (h + 180.0) % 360.0 - 180.0
        return max(-50.0, min(50.0, h))

    notes = {}
    if shot == "HERO MEDIUM":
        # Close like the channels in this style: from the hips up, the body fills the width (arm tips may leave
        # the picture) and the top of the head sits just under the top edge.
        pts = _char_points(lead, mid, z0=0.52, half_w=0.23) if lead else [centre + Vector((x, 0, z)) for x in (-0.23, 0.23) for z in (0.52, 1.29)]
        az = facing_az(lead) if (lead and around is None) else (around or 0.0)
        if around is None:      # a three-quarter view like the channels, alternating sides shot to shot
            az += 22.0 if (f0 // 2) % 2 == 0 else -22.0
        cam_loc, aim, dist, d = _fit(pts, az, 3.0, lens, 0.75, 0.86, ("top", 0.84))   # by height: arm tips may leave the picture
    elif shot == "FACE CLOSE":
        pts = _char_points(lead, mid, z0=0.96, z1=1.29, half_w=0.17) if lead else [centre + Vector((x, 0, z)) for x in (-0.17, 0.17) for z in (0.96, 1.29)]
        az = facing_az(lead) if (lead and around is None) else (around or 0.0)
        cam_loc, aim, dist, d = _fit(pts, az, 2.0, lens, 0.74, 2.0, ("centre", 0.22))
    elif shot == "TWO SHOT":
        if len(who) < 2:
            raise ValueError("TWO SHOT needs who=[person, person]")
        a, bb = _char_state(who[0], mid)[0], _char_state(who[1], mid)[0]
        gap = (a - bb).length
        notes["people_apart_m"] = round(gap, 2)
        if gap >= 1.2:
            notes["warning"] = "TWO SHOT people stand %.2f m apart, they must be under 1.2 m" % gap
        line = bb - a
        az = math.degrees(math.atan2(line.y, line.x)) if around is None else around
        az = (az + 90.0) % 180.0 - 90.0 if around is None else az
        if around is None:      # film from the side of the line where both faces look (no backs to the camera)
            def _faces_seen(a_deg):
                tot = 0.0
                for ch in who[:2]:
                    for fr in (mid, f1):
                        tot += math.cos(math.radians(a_deg) - _char_state(ch, fr)[1])
                return tot
            if _faces_seen(az + 180.0) > _faces_seen(az):
                az += 180.0
        pts = []
        for ch in who[:2]:
            pts += _char_points(ch, mid, z0=0.27, half_w=0.36)
        cam_loc, aim, dist, d = _fit(pts, az, 0.0, lens, 1.0, 2.0, ("bottom", -1.0))
        rot = _look_rot(d)
        face_v = min(_project(cam_loc, rot, lens, _char_state(ch, mid)[0] + Vector((0, 0, 1.11 * ch.scale[0])))[1] for ch in who[:2])
        if face_v < CAPTION_V + 0.10:                       # faces would sit on the caption: show a bit more leg
            cam_loc, aim, dist, d = _fit(pts, az, 0.0, lens, 1.0, 2.0, ("bottom", -1.0 + (CAPTION_V + 0.10 - face_v)))
    elif shot == "BEHIND THE HERO":
        h = math.degrees(_char_state(lead, mid)[1]) if lead else 180.0
        az = (h + 180.0) if around is None else around
        pts = _char_points(lead, mid, z0=0.44) if lead else [centre + Vector((x, 0, z)) for x in (-0.41, 0.41) for z in (0.44, 1.33)]
        cam_loc, aim, dist, d = _fit(pts, az, 14.0, lens, 0.5, 2.0, ("top", 0.0))
    elif shot == "THING CLOSE":
        pts = _thing_points(subject) if subject is not None else [centre + Vector((x, 0, z)) for x in (-0.15, 0.15) for z in (-0.15, 0.15)]
        cam_loc, aim, dist, d = _fit(pts, around or 0.0, 14.0, lens, 0.34, 0.6, ("centre", 0.12))
    elif shot == "PLACE WIDE":
        pts = []
        for ch in who:
            pts += _char_points(ch, mid)
        if not pts:
            pts = [centre + Vector((x, 0, z)) for x in (-0.41, 0.41) for z in (0.0, 1.33)]
        # filmed from chest height like the channels (a camera near the ground makes the legs look long)
        ground = min(p.z for p in pts)
        az_w = around or 0.0
        if around is None and len(who) > 1:     # with people facing each other, film from the side that sees most faces
            seen = lambda a_deg: sum(math.cos(math.radians(a_deg) - _char_state(ch, fr)[1]) for ch in who for fr in (mid, f1))
            az_w = max((-40.0, -20.0, 0.0, 20.0, 40.0), key=lambda a_deg: (round(seen(a_deg), 2), -abs(a_deg)))
        best = None
        for el in (-8.0, -4.0, 0.0, 3.0, 6.0, 9.0, 12.0):
            fit = _fit(pts, az_w, el, lens, 1.2 if len(who) <= 1 else 0.95, 0.72, ("bottom", -0.62))   # the box is deeper than the body: people end up about half the height, as measured
            miss = abs(fit[0].z - ground - 0.95)
            if best is None or miss < best[0]:
                best = (miss, fit)
        cam_loc, aim, dist, d = best[1]
    else:   # WIDE FROM ABOVE
        if who:
            pts = []
            for ch in who:
                pts += _char_points(ch, mid)
            fills = (0.9, 0.2)
        else:
            pts = [centre + Vector((x * area[0] / 2, y * area[1] / 2, 0)) for x in (-1, 1) for y in (-1, 1)]
            fills = (1.0, 1.0)
        best = None
        for el in (50.0, 54.0, 58.0, 62.0, 66.0, 70.0, 76.0, 82.0):
            # a place with no people sits a bit low in the picture, so the empty ground near the camera stays small
            fit = _fit(pts, around or 0.0, el, lens, fills[0], fills[1], ("centre", 0.0 if who else -0.25), start=12.0)
            probe = _make_cam("KIT_probe", lens, fit[0], _look_rot(fit[3]))
            sky = look_check(probe, mid)["sky"]
            bpy.data.objects.remove(probe, do_unlink=True)
            if best is None or sky < best[0] - 1e-6:
                best = (sky, el, fit)                      # keep the angle with the least sky / empty space
            if sky <= 0.0:
                break
        cam_loc, aim, dist, d = best[2]
        notes["looks_down_deg"] = best[1]
        if best[0] > 0.0:
            notes["warning"] = "%.0f%% of the picture is sky or empty: aim at the middle of the place" % (best[0] * 100)

    rot = _look_rot(d)
    cam = _make_cam(name or "CAM %04d %s" % (f0, shot), lens, cam_loc, rot)
    cam["kit_cam"] = shot
    cam["kit_move"] = camera
    for k_, v_ in notes.items():
        cam[k_] = v_

    def pose(push=1.0, side=0.0, rise=0.0):
        right = rot @ Vector((1, 0, 0))
        p = aim + d * (dist * push) + right * (side * dist) + Vector((0, 0, rise * dist))
        return p, (p - aim).normalized()

    moves = {"SLOW PUSH IN": ((1.06, 0, 0), (0.95, 0, 0)), "SLOW PULL BACK": ((0.95, 0, 0), (1.06, 0, 0)),
             "RISE UP": ((1.0, 0, -0.07), (1.0, 0, 0.09)), "SINK DOWN": ((1.0, 0, 0.09), (1.0, 0, -0.07)),
             "SMALL SIDE DRIFT": ((1.0, -0.06, 0), (1.0, 0.06, 0))}
    if camera in moves and f1 > f0:
        for f, args in ((f0, moves[camera][0]), (f1, moves[camera][1])):
            p, dd = pose(*args)
            if p.z < 0.12:
                p.z = 0.12
            cam.location = p
            cam.rotation_euler = _look_rot(dd).to_euler()
            _key(cam, "location", f, interp="LINEAR")
            _key(cam, "rotation_euler", f, interp="LINEAR")
    elif camera == "FOLLOW" and f1 > f0 and (lead is not None or subject is not None):
        target = lead or subject
        base = _char_state(target, mid)[0] if target.get("kit_char") is not None else target.matrix_world.translation.copy()
        offset = cam_loc - base
        f = f0
        while True:
            now = _char_state(target, f)[0] if target.get("kit_char") is not None else Vector(
                [_value_at(target, "location", i, f, target.location[i]) for i in range(3)])
            cam.location = now + offset
            _key(cam, "location", f, interp="LINEAR")
            if f >= f1:
                break
            f = min(f1, f + 2)

    marker = scene.timeline_markers.new("cam %04d" % f0, frame=f0)
    marker.camera = cam
    if shot == "PLACE WIDE" and foreground:
        _foreground(cam_loc, rot, lens, aim, f0, f1, cam.users_collection[0], indoor=False)
    return cam


def _make_cam(name, lens, loc, rot):
    data = bpy.data.cameras.new(name)
    data.lens = lens
    _set_enum(data, "sensor_fit", ("HORIZONTAL",))
    data.sensor_width = 36.0
    data.clip_start = 0.05
    data.clip_end = 800.0
    cam = bpy.data.objects.new(name, data)
    _collection("CAMERAS").objects.link(cam)
    cam.location = loc
    cam.rotation_euler = rot.to_euler()
    bpy.context.view_layer.update()
    return cam


def frame_check(cam, who=(), frame=None):
    """Numbers to check a framing without guessing: for each person the top, eyes and feet as a share of the
    picture height from the TOP (0 = top edge, 1 = bottom edge), left / right edges as a share of the width,
    plus sky and bare-ground shares and the caption line (0.667)."""
    scene = bpy.context.scene
    if frame is not None:
        scene.frame_set(int(frame))
    bpy.context.view_layer.update()
    f = scene.frame_current
    mw = cam.matrix_world
    out = {"caption_line": 0.667}
    for ch in who:
        pts = _char_points(ch, f)
        uv = [_project(mw.translation, mw.to_3x3(), cam.data.lens, p) for p in pts]
        eye = _project(mw.translation, mw.to_3x3(), cam.data.lens, _char_state(ch, f)[0] + Vector((0, 0, 1.1 * ch.scale[0])))
        if any(q is None for q in uv) or eye is None:
            out[ch.name] = "behind the camera"
            continue
        us, vs = [q[0] for q in uv], [q[1] for q in uv]
        out[ch.name] = {"top": round((1 - max(vs)) / 2, 3), "eyes": round((1 - eye[1]) / 2, 3), "feet": round((1 - min(vs)) / 2, 3),
                        "left": round((min(us) + 1) / 2, 3), "right": round((max(us) + 1) / 2, 3),
                        "height_share": round((max(vs) - min(vs)) / 2, 3)}
    out.update(look_check(cam, f))
    return out


# ----------------------------------------------------------------------------
# more pieces my places need
# ----------------------------------------------------------------------------
def spotlight(loc=(0, 0, 0), target=(3, -3, 0), height=7.0, beam=1.9, collection=None, name="big spotlight"):
    """A big spotlight on a tower. It shines on `target` (a point on the ground): a soft beam, a bright circle
    on the ground and a real light. Returns the tower."""
    b = Build()
    steel = "#3a3f4a"
    for sx in (-1, 1):
        for sy in (-1, 1):
            b.box((0.14, 0.14, height), (sx * 0.5, sy * 0.5, height / 2), steel, rot=(sy * -3.5, sx * 3.5, 0), bevel=0.02, seg=1)
    z = 0.8
    while z < height - 0.4:
        b.box((1.0, 0.07, 0.07), (0, -0.48, z), steel, rot=(0, 28, 0), bevel=0)
        b.box((1.0, 0.07, 0.07), (0, 0.48, z), steel, rot=(0, -28, 0), bevel=0)
        b.box((0.07, 1.0, 0.07), (-0.48, 0, z), steel, rot=(28, 0, 0), bevel=0)
        b.box((0.07, 1.0, 0.07), (0.48, 0, z), steel, rot=(-28, 0, 0), bevel=0)
        z += 1.1
    b.box((1.5, 1.5, 0.14), (0, 0, height), "#555b68", bevel=0.03, seg=1)
    b.box((1.7, 1.7, 0.3), (0, 0, 0.15), "#8d9299", bevel=0.04, seg=1)
    tower = _place(b, name, loc, 0, collection)
    head_pos = Vector((loc[0], loc[1], loc[2] + height + 0.75))
    tgt = Vector(target)
    d = (tgt - head_pos)
    quat = d.to_track_quat("-Z", "Y")
    h = Build()
    h.cyl(0.62, 1.1, (0, 0, 0.2), "#f6c93b", radius2=0.42, seg=16)
    h.cyl(0.66, 0.1, (0, 0, -0.33), steel, seg=16)
    h.cyl(0.56, 0.04, (0, 0, -0.39), mat("#fff6c4", emit=6.0), seg=16)
    h.box((0.12, 1.5, 0.12), (0, 0, 0.3), steel, bevel=0.02, seg=1)
    head = h.finish(name + " lamp", loc=head_pos, collection=collection)
    head.rotation_euler = quat.to_euler()
    head["kit_piece"] = "spotlight lamp"
    cone = Build()
    L = d.length
    cone.cyl(beam, L - 0.5, (0, 0, -(L - 0.5) / 2 - 0.42), glow_mat("#fff3b0", 0.55, alpha=0.11), radius2=0.5, seg=24)
    beam_ob = cone.finish(name + " beam", loc=head_pos, collection=collection, weighted=False)
    beam_ob.rotation_euler = quat.to_euler()
    beam_ob.visible_shadow = False
    beam_ob["kit_piece"] = "spotlight beam"
    pool = Build()
    pool.cyl(beam * 1.02, 0.006, (0, 0, 0.02), glow_mat("#fff6c4", 0.75, alpha=0.4), seg=28)
    pool.cyl(beam * 1.12, 0.004, (0, 0, 0.015), glow_mat("#ffe58a", 0.5, alpha=0.3), seg=28)
    pool_ob = pool.finish(name + " circle", loc=tgt, collection=collection, weighted=False)
    pool_ob.visible_shadow = False
    pool_ob["kit_piece"] = "spotlight circle"
    data = bpy.data.lights.new(name + " light", "SPOT")
    data.energy = 9000.0
    data.color = col("#fff1c4")[:3]
    data.spot_size = 2.0 * math.atan(beam * 1.05 / L)
    data.spot_blend = 0.25
    data.shadow_soft_size = 0.3
    light = bpy.data.objects.new(name + " light", data)
    (collection or _collection("KIT")).objects.link(light)
    light.location = head_pos
    light.rotation_euler = quat.to_euler()
    for o in (head, beam_ob, light):
        o.parent = tower
        o.matrix_parent_inverse = tower.matrix_world.inverted()
    return tower


def water(loc=(0, 0, -0.3), size=(30, 20), collection=None, name="water"):
    """Flat shiny water with a few light ripples."""
    rnd = random.Random(7)
    b = Build()
    b.box((size[0], size[1], 0.3), (0, 0, -0.15), mat("water", rough=0.08), bevel=0)
    for i in range(26):
        b.box((rnd.uniform(0.8, 2.2), 0.09, 0.012), (rnd.uniform(-size[0] / 2 + 1.5, size[0] / 2 - 1.5), rnd.uniform(-size[1] / 2 + 0.5, size[1] / 2 - 0.5), 0.004),
              mat("#bfe6ff", rough=0.1), bevel=0)
    return _place(b, name, loc, 0, collection, weighted=False)


def bench(loc=(0, 0, 0), colour="wood", rot=0, collection=None, name="bench"):
    """A park bench (seat 0.26 m high, faces -Y)."""
    b = Build()
    for i in range(3):
        b.box((1.5, 0.13, 0.05), (0, -0.15 + i * 0.15, 0.24), colour, bevel=0.012, seg=1)
        b.box((1.5, 0.05, 0.12), (0, 0.24, 0.38 + i * 0.15), colour, bevel=0.012, seg=1)
    for sx in (-1, 1):
        b.box((0.08, 0.5, 0.24), (sx * 0.62, 0, 0.12), "#3a3f4a", bevel=0.015, seg=1)
        b.box((0.08, 0.08, 0.6), (sx * 0.62, 0.27, 0.45), "#3a3f4a", bevel=0.015, seg=1)
    return _place(b, name, loc, rot, collection)


def bin_can(loc=(0, 0, 0), colour="#5c6570", collection=None, name="bin"):
    """A street bin with a lid."""
    b = Build()
    b.cyl(0.26, 0.75, (0, 0, 0.375), colour, radius2=0.31, seg=12)
    b.cyl(0.34, 0.07, (0, 0, 0.78), shade(colour, 0.7), seg=12)
    b.box((0.16, 0.05, 0.04), (0, 0, 0.84), shade(colour, 0.55), bevel=0.01, seg=1)
    for z in (0.25, 0.5):
        b.cyl(0.3, 0.03, (0, 0, z), shade(colour, 0.8), seg=12)
    return _place(b, name, loc, 0, collection)


def plant_pot(loc=(0, 0, 0), height=1.0, seed=1, collection=None, name="plant"):
    """A pot with a leafy plant."""
    rnd = random.Random(seed)
    b = Build()
    b.cyl(0.2, 0.34, (0, 0, 0.17), "#c9623f", radius2=0.27, seg=12)
    b.cyl(0.29, 0.05, (0, 0, 0.35), shade("#c9623f", 0.8), seg=12)
    for i in range(7):
        a = i / 7 * math.tau
        b.box((0.13, 0.05, height * rnd.uniform(0.5, 0.75)), (math.cos(a) * 0.09, math.sin(a) * 0.09, 0.36 + height * 0.3),
              shade("#3fae4c", rnd.uniform(0.75, 1.1)), rot=(math.degrees(math.sin(a)) * -0.35, math.degrees(math.cos(a)) * 0.35, 0), bevel=0.02, seg=1, taper=0.35)
    return _place(b, name, loc, 0, collection)


def rug(loc=(0, 0, 0), size=(3.0, 2.0), colour="red", collection=None, name="rug"):
    """A flat rug with a border."""
    b = Build()
    b.box((size[0], size[1], 0.02), (0, 0, 0.012), shade(colour, 0.7), bevel=0)
    b.box((size[0] - 0.3, size[1] - 0.3, 0.02), (0, 0, 0.018), colour, bevel=0)
    b.box((size[0] - 0.9, size[1] - 0.9, 0.02), (0, 0, 0.024), shade(colour, 1.25), bevel=0)
    return _place(b, name, loc, 0, collection, weighted=False)


def stairs(loc=(0, 0, 0), steps=8, width=1.1, rot=0, colour="stone", collection=None, name="stairs"):
    """Stairs that climb towards +Y (turn with rot), each step 0.25 m high."""
    b = Build()
    for i in range(steps):
        b.box((width, 0.34, 0.25 * (i + 1)), (0, i * 0.32, 0.125 * (i + 1)), shade(colour, 0.9 + (i % 2) * 0.12), bevel=0.012, seg=1)
    b.box((0.06, steps * 0.32, 0.06), (width / 2 - 0.05, steps * 0.16 - 0.16, steps * 0.125 + 0.95), "#3a3f4a", rot=(38, 0, 0), bevel=0)
    return _place(b, name, loc, rot, collection)


def hatch(loc=(0, 0, 0), collection=None, name="cellar hatch"):
    """A wooden hatch in the ground with an iron ring."""
    b = Build()
    b.box((1.3, 1.3, 0.07), (0, 0, 0.035), shade("stone", 0.7), bevel=0.012, seg=1)
    for i in range(5):
        b.box((0.21, 1.08, 0.06), (-0.44 + i * 0.22, 0, 0.07), shade("darkwood", 0.9 + (i % 2) * 0.2), bevel=0.01, seg=1)
    for y in (-0.36, 0.36):
        b.box((1.12, 0.09, 0.03), (0, y, 0.105), "#33363d", bevel=0)
    b.cyl(0.09, 0.03, (0.3, 0, 0.115), "#22242a", seg=10)
    return _place(b, name, loc, 0, collection)


def spray_cans(loc=(0, 0, 0), count=6, spread=(0.6, 0.4), colour="glow_blue", seed=1, fallen=0.25, collection=None, name="spray cans"):
    """A group of spray cans (ONE object). Most are `colour`; some lie on their side."""
    rnd = random.Random(seed)
    b = Build()
    spots = []
    tries = 0
    while len(spots) < count and tries < 300:
        tries += 1
        p = (rnd.uniform(-spread[0] / 2, spread[0] / 2), rnd.uniform(-spread[1] / 2, spread[1] / 2))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 0.085 for q in spots):
            spots.append(p)
    for x, y in spots:
        c = colour if rnd.random() < 0.7 else rnd.choice(("#e2423a", "#f6c93b", "#3fb85a", "#f08fb4", "#f4f4f0"))
        body = glow_mat(c, 1.1) if c == colour else mat(c, rough=0.35)
        if rnd.random() < fallen:
            a = rnd.uniform(0, 180)
            b.cyl(0.036, 0.15, (x, y, 0.036), body, rot=(90, 0, a), seg=10)
            b.cyl(0.02, 0.03, (x - math.sin(math.radians(a)) * -0.09, y - math.cos(math.radians(a)) * 0.09, 0.036), "#e6e6e2", rot=(90, 0, a), seg=8)
        else:
            b.cyl(0.036, 0.15, (x, y, 0.075), body, seg=10)
            b.cyl(0.037, 0.02, (x, y, 0.015), "#c9ccd2", seg=10)
            b.cyl(0.022, 0.035, (x, y, 0.165), "#e6e6e2", seg=8)
    return _place(b, name, loc, 0, collection)


def can_shelf(loc=(0, 0, 0), size=(1.6, 0.34, 2.0), colour="glow_blue", seed=1, rot=0, collection=None, name="shelf of spray cans"):
    """A shelf packed with spray cans."""
    rnd = random.Random(seed)
    w, d, h = size
    b = Build()
    wood = "#5a4634"
    b.box((w, 0.04, h), (0, d / 2 - 0.02, h / 2), shade(wood, 0.7), bevel=0)
    for sx in (-1, 1):
        b.box((0.06, d, h), (sx * (w / 2 - 0.03), 0, h / 2), wood, bevel=0.01, seg=1)
    rows = 5
    for r in range(rows + 1):
        z = 0.04 + r * (h - 0.08) / rows
        b.box((w, d, 0.05), (0, 0, z), wood, bevel=0.008, seg=1)
        if r < rows:
            x = -w / 2 + 0.12
            while x < w / 2 - 0.1:
                if rnd.random() < 0.9:
                    c = colour if rnd.random() < 0.72 else rnd.choice(("#e2423a", "#f6c93b", "#3fb85a", "#f08fb4"))
                    b.cyl(0.04, 0.17, (x, -0.04, z + 0.11), glow_mat(c, 1.1) if c == colour else mat(c, rough=0.35), seg=10)
                    b.cyl(0.024, 0.04, (x, -0.04, z + 0.215), "#e6e6e2", seg=8)
                x += 0.105
    return _place(b, name, loc, rot, collection)


def computer(loc=(0, 0, 0), words="", rot=0, collection=None, name="computer"):
    """A desk with a computer: a glowing screen (words optional), keyboard, tower and mouse. Returns the desk;
    the screen is its child (kit_screen) so the story can put words on it later."""
    b = Build()
    b.box((1.7, 0.8, 0.07), (0, 0, 0.74), "#5a4634", bevel=0.015)
    for sx in (-1, 1):
        b.box((0.08, 0.7, 0.71), (sx * 0.78, 0, 0.355), shade("#5a4634", 0.75), bevel=0.012, seg=1)
    b.box((1.5, 0.05, 0.4), (0, 0.33, 0.5), shade("#5a4634", 0.7), bevel=0)
    b.box((0.62, 0.2, 0.035), (-0.1, -0.2, 0.795), "#2a2d34", bevel=0.008, seg=1)
    for i in range(3):
        b.box((0.56, 0.035, 0.012), (-0.1, -0.255 + i * 0.055, 0.818), "#8d9299", bevel=0)
    b.box((0.07, 0.11, 0.035), (0.36, -0.2, 0.795), "#e6e6e2", bevel=0.012)
    b.box((0.24, 0.5, 0.5), (0.66, 0.08, 1.03), "#2a2d34", bevel=0.02, seg=1)
    b.box((0.03, 0.02, 0.03), (0.6, -0.175, 1.2), glow_mat("#39ff7a", 2.0), bevel=0)
    b.box((0.03, 0.02, 0.03), (0.66, -0.175, 1.2), glow_mat("glow_blue", 2.0), bevel=0)
    for i in range(4):
        b.box((0.16, 0.02, 0.012), (0.66, -0.175, 0.9 + i * 0.05), "#55585f", bevel=0)
    desk = _place(b, name, loc, rot, collection)
    scr = screen(words, loc=(0, 0, 0), size=0.11, width=0.95, stand=0.12, collection=collection, name=name + " screen")
    scr.parent = desk
    scr.location = (-0.12, 0.18, 0.775)
    if not words:
        deco = Build()
        rnd = random.Random(5)
        for i in range(7):
            deco.box((rnd.uniform(0.2, 0.7), 0.01, 0.03), (-0.38 + rnd.uniform(0, 0.15) + 0.3, -0.058, 0.6 - i * 0.062), glow_mat("#6fe3ff", 2.0), bevel=0)
        d_ob = deco.finish(name + " screen lines", parent=scr, collection=collection, weighted=False)
        d_ob.location = (-0.3, 0, 0)
        d_ob["kit_screen_lines"] = True
    return desk


def chimney(loc=(0, 0, 0), height=14.0, smoke=True, seed=1, collection=None, name="factory chimney"):
    """A striped factory chimney with a column of smoke."""
    b = Build()
    n = 7
    for i in range(n):
        r0 = 1.1 - i * 0.07
        b.cyl(r0, height / n, (0, 0, height * (i + 0.5) / n), "#b4553d" if i % 2 == 0 else "#e6e6e2", radius2=r0 - 0.07, seg=14)
    b.cyl(0.75, 0.3, (0, 0, height + 0.1), "#3a3f4a", seg=14)
    ob = _place(b, name, loc, 0, collection)
    if smoke:
        rnd = random.Random(seed)
        s = Build()
        m = mat("smoke", rough=1.0)
        for i in range(7):
            r = 0.8 + i * 0.28
            s.ball(r, (i * 0.55 + rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), height + 1.0 + i * 1.25), m if i % 2 else mat(shade("smoke", 1.25), rough=1.0), seg=10)
        sm = s.finish(name + " smoke", parent=ob, collection=collection, weighted=False)
        sm["kit_piece"] = "smoke"
    return ob


def glass_wall(loc=(0, 0, 0), length=8.0, height=4.0, rot=0, collection=None, name="glass wall"):
    """A wall of glass panes in a light frame, along X (turn with rot). You can see through it."""
    b = Build()
    n = max(2, int(round(length / 1.6)))
    for i in range(n + 1):
        b.box((0.12, 0.14, height), (-length / 2 + length * i / n, 0, height / 2), "#eef3f6", bevel=0.02, seg=1)
    for z in (0.06, height * 0.5, height - 0.06):
        b.box((length, 0.14, 0.12), (0, 0, z), "#eef3f6", bevel=0.02, seg=1)
    frame = _place(b, name, loc, rot, collection)
    g = Build()
    g.box((length - 0.1, 0.04, height - 0.1), (0, 0, height / 2), mat("#9fdcf5", rough=0.05, alpha=0.28), bevel=0)
    pane = g.finish(name + " panes", parent=frame, collection=collection, weighted=False)
    pane.visible_shadow = False
    pane["kit_piece"] = "glass"
    return frame


# ----------------------------------------------------------------------------
# STEP 6 - BUILD MY SERIES
# ----------------------------------------------------------------------------
SERIES_RULE = ""
import json as _json, os as _os
PLACE_X = {"TOWN SQUARE": 0.0, "BRICK STREET": 40.0, "GLASS TOWER": 80.0, "FISH MARKET": 120.0, "HOME": 160.0}
CAST_AT = (-40.0, 0.0, 0.0)
CAST = (
    # name, then the inputs of make_character
    ("Hero", dict(skin="skin_warm", hair="black", hair_shape="short", top="teal", bottom="sand", top_style="hoodie",
                  bottom_style="shorts", shoes="darkblue", size=1.0, hero=True)),
    ("Kael", dict(skin="skin_light", hair="brown", hair_shape="short", top="yellow", bottom="jeans", top_style="shirt",
                  bottom_style="trousers", item="umbrella", size=1.0)),
    ("Mayor Silas", dict(skin="#e9b891", hair="grey", hair_shape="short", top="#e9e9e4", bottom="#e9e9e4", top_style="suit",
                         bottom_style="trousers", item="cane", item_colour="glow_blue", shoes="#d6d6d2", trim="#2a8fe0", size=1.1)),
    ("Trent", dict(skin="skin_tan", hair="blonde", hair_shape="spiky", top="red", bottom="khaki", top_style="shirt",
                   bottom_style="shorts", item="sunglasses", size=1.02)),
    ("Missus Gable", dict(skin="#f0c8a8", hair="#e4e4e8", hair_shape="bun", top="purple", bottom="purple", top_style="shirt",
                          bottom_style="skirt", item="roller", shoes="#1b1b1f", size=0.95)),
    ("Street guard", dict(skin="skin_dark", hair="black", hair_shape="short", top="grey", bottom="#1f2026", top_style="armor",
                          bottom_style="trousers", item="flashlight", shoes="#1b1b1f", size=1.12)),
)

CAST_FILE = None          # set by make.py: the viewer's cast.json (a list of {"name": ..., "look": {make_character inputs}})


def cast_list():
    """The cast to build: the viewer's cast.json if there is one, else the default cast above."""
    if CAST_FILE and _os.path.exists(CAST_FILE):
        data = _json.load(open(CAST_FILE, encoding="utf-8"))
        return tuple((c["name"], dict(c.get("look", {}))) for c in data)
    return CAST


def _new_place(name, area, area_centre=(0.0, 0.0)):
    coll = _collection("PLACE " + name)
    x0 = PLACE_X[name]
    coll["kit_place"] = name
    coll["kit_origin"] = (x0, 0.0, 0.0)
    coll["kit_area"] = (float(area[0]), float(area[1]))
    coll["kit_area_centre"] = (x0 + area_centre[0], area_centre[1], 0.0)
    return coll, x0


def _spot(coll, place, spot, loc):
    e = bpy.data.objects.new("SPOT %s / %s" % (place, spot), None)
    e.empty_display_type = "SPHERE"
    e.empty_display_size = 0.15
    coll.objects.link(e)
    e.location = loc
    e["kit_place"] = place
    e["kit_spot"] = spot
    return e


def build_cast():
    """Builds MY HERO and MY CAST, standing together in their own spot, away from the places."""
    coll = _collection("CAST")
    ground((CAST_AT[0], CAST_AT[1] + 1, 0), size=(12, 8), colour="#cfd6dd", patches=6, seed=9, collection=coll, name="cast floor")
    made = {}
    cl = cast_list()
    n = len(cl)
    for i, (name, look) in enumerate(cl):
        x = CAST_AT[0] + (i - (n - 1) / 2.0) * 1.25
        made[name] = make_character(name, loc=(x, CAST_AT[1], 0), collection=coll, **look)
    return made


def build_town_square():
    """Place 1: the town square with a big spotlight."""
    name = "TOWN SQUARE"
    c, x = _new_place(name, (18, 18), (0, 4))
    k = dict(collection=c)
    ground((x, -3, 0), size=(34, 40), colour="paving", paved=True, patches=10, seed=11, **k)
    b = Build()
    b.cyl(4.6, 0.03, (0, 0, 0.012), mat("#e9dcc0", rough=0.85), seg=40)
    b.cyl(4.2, 0.03, (0, 0, 0.018), mat("#d8c49c", rough=0.85), seg=40)
    b.cyl(2.3, 0.03, (0, 0, 0.024), mat("#efe6d2", rough=0.85), seg=32)
    for i in range(12):
        a = i / 12 * math.tau
        b.box((0.5, 0.5, 0.2), (math.cos(a) * 4.9, math.sin(a) * 4.9, 0.1), "stone", rot=(0, 0, math.degrees(a)), bevel=0.03, seg=1)
    _place(b, "plaza circle", (x, 0, 0), 0, c, weighted=False)
    spotlight((x - 5.4, 4.6, 0), target=(x, 0.2, 0), height=7.5, beam=2.0, **k)
    for i, (dx, h, colr, br) in enumerate(((-13.5, 12, "#c8ccd6", False), (-7.2, 14, "brick", True), (-0.6, 16, "#e8d9a8", False),
                                           (6.2, 13, "#b9c4d6", False), (12.6, 12, "darkbrick", True))):
        tall_block((x + dx, 13.5, 0), size=(6.0, 5, h), colour=colr, brick=br, rows=int(h // 2), cols=3, seed=i, name="tall block %d" % (i + 1), **k)
    house((x - 10.5, 1.0, 0), size=(4.6, 3.8, 3.2), colour="cream", roof="#c9523d", rot=90, name="board house left 1", **k)
    house((x - 10.5, 6.8, 0), size=(4.6, 3.8, 4.6), colour="#bfe0c8", roof="#4a7fb8", rot=90, name="board house left 2", **k)
    house((x + 10.5, 1.0, 0), size=(4.6, 3.8, 3.2), colour="#f6d7a8", roof="#8a4fd0", rot=-90, name="board house right 1", **k)
    house((x + 10.5, 6.8, 0), size=(4.6, 3.8, 4.6), colour="#f3c3c3", roof="#c9523d", rot=-90, awning="yellow", name="board house right 2", **k)
    market_stand((x + 5.6, 5.4, 0), colour="red", seed=2, rot=-20, **k)
    market_stand((x - 2.2, 8.6, 0), colour="blue", seed=5, **k)
    for i, (dx, dy, r) in enumerate(((-4.3, -3.4, 0), (4.3, -3.4, 180), (-6.6, 8.6, 0), (7.2, 9.2, 180))):
        street_lamp((x + dx, dy, 0), rot=r, name="street lamp %d" % (i + 1), **k)
    bench((x - 3.4, 5.6, 0), rot=25, name="bench 1", **k)
    bench((x + 2.6, 7.4, 0), rot=-12, name="bench 2", **k)
    for i, (dx, dy) in enumerate(((-7.4, 3.9), (7.6, 3.6), (-8.0, -2.6), (8.0, -2.6), (2.8, 10.4))):
        tree((x + dx, dy, 0), height=3.4 + (i % 3) * 0.5, seed=20 + i, **k)
    fence((x - 6.6, -4.6, 0), length=4.4, name="fence left", **k)
    fence((x + 6.6, -4.6, 0), length=4.4, name="fence right", **k)
    crate((x + 7.3, 5.9, 0), size=0.7, rot=15, name="crate 1", **k)
    crate((x + 7.9, 5.2, 0), size=0.5, rot=-20, name="crate 2", **k)
    crate((x + 7.4, 5.85, 0.7), size=0.45, rot=40, name="crate 3", **k)
    barrel((x - 4.2, 9.0, 0), name="barrel 1", **k)
    barrel((x - 4.9, 8.5, 0), height=0.75, name="barrel 2", **k)
    bin_can((x + 4.9, -3.2, 0), **k)
    plant_pot((x - 3.5, -3.6, 0), seed=3, name="plant 1", **k)
    plant_pot((x + 3.5, 8.9, 0), seed=4, name="plant 2", **k)
    scatter((x, -3.6, 0), size=(15, 3.6), kind="both", count=34, seed=3, **k)
    scatter((x, 9.6, 0), size=(15, 2.5), kind="stones", count=14, seed=4, **k)
    s = sign("TOWN SQUARE", (x + 5.6, 9.6, 0), size=0.5, height=3.3, **k)
    s["kit_place_sign"] = name
    for i, (dx, dy, dz, sz) in enumerate(((-9, 20, 21, 3.2), (-1, 24, 24, 4.0), (8, 21, 22, 3.0), (15, 19, 19, 2.4), (-16, 18, 18, 2.6))):
        cloud((x + dx, dy, dz), size=sz, seed=30 + i, name="cloud %d" % (i + 1), **k)
    crowd((x - 4.6, 4.2, 0), count=6, spread=(4.4, 3.4), seed=11, look_at=(x, 0), name="Square crowd ", collection=c)
    far_crowd((x + 1.0, 10.3, 0), count=26, spread=(17, 1.6), seed=12, collection=c, name="square far crowd")
    for spot, p in (("centre", (0, 0)), ("spotlight", (0, 0.2)), ("left", (-2.6, 0.3)), ("right", (2.6, 0.3)), ("front", (0, -3.0)),
                    ("stand", (4.6, 4.0)), ("bench", (-3.0, 4.6)), ("crowd", (-4.6, 4.2)), ("back", (0, 6.5))):
        _spot(c, name, spot, (x + p[0], p[1], 0))
    return c


def build_brick_street():
    """Place 2: the brick street with street lamps, and a dark brick alley by the bakery."""
    name = "BRICK STREET"
    c, x = _new_place(name, (18, 16), (0, 3))
    k = dict(collection=c)
    ground((x, -3, 0), size=(34, 42), colour="#b98a6c", paved=True, patches=8, seed=21, **k)
    road((x, -1.6, 0), length=34, width=4.6, colour="#8a5a48", lines=False, **k)
    # the row of brick houses: fronts at y = 3.2, they reach back to y = 11.2. The alley is the gap x 1.0 .. 4.0
    house((x - 2.6, 7.2, 0), size=(7.0, 8.0, 6.2), colour="brick", brick=True, roof="#5a3a32", awning="#f28a2e", name="bakery", **k)
    bs = sign("BAKERY", (x - 2.6, 3.05, 0), size=0.42, height=3.55, posts=False, colour="#fff3d6", text_colour="#7a3b1e", name="sign BAKERY", **k)
    bs["kit_place_sign"] = name
    house((x + 7.6, 7.2, 0), size=(7.0, 8.0, 7.4), colour="#a34a3a", brick=True, roof="#3e4450", name="brick house right", **k)
    house((x - 10.4, 7.2, 0), size=(7.6, 8.0, 5.4), colour="#c06a4a", brick=True, roof="#5a3a32", awning="green", name="brick shop left", **k)
    tall_block((x + 15.0, 8.0, 0), size=(6.4, 8, 11), colour="darkbrick", brick=True, rows=5, cols=3, lit=0.3, seed=3, name="brick block right", **k)
    tall_block((x - 17.0, 8.0, 0), size=(5.0, 8, 10), colour="#8a4636", brick=True, rows=5, cols=2, lit=0.3, seed=4, name="brick block left", **k)
    for i, (dx, h, colr) in enumerate(((-12, 14, "darkbrick"), (-4.5, 16, "#7d3f33"), (3.5, 15, "darkbrick"), (11.5, 14, "#6b382e"))):
        tall_block((x + dx, 15.5, 0), size=(7.6, 5, h), colour=colr, brick=True, rows=int(h // 2), cols=3, lit=0.25, seed=10 + i,
                   name="back brick block %d" % (i + 1), **k)
    # the dark alley
    b = Build()
    b.box((3.0, 8.4, 0.03), (0, 0, 0.012), brick_mat("#4a3a38", floor=True, brick=(0.5, 0.25)), bevel=0)
    b.box((3.0, 0.3, 7.0), (0, 4.3, 3.5), brick_mat("#4e2a24"), bevel=0)
    b.box((0.9, 0.08, 1.9), (0.5, 4.12, 0.95), "#2c2f36", bevel=0.015)
    b.cyl(0.07, 6.0, (-1.38, 2.0, 3.0), "#5c6570", seg=8)
    b.cyl(0.07, 5.0, (1.38, -1.0, 2.5), "#5c6570", seg=8)
    b.cyl(0.55, 0.012, (0.3, -1.2, 0.03), mat("#2c3a48", rough=0.03), seg=14)
    b.box((1.2, 0.05, 0.8), (-0.6, 4.1, 2.4), "#6e7078", bevel=0.01, seg=1)
    _place(b, "dark alley", (x + 2.5, 7.2, 0), 0, c, weighted=False)
    bin_can((x + 1.55, 5.0, 0), colour="#3f4650", name="alley bin 1", **k)
    bin_can((x + 1.6, 5.8, 0), colour="#4a5340", name="alley bin 2", **k)
    crate((x + 3.45, 6.6, 0), size=0.7, colour="darkwood", rot=8, name="alley crate 1", **k)
    crate((x + 3.5, 6.55, 0.7), size=0.5, colour="darkwood", rot=30, name="alley crate 2", **k)
    crate((x + 3.4, 8.9, 0), size=0.6, colour="darkwood", rot=-12, name="alley crate 3", **k)
    barrel((x + 1.6, 9.6, 0), colour="#5a4634", name="alley barrel", **k)
    street_lamp((x + 1.25, 3.0, 0), height=3.0, lit=False, rot=0, name="broken alley lamp", **k)
    # the street
    for i, dx in enumerate((-13.5, -7.0, -0.2, 6.2, 12.6)):
        street_lamp((x + dx, 1.3, 0), rot=-90, name="street lamp %d" % (i + 1), **k)
    table((x - 5.2, 2.2, 0), size=(0.9, 0.9, 0.7), colour="#f4f4f0", name="bakery table", **k)
    chair((x - 6.1, 2.2, 0), rot=-90, name="bakery chair 1", **k)
    chair((x - 4.3, 2.2, 0), rot=90, name="bakery chair 2", **k)
    crate((x - 0.2, 2.75, 0), size=0.55, name="bread crate 1", **k)
    crate((x + 0.25, 2.7, 0.55), size=0.4, rot=20, name="bread crate 2", **k)
    plant_pot((x - 4.7, 2.95, 0), seed=7, name="bakery plant 1", **k)
    plant_pot((x - 0.75, 2.95, 0), seed=8, name="bakery plant 2", **k)
    bench((x + 7.8, 2.6, 0), name="bench", **k)
    bin_can((x + 5.2, 2.6, 0), name="street bin", **k)
    barrel((x - 9.0, 2.7, 0), name="barrel", **k)
    tree((x - 14.8, 2.2, 0), height=3.8, seed=41, **k)
    tree((x + 11.4, 2.4, 0), height=3.4, seed=42, **k)
    fence((x - 12.5, -4.6, 0), length=5, colour="#3a3f4a", name="iron fence left", **k)
    fence((x + 12.5, -4.6, 0), length=5, colour="#3a3f4a", name="iron fence right", **k)
    scatter((x, -4.6, 0), size=(18, 1.6), kind="stones", count=22, seed=6, **k)
    s = sign("BRICK STREET", (x + 9.6, 1.9, 0), size=0.4, height=2.9, name="sign BRICK STREET", **k)
    s["kit_place_sign"] = name
    for i, (dx, dy, dz, sz) in enumerate(((-10, 24, 24, 3.4), (2, 26, 27, 4.0), (12, 22, 23, 2.8), (-18, 20, 20, 2.6))):
        cloud((x + dx, dy, dz), size=sz, seed=50 + i, name="cloud %d" % (i + 1), **k)
    crowd((x - 8.6, 0.6, 0), count=5, spread=(4.6, 2.0), seed=21, name="Street crowd ", collection=c)
    far_crowd((x + 11.5, 0.2, 0), count=18, spread=(9, 2.6), seed=22, collection=c, name="street far crowd")
    for place, spots in ((name, (("centre", (0, -1.2)), ("street", (0, -1.2)), ("bakery", (-2.6, 1.9)), ("alley", (2.5, 6.4)),
                                 ("alley mouth", (2.5, 2.6)), ("lamp", (-0.2, 0.4)), ("left", (-5.5, -1.0)), ("right", (6.5, -1.0)),
                                 ("table", (-5.2, 1.2)))),
                         ("ALLEY", (("centre", (2.5, 6.4)), ("mouth", (2.5, 2.6)), ("back", (2.5, 9.6)), ("bins", (2.2, 5.3))))):
        for spot, p in spots:
            _spot(c, place, spot, (x + p[0], p[1], 0))
    return c


def build_glass_tower():
    """Place 3: Mayor Silas's high glass tower above factory smoke. People stand on its top floor (z = 0)."""
    name = "GLASS TOWER"
    c, x = _new_place(name, (13, 11), (0, 0.5))
    k = dict(collection=c)
    tall_block((x, 0.5, -30.2), size=(13.4, 11.4, 30), colour="#8fb9cf", glass=True, rows=12, cols=5, name="glass tower", **k)
    b = Build()
    b.box((13.0, 11.0, 0.2), (0, 0, -0.1), mat("#e8edf2", rough=0.25), bevel=0)
    for i in range(1, 8):
        b.box((0.03, 11.0, 0.01), (-6.5 + i * 13.0 / 8, 0, 0.004), "#b9c4d0", bevel=0)
    for j in range(1, 7):
        b.box((13.0, 0.03, 0.01), (0, -5.5 + j * 11.0 / 7, 0.004), "#b9c4d0", bevel=0)
    for sx in (-1, 1):
        b.box((0.4, 0.4, 5.0), (sx * 6.3, 5.3, 2.5), "#eef3f6", bevel=0.05, seg=1)
        b.box((0.4, 0.4, 5.0), (sx * 6.3, -5.3, 2.5), "#eef3f6", bevel=0.05, seg=1)
        b.box((0.3, 11.0, 0.3), (sx * 6.3, 0, 4.9), "#eef3f6", bevel=0.04, seg=1)
    b.box((13.0, 0.3, 0.3), (0, 5.3, 4.9), "#eef3f6", bevel=0.04, seg=1)
    floor = _place(b, "tower top floor", (x, 0.5, 0), 0, c, weighted=False)
    floor["kit_piece"] = "floor"
    glass_wall((x, 5.8, 0), length=12.2, height=4.8, name="glass wall back", **k)
    glass_wall((x - 6.3, 0.5, 0), length=10.2, height=4.8, rot=90, name="glass wall left", **k)
    glass_wall((x + 6.3, 0.5, 0), length=10.2, height=4.8, rot=90, name="glass wall right", **k)
    rug((x, 0.6, 0), size=(5.0, 6.4), colour="#b8303a", **k)
    table((x, 3.2, 0), size=(3.0, 1.1, 0.8), colour="#6e4a2a", name="mayor desk", **k)
    b = Build()
    b.box((0.9, 0.8, 0.14), (0, 0, 0.36), "#b8303a", bevel=0.04)
    b.box((0.9, 0.16, 1.6), (0, 0.36, 1.0), "#b8303a", bevel=0.05)
    b.box((1.04, 0.2, 0.2), (0, 0.36, 1.82), "#e2b93b", bevel=0.05)
    for sx in (-1, 1):
        b.box((0.14, 0.8, 0.5), (sx * 0.48, 0, 0.42), "#e2b93b", bevel=0.04)
        b.box((0.12, 0.12, 0.3), (sx * 0.38, -0.3, 0.15), "#6e4a2a", bevel=0.02, seg=1)
    _place(b, "mayor chair", (x, 4.3, 0), 0, c)
    b = Build()
    b.ball(0.28, (0, 0, 1.25), glow_mat("glow_blue", 1.3), seg=14)
    b.cyl(0.05, 0.3, (0, 0, 0.92), "#e2b93b", seg=8)
    b.cyl(0.2, 0.06, (0, 0, 0.83), "#e2b93b", seg=12)
    b.box((0.5, 0.36, 0.05), (-0.9, -0.1, 0.825), "#f4f4f0", rot=(0, 0, 12), bevel=0)
    b.box((0.3, 0.22, 0.12), (1.0, 0.05, 0.86), "#3a3f4a", bevel=0.02, seg=1)
    _place(b, "desk things", (x, 3.2, 0), 0, c)
    shelf((x - 4.6, 5.2, 0), size=(2.0, 0.4, 2.6), seed=3, name="shelf left", **k)
    shelf((x + 4.6, 5.2, 0), size=(2.0, 0.4, 2.6), seed=4, name="shelf right", **k)
    for i, (dx, dy) in enumerate(((-5.4, -3.6), (5.4, -3.6), (-5.4, 2.2), (5.4, 2.2))):
        plant_pot((x + dx, dy, 0), height=1.5, seed=60 + i, name="tower plant %d" % (i + 1), **k)
    for i, sx in enumerate((-1, 1)):
        b = Build()
        b.cyl(0.05, 3.6, (0, 0, 1.8), "#e2b93b", seg=8)
        b.cyl(0.22, 0.1, (0, 0, 0.05), "#e2b93b", seg=12)
        b.box((1.0, 0.04, 1.5), (0.52 * -sx, 0, 2.75), "#2a8fe0", bevel=0)
        b.box((0.42, 0.05, 0.42), (0.52 * -sx, -0.01, 2.8), glow_mat("#bfeaff", 1.0), rot=(0, 45, 0), bevel=0)
        _place(b, "blue banner %d" % (i + 1), (x + sx * 2.6, 5.2, 0), 0, c)
    bench((x - 4.4, -1.2, 0), colour="#e8edf2", rot=90, name="visitor bench", **k)
    door((x + 5.0, 5.55, 0), size=(1.1, 2.2), colour="#e2b93b", name="gold door", **k)
    b = Build()
    b.cyl(0.42, 0.9, (0, 0, 0.45), "#e8edf2", radius2=0.36, seg=12)
    b.ball(0.34, (0, 0, 1.25), glow_mat("glow_blue", 1.2), seg=14)
    _place(b, "glow lamp left", (x - 2.4, -3.9, 0), 0, c)
    b = Build()
    b.cyl(0.42, 0.9, (0, 0, 0.45), "#e8edf2", radius2=0.36, seg=12)
    b.ball(0.34, (0, 0, 1.25), glow_mat("glow_blue", 1.2), seg=14)
    _place(b, "glow lamp right", (x + 2.4, -3.9, 0), 0, c)
    s = sign("GLASS TOWER", (x - 3.3, 5.45, 0), size=0.34, height=3.6, posts=False, colour="#eef3f6", text_colour="#1e5fa8", name="sign GLASS TOWER", **k)
    s["kit_place_sign"] = name
    # far below and around: factory smoke, chimneys, other tower tops
    b = Build()
    b.box((38, 38, 0.6), (0, 0, -9.0), mat("#8b8d94", rough=1.0), bevel=0)
    rnd = random.Random(77)
    for i in range(70):
        px, py = rnd.uniform(-18, 18), rnd.uniform(-18, 18)
        if abs(px) < 7.4 and abs(py - 0.5) < 6.4:
            continue
        r = rnd.uniform(1.4, 3.2)
        b.ball(r, (px, py, -8.6 + rnd.uniform(0, 1.2)), mat(shade("smoke", rnd.choice((1.0, 1.18, 1.32))), rough=1.0), scale=(1.3, 1.3, 0.75), seg=10)
    sm = _place(b, "factory smoke", (x, 0.5, 0), 0, c, weighted=False)
    sm["kit_piece"] = "smoke"
    for i, (dx, dy, h) in enumerate(((-11, 13, 9), (-4, 16, 11.5), (5, 15, 10), (12, 12, 8.5), (-14, 4, 7), (14, 3, 7.5))):
        chimney((x + dx, dy, -9.0), height=h, seed=80 + i, name="factory chimney %d" % (i + 1), **k)
    for i, (dx, dy, h) in enumerate(((-9, 18.5, 20), (9.5, 18.5, 23), (0.5, 18.8, 17))):
        tall_block((x + dx, dy, -9.0), size=(5.5, 1.6, h), colour="#8fb9cf", glass=True, rows=int(h // 2.4), cols=3, name="far tower %d" % (i + 1), **k)
    for i, (dx, dy, dz, sz) in enumerate(((-12, 10, 9, 3.0), (10, 12, 11, 3.6), (0, 15, 13.5, 3.2), (-16, 0, 6, 2.4), (16, -2, 7, 2.6))):
        cloud((x + dx, dy, dz), size=sz, seed=90 + i, name="cloud %d" % (i + 1), **k)
    for spot, p in (("centre", (0, 0)), ("office", (0, 0)), ("desk", (0, 1.9)), ("chair", (0, 3.75)), ("window", (-3.2, 4.4)),
                    ("door", (4.4, 4.2)), ("edge", (0, -3.6)), ("left", (-2.4, 0)), ("right", (2.4, 0)), ("bench", (-3.6, -1.2))):
        _spot(c, name, spot, (x + p[0], p[1], 0))
    return c


def build_fish_market():
    """Place 4: the empty fish market by the wet stone pier, with the cellar room full of spray cans and a
    computer. The cellar is a real room 30 m in front of the market (y = -30), so cameras can look into it."""
    name = "FISH MARKET"
    c, x = _new_place(name, (18, 15), (0, 1.5))
    k = dict(collection=c)
    ground((x, -7.5, 0), size=(34, 25), colour="#a9adb3", paved=True, patches=10, seed=31, **k)
    water((x, 15.0, -0.25), size=(34, 20), **k)
    b = Build()
    for i in range(17):
        b.box((1.9, 0.6, 0.5), (-16 + i * 2.0, 0, 0.0), "wetstone" if i % 2 else shade("wetstone", 1.2), bevel=0.04, seg=1)
    _place(b, "quay edge", (x, 5.0, 0), 0, c)
    pier((x + 4.6, 5.2, 0), length=12.0, width=3.4, stone=True, name="wet stone pier", **k)
    for i, (dx, dy, colr, r) in enumerate(((1.4, 9.0, "#e2423a", 80), (8.0, 11.0, "#2f6fe0", 100), (-5.0, 8.0, "#f6c93b", 10), (-11.0, 10.5, "#3fb85a", -15))):
        boat((x + dx, dy, -0.42), colour=colr, rot=r, name="boat %d" % (i + 1), **k)
    for i, (dx, dy, colr, r) in enumerate(((-6.4, 2.0, "#2f6fe0", 0), (-2.9, 2.0, "#e6e6e2", 0), (-9.4, -1.6, "#1fa7a0", 90), (8.6, 1.2, "#2f6fe0", -90))):
        market_stand((x + dx, dy, 0), colour=colr, goods=False, rot=r, seed=i, name="empty stand %d" % (i + 1), **k)
    house((x - 13.5, 0.2, 0), size=(6.5, 5.0, 4.6), colour="#9db7c4", roof="#3e4450", rot=90, name="boat house", **k)
    house((x + 13.5, -0.4, 0), size=(6.5, 5.0, 5.2), colour="#c8b08a", roof="#7a3b2e", rot=-90, name="warehouse", **k)
    b = Build()
    for i in range(6):
        b.cyl(1.5 - i * 0.14, 2.0, (0, 0, 1.0 + i * 2.0), "#e2423a" if i % 2 == 0 else "#f4f4f0", radius2=1.36 - i * 0.14, seg=14)
    b.cyl(1.2, 0.25, (0, 0, 12.1), "#3a3f4a", seg=14)
    b.cyl(0.6, 1.2, (0, 0, 12.8), mat("#fff3a8", emit=2.0), seg=10)
    b.cyl(0.85, 0.5, (0, 0, 13.6), "#3a3f4a", radius2=0.1, seg=12)
    b.box((7, 5, 1.2), (0, 0, 0.2), "stone", bevel=0.2, seg=1)
    _place(b, "lighthouse", (x - 8.5, 21.5, -0.5), 0, c)
    b = Build()
    for i, (dx, hh, ww) in enumerate(((-16, 4.5, 7), (-9, 6.5, 8), (-1, 5.0, 9), (7, 7.0, 8), (15, 5.5, 8))):
        b.box((ww, 3.0, hh * 2), (dx, 0, 0), shade("#6fae8b", 0.85 + (i % 2) * 0.2), bevel=0.8, seg=2)
    _place(b, "far hills", (x, 27.0, -0.4), 0, c)
    for i, (dx, dy, r) in enumerate(((-11.8, 4.0, 0), (-1.0, 4.0, 0), (10.6, 4.0, 180))):
        street_lamp((x + dx, dy, 0), lit=False, rot=r, name="market lamp %d" % (i + 1), **k)
    fence((x - 6.2, 4.45, 0), length=9.0, colour="#5c6570", height=0.8, name="quay rail left", **k)
    fence((x + 10.6, 4.45, 0), length=7.2, colour="#5c6570", height=0.8, name="quay rail right", **k)
    for i, (dx, dy, sz, r, dz) in enumerate(((0.4, 2.3, 0.7, 10, 0), (1.15, 2.2, 0.55, -18, 0), (0.5, 2.3, 0.5, 35, 0.7), (-8.0, 2.9, 0.6, 5, 0),
                                             (6.0, -2.4, 0.65, 20, 0), (6.6, -2.9, 0.5, -10, 0))):
        crate((x + dx, dy, dz), size=sz, colour="#b9a98a", rot=r, name="empty crate %d" % (i + 1), **k)
    for i, (dx, dy) in enumerate(((2.3, 3.4), (-11.0, 2.6), (11.4, 3.0))):
        barrel((x + dx, dy, 0), colour="#6f8fa3", name="fish barrel %d" % (i + 1), **k)
    table((x + 3.0, -0.4, 0), size=(1.8, 0.8, 0.8), colour="#b9c4d0", name="empty fish table", **k)
    hatch((x - 2.4, -2.4, 0), **k)
    bin_can((x - 4.6, -3.4, 0), name="market bin", **k)
    scatter((x, -5.6, 0), size=(22, 2.6), kind="stones", count=26, seed=8, **k)
    s = sign("FISH MARKET", (x - 4.6, 3.75, 0), size=0.52, height=3.5, colour="#dfeaf2", text_colour="#1e4f7a", name="sign FISH MARKET", **k)
    s["kit_place_sign"] = name
    for i, (dx, dy, dz, sz) in enumerate(((-10, 26, 16, 3.6), (3, 30, 19, 4.2), (13, 25, 15, 3.0), (-18, 22, 13, 2.6))):
        cloud((x + dx, dy, dz), size=sz, seed=110 + i, name="cloud %d" % (i + 1), **k)
    for spot, p, z in (("centre", (0, 0), 0), ("market", (0, 0), 0), ("stands", (-4.6, 0.4), 0), ("hatch", (-2.4, -1.3), 0),
                       ("quay", (0.6, 3.4), 0), ("pier", (4.6, 9.0), 0.465), ("pier end", (4.6, 15.6), 0.465), ("left", (-2.6, -0.6), 0),
                       ("right", (2.6, -1.4), 0)):
        _spot(c, name, spot, (x + p[0], p[1], z))
    # ---- the cellar room ----
    cy = -30.0
    room((x, cy, 0), size=(8.0, 7.0, 4.6), wall="#5b5f6b", floor="#70747d", stone=True, window=False, lid="#33363d", name="cellar room", **k)
    b = Build()
    for i in range(4):
        b.box((8.0, 0.3, 0.3), (0, -2.4 + i * 1.7, 4.4), "#4a3a2c", bevel=0.03, seg=1)
    b.cyl(0.09, 7.6, (0, 3.3, 3.5), "#7d8794", rot=(0, 90, 0), seg=8)
    b.cyl(0.07, 3.5, (-3.8, 3.3, 1.75), "#7d8794", seg=8)
    b.cyl(0.02, 1.3, (0.4, -0.4, 3.75), "#22242a", seg=6)
    b.cyl(0.26, 0.2, (0.4, -0.4, 3.05), "#3a3f4a", radius2=0.08, seg=12)
    b.ball(0.13, (0.4, -0.4, 2.93), mat("#fff3a8", emit=6.0), seg=10)
    _place(b, "cellar beams and lamp", (x, cy, 0), 0, c)
    lamp = bpy.data.lights.new("cellar lamp light", "POINT")
    lamp.energy = 500.0
    lamp.color = col("#ffe9bd")[:3]
    lamp.shadow_soft_size = 0.4
    lamp_ob = bpy.data.objects.new("cellar lamp light", lamp)
    c.objects.link(lamp_ob)
    lamp_ob.location = (x + 0.4, cy - 0.4, 2.8)
    computer((x + 1.6, cy + 2.9, 0), words="", name="cellar computer", **k)
    chair((x + 1.5, cy + 2.0, 0), colour="#3a3f4a", rot=180, name="cellar chair", **k)
    shelf((x - 2.3, cy + 3.25, 0), size=(2.2, 0.36, 2.2), seed=2, name="cellar shelf 1", **k)
    crate((x - 2.6, cy - 1.6, 0), size=0.7, colour="darkwood", rot=12, name="cellar crate 1", **k)
    crate((x + 3.3, cy - 0.6, 0), size=0.6, colour="darkwood", rot=-8, name="cellar crate 2", **k)
    table((x - 0.9, cy + 3.0, 0), size=(1.5, 0.7, 0.8), colour="#5a4634", name="work table", **k)
    stairs((x + 3.45, cy + 0.6, 0), steps=9, width=1.0, colour="#70747d", name="cellar stairs", **k)
    barrel((x - 3.4, cy - 2.7, 0), colour="#2a8fe0", name="paint barrel", **k)
    rug((x + 1.0, cy + 0.6, 0), size=(2.6, 1.8), colour="#7a4a2b", name="cellar rug", **k)
    for place, spots in ((name, (("cellar", (0, 0.2)), ("cellar desk", (1.5, 1.6)), ("cellar stairs", (2.5, -0.4)), ("cellar shelf", (-2.2, 2.3)))),
                         ("CELLAR", (("centre", (0, 0.2)), ("desk", (1.5, 1.6)), ("stairs", (2.5, -0.4)), ("shelf", (-2.2, 2.3)),
                                     ("left", (-1.2, 0.2)), ("right", (1.2, 0.2))))):
        for spot, p in spots:
            _spot(c, place, spot, (x + p[0], cy + p[1], 0))
    c["kit_cellar_centre"] = (x, cy, 0.0)
    c["kit_cellar_area"] = (8.0, 7.0)
    return c


def build_home():
    """Place 5: HOME, a living room (open to the camera on -Y) with a sofa, a TV, a shelf, a rug, a table, a door
    and a window, warm lamp light, and a street of houses outside."""
    name = "HOME"
    c, x = _new_place(name, (8, 7), (0, 0))
    k = dict(collection=c)
    room((x, 0, 0), size=(9.0, 7.5, 5.2), wall="#e8d6b8", floor="wood", window=True, name="living room", **k)
    rug((x, 0.2, 0), size=(3.6, 2.4), colour="#b8483a", name="living room rug", **k)
    b = Build()                                   # the sofa, its back to the back wall
    b.box((2.6, 0.9, 0.42), (0, 0, 0.21), "#3f6fb0", bevel=0.06, seg=2)
    b.box((2.6, 0.25, 0.55), (0, 0.33, 0.68), "#365f98", bevel=0.06, seg=2)
    for sx in (-1, 1):
        b.box((0.25, 0.9, 0.6), (sx * 1.3, 0, 0.3), "#365f98", bevel=0.06, seg=2)
    for i in (-1, 0, 1):
        b.box((0.78, 0.7, 0.12), (i * 0.82, -0.05, 0.48), "#4a7cc0", bevel=0.05, seg=2)
    _place(b, "sofa", (x, 2.4, 0), 0, c)
    table((x, 0.9, 0), size=(1.3, 0.7, 0.42), colour="wood", name="low table", **k)
    screen("", (x - 3.6, 0.4, 0), size=0.2, width=1.6, stand=0.75, rot=-90, name="tv", **k)
    table((x - 3.75, 0.4, 0), size=(0.6, 1.8, 0.7), colour="darkwood", rot=0, name="tv stand", **k)
    shelf((x + 3.4, 3.4, 0), size=(1.6, 0.34, 2.1), seed=7, name="bookshelf", **k)
    chair((x + 2.1, 0.6, 0), colour="#c9523d", rot=-60, name="arm chair", **k)
    plant_pot((x - 3.9, 3.3, 0), seed=8, name="room plant", **k)
    door((x + 4.45, -1.4, 0), rot=90, name="front door", **k)
    lamp = bpy.data.lights.new("room lamp light", "POINT")
    lamp.energy = 650.0
    lamp.color = col("#ffe3b8")[:3]
    lamp.shadow_soft_size = 0.6
    lo = bpy.data.objects.new("room lamp light", lamp)
    c.objects.link(lo)
    lo.location = (x, 0.0, 3.0)
    for i, (dx, colr, h) in enumerate(((-9, "#c06a4a", 7), (-2, "#e8d9a8", 9), (5, "#b9c4d6", 8), (12, "brick", 7))):
        tall_block((x + dx, 12.0, 0), size=(6.0, 4.0, h), colour=colr, brick=(colr == "brick"), rows=3, cols=3, seed=40 + i,
                   name="house outside %d" % (i + 1), **k)
    for spot, p in (("centre", (0, -0.4)), ("sofa", (0, 2.2)), ("tv", (-2.6, 0.4)), ("shelf", (3.0, 2.8)), ("door", (3.8, -1.4)),
                    ("left", (-1.4, -0.4)), ("right", (1.4, -0.4)), ("table", (0, 0.3)), ("window", (2.0, 3.0))):
        _spot(c, name, spot, (x + p[0], p[1], 0))
    return c


def _shadow_shape_upright(b, height, loc, m):
    """The shadow shape standing up on a wall (for plans and posters)."""
    L = height
    for px, y0, y1, w in ((-0.105, 0.00, 0.40, 0.17), (0.105, 0.00, 0.40, 0.17), (0.0, 0.38, 0.71, 0.44),
                          (-0.305, 0.40, 0.70, 0.17), (0.305, 0.40, 0.70, 0.17), (0.0, 0.70, 0.97, 0.38)):
        b.box((w * L / 1.5, 0.02, (y1 - y0) * L), (loc[0] + px * L / 1.5, loc[1], loc[2] + (y0 + y1) / 2 * L), m, bevel=0)


def build_series():
    """Builds EVERYTHING again from nothing: file setup, the cast, and five places 40 m apart (TOWN SQUARE,
    BRICK STREET, GLASS TOWER, FISH MARKET with its CELLAR, HOME).
    Returns the same thing as load_series()."""
    clear_scene()
    setup_file()
    build_cast()
    build_town_square()
    build_brick_street()
    build_glass_tower()
    build_fish_market()
    build_home()
    scene = bpy.context.scene
    scene["kit_series"] = SERIES_RULE
    scene["kit_version"] = KIT_VERSION
    scene.frame_set(1)
    return load_series()


def load_series():
    """Finds my characters and places again in a file that is already built (no rebuilding). Returns a dict:
      hero            the hero (the empty at the feet)
      cast            {name: character} for every named person, the hero too
      crowd           the crowd characters
      places          {place name: {"collection", "origin", "area", "area_centre", "spots": {spot: point}, "signs": [...]}}
      rule            the rule of the series
    Use put(character, "PLACE NAME", "spot", frame) to stand someone in a place."""
    out = {"hero": None, "cast": {}, "crowd": [], "places": {}, "rule": SERIES_RULE}
    for o in bpy.data.objects:
        if o.get("kit_char") is None or o.parent is not None:
            continue
        if o.get("kit_crowd"):
            out["crowd"].append(o)
        else:
            out["cast"][o["kit_char"]] = o
            if o.get("kit_hero"):
                out["hero"] = o
    for coll in bpy.data.collections:
        pname = coll.get("kit_place")
        if pname is None:
            continue
        out["places"][pname] = {"collection": coll, "origin": Vector(coll["kit_origin"]), "area": tuple(coll["kit_area"]),
                                "area_centre": Vector(coll["kit_area_centre"]), "spots": {},
                                "signs": [o for o in coll.all_objects if o.get("kit_place_sign") is not None]}
    for o in bpy.data.objects:
        if o.get("kit_spot") is None:
            continue
        pname = o.get("kit_place")
        if pname not in out["places"]:                       # ALLEY and CELLAR are rooms inside a bigger place
            owner = o.users_collection[0]
            out["places"][pname] = {"collection": owner, "origin": Vector(owner.get("kit_origin", (0, 0, 0))), "area": (3.0, 8.0),
                                    "area_centre": o.matrix_world.translation.copy(), "spots": {}, "signs": []}
            if pname == "CELLAR" and owner.get("kit_cellar_centre") is not None:
                out["places"][pname]["area"] = tuple(owner["kit_cellar_area"])
                out["places"][pname]["area_centre"] = Vector(owner["kit_cellar_centre"])
        out["places"][pname]["spots"][o["kit_spot"]] = o.matrix_world.translation.copy()
    return out


def count_things(place):
    """How many separate things a place holds (a whole character counts as one, spots and lights do not count)."""
    info = load_series()["places"][place]
    n = 0
    for o in info["collection"].all_objects:
        if o.parent is None and o.type in ("MESH", "EMPTY") and o.get("kit_spot") is None:
            n += 1
    return n


def hide_place_signs(hidden=True, frame=None):
    """Hides (or shows again) the kit's own place signs. With a frame the change is keyed on that frame."""
    for o in bpy.data.objects:
        if o.get("kit_place_sign") is None:
            continue
        for ob in [o] + list(o.children_recursive):
            ob.hide_render = hidden
            ob.hide_viewport = hidden
            if frame is not None:
                _key(ob, "hide_render", frame, interp="CONSTANT")
                _key(ob, "hide_viewport", frame, interp="CONSTANT")


# ----------------------------------------------------------------------------
# STEP 7 - SHOW ME  /  STEP 8 - SAVE
# ----------------------------------------------------------------------------
FACE_LIST = ("calm", "happy", "sad", "shocked", "angry", "thinking")


def show_me(folder, other="Kael", place="TOWN SQUARE"):
    """Renders the five STEP 7 test pictures (540 x 960) into `folder`. Returns {picture: camera really used}."""
    import os
    s = load_series()
    hero, buddy = s["hero"], s["cast"][other]
    used = {}
    put(hero, place, "centre", frame=1, facing=0)
    put(buddy, place, "centre", frame=1, offset=(1.1, 0.0), facing=-20)
    set_face(hero, "calm", frame=1)
    c1 = add_camera("HERO MEDIUM", "STILL", hero, 1, 10, name="TEST 1 hero")
    used["1-hero.png"] = snap(os.path.join(folder, "1-hero.png"), frame=5)
    set_face(hero, "shocked", frame=11)
    add_camera("FACE CLOSE", "STILL", hero, 11, 20, name="TEST 2 face")
    used["2-face-shocked.png"] = snap(os.path.join(folder, "2-face-shocked.png"), frame=15)
    a = s["places"][place]["area"]
    add_camera("WIDE FROM ABOVE", "STILL", tuple(s["places"][place]["area_centre"]), 21, 30, area=a, name="TEST 3 place")
    used["3-place.png"] = snap(os.path.join(folder, "3-place.png"), frame=25)
    set_face(hero, "calm", frame=31)
    add_camera("TWO SHOT", "STILL", hero, 31, 40, who=[hero, buddy], name="TEST 4 two shot")
    used["4-two-shot.png"] = snap(os.path.join(folder, "4-two-shot.png"), frame=35)
    tiles = []
    for i, face in enumerate(FACE_LIST):
        f0 = 41 + i * 10
        set_face(hero, face, frame=f0)
        add_camera("FACE CLOSE", "STILL", hero, f0, f0 + 9, name="TEST 5 " + face)
        pth = os.path.join(folder, "5-face-%s.png" % face)
        used[os.path.basename(pth)] = snap(pth, frame=f0 + 5, size=(270, 480))
        tiles.append(pth)
    sheet(tiles, os.path.join(folder, "5-six-faces.png"), cols=3)
    for p in tiles:
        os.remove(p)
    bpy.context.scene.frame_set(1)
    return used


def clean_up():
    """STEP 8: removes the test cameras, timeline markers and every key, puts the cast back in their own spot
    and sets every face to calm. The saved kit has no animation in it."""
    scene = bpy.context.scene
    scene.timeline_markers.clear()
    for o in [o for o in bpy.data.objects if o.type == "CAMERA"]:
        bpy.data.objects.remove(o)
    scene.camera = None
    for o in bpy.data.objects:
        if o.animation_data:
            o.animation_data_clear()
    s = load_series()
    cl = cast_list()
    n = len(cl)
    for i, (name, _look) in enumerate(cl):
        ch = s["cast"].get(name)
        if ch is None:
            continue
        ch.location = (CAST_AT[0] + (i - (n - 1) / 2.0) * 1.25, CAST_AT[1], 0.0)
        ch.rotation_euler = (0.0, 0.0, 0.0)
        set_face(ch, "calm")
    scene.frame_set(1)
    return {"cameras": 0, "markers": len(scene.timeline_markers),
            "animated": sum(1 for o in bpy.data.objects if o.animation_data and o.animation_data.action)}
