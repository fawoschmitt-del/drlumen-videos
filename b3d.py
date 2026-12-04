"""Blender (bpy) toolkit for Dr. Lumen in real 3D.
- Dr. Lumen as a Blender model (build_lumen) + animated pose loops (python b3d.py host -> cache3d/host/)
- the 3D background (python b3d.py bg -> cache3d/bg.png)
- helpers for 3D illustrations per beat (episodes define SCENES3D = {key: fn(S)}, see episodes/tickle.py)
Rendering is Cycles on CPU. Everything that never changes is cached in cache3d/ (committed to the repo).
Coordinates: x right, y away from the camera, z up. The camera looks along +y.
"""
import bpy, math, os, sys, time
from mathutils import Vector, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
C3 = os.path.join(HERE, 'cache3d')
FONT_A = os.path.join(HERE, 'fonts', 'Anton-Regular.ttf')
FONT_I = os.path.join(HERE, 'fonts', 'Inter-Black.otf')

# palette (same as explainer.py), linear-ish floats
def srgb(c):
    c = [x / 255 if x > 1 else x for x in c]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1,)
INK = (22, 20, 40); YEL = (255, 214, 64); PINK = (255, 92, 140); CYAN = (70, 210, 255); GRN = (90, 220, 130)
WHITE = (250, 248, 242); RED = (230, 40, 60); ORANGE = (255, 150, 50); PURPLE = (150, 100, 255); GREY = (150, 155, 170)
SKIN = (255, 214, 180); BROWN = (140, 90, 50); BLUE = (60, 120, 255)

# ------------------------------------------------------------------ scene setup
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _M.clear()
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 24
    sc.cycles.use_denoising = True
    try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    except Exception: pass
    sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 2; sc.cycles.transparent_max_bounces = 4
    sc.render.film_transparent = True
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGBA'
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    sc.render.threads_mode = 'AUTO'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bgn = w.node_tree.nodes['Background']; bgn.inputs[0].default_value = (0.32, 0.3, 0.42, 1); bgn.inputs[1].default_value = 0.6
    return sc

def link(ob):
    bpy.context.scene.collection.objects.link(ob); return ob

def camera(loc=(0, -12, 0.2), look=(0, 0, 0.2), lens=85, ortho=None):
    cam = bpy.data.cameras.new('cam'); cam.lens = lens
    if ortho: cam.type = 'ORTHO'; cam.ortho_scale = ortho
    co = link(bpy.data.objects.new('cam', cam)); co.location = loc
    d = Vector(look) - Vector(loc); co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    bpy.context.scene.camera = co
    return co

def area(loc, look=(0, 0, 0), energy=600, size=4, col=(1, 1, 1)):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = energy; l.size = size; l.color = col
    o = link(bpy.data.objects.new('a', l)); o.location = loc
    o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

def studio(key=1.0):
    """soft 3-point light used for the host and the illustrations"""
    area((-5, -7, 6), energy=1500 * key, size=6)
    area((6, -4, 2), energy=500 * key, size=5, col=(1.0, 0.85, 0.75))
    area((2, 6, 5), energy=1400 * key, size=4, col=(0.75, 0.85, 1.0))      # rim from behind

# ------------------------------------------------------------------ materials
_M = {}
def mat(name, col=None, rough=0.4, metal=0.0, emit=0.0, emit_col=None, coat=0.0, trans=0.0, alpha=1.0):
    key = (name, col, rough, metal, emit, emit_col, coat, trans, alpha)
    if key in _M: return _M[key]
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    if col is not None: p.inputs['Base Color'].default_value = srgb(col)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    if coat: p.inputs['Coat Weight'].default_value = coat
    if trans: p.inputs['Transmission Weight'].default_value = trans
    if emit:
        p.inputs['Emission Color'].default_value = srgb(emit_col or col)
        p.inputs['Emission Strength'].default_value = emit
    if alpha < 1:
        p.inputs['Alpha'].default_value = alpha
    _M[key] = m
    return m

def plastic(col, rough=0.35): return mat('plastic', col, rough, coat=0.3)
def glow(col, s=3.0): return mat('glow', col, 0.5, emit=s)
def metal(col=(200, 205, 215), rough=0.25): return mat('metal', col, rough, metal=1.0)

def setmat(ob, m):
    ob.data.materials.clear(); ob.data.materials.append(m); return ob

def smooth(ob, sub=0):
    for p in ob.data.polygons: p.use_smooth = True
    if sub:
        md = ob.modifiers.new('s', 'SUBSURF'); md.levels = sub; md.render_levels = sub
    return ob

# ------------------------------------------------------------------ primitives (all return the object)
def _new(op, **kw):
    op(**kw); ob = bpy.context.active_object
    return ob

def sphere(loc=(0, 0, 0), r=1.0, m=None, scale=(1, 1, 1), seg=48):
    ob = _new(bpy.ops.mesh.primitive_uv_sphere_add, radius=r, location=loc, segments=seg, ring_count=seg // 2)
    ob.scale = scale; smooth(ob)
    if m: setmat(ob, m)
    return ob

def box(loc=(0, 0, 0), size=(1, 1, 1), m=None, bevel=0.08, rot=(0, 0, 0)):
    ob = _new(bpy.ops.mesh.primitive_cube_add, size=1, location=loc, rotation=rot)
    ob.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        md = ob.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 4; md.limit_method = 'NONE'
    smooth(ob)
    for p in ob.data.polygons: p.use_smooth = False
    if bevel:
        ob.data.polygons.foreach_set('use_smooth', [True] * len(ob.data.polygons))
        try: md.harden_normals = True
        except Exception: pass
    if m: setmat(ob, m)
    return ob

def cylinder(loc=(0, 0, 0), r=0.5, h=1.0, m=None, rot=(0, 0, 0), seg=48, bevel=0.04):
    ob = _new(bpy.ops.mesh.primitive_cylinder_add, radius=r, depth=h, location=loc, rotation=rot, vertices=seg)
    if bevel:
        md = ob.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 3; md.limit_method = 'ANGLE'
    smooth(ob)
    if m: setmat(ob, m)
    return ob

def cone(loc=(0, 0, 0), r=0.5, h=1.0, m=None, rot=(0, 0, 0), r2=0.0):
    ob = _new(bpy.ops.mesh.primitive_cone_add, radius1=r, radius2=r2, depth=h, location=loc, rotation=rot, vertices=48)
    smooth(ob)
    if m: setmat(ob, m)
    return ob

def torus(loc=(0, 0, 0), R=0.5, r=0.08, m=None, rot=(0, 0, 0)):
    ob = _new(bpy.ops.mesh.primitive_torus_add, major_radius=R, minor_radius=r, location=loc, rotation=rot,
              major_segments=64, minor_segments=16)
    smooth(ob)
    if m: setmat(ob, m)
    return ob

def tube(points, r=0.05, m=None, res=12, cap=True):
    """a round tube through 3D points (arms, cables, arrows' shafts, outlines)"""
    cu = bpy.data.curves.new('tube', 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = cap
    sp = cu.splines.new('POLY' if len(points) < 3 else 'NURBS'); sp.points.add(len(points) - 1)
    for p, q in zip(sp.points, points): p.co = (*q, 1)
    if sp.type == 'NURBS': sp.use_endpoint_u = True; sp.order_u = min(3, len(points)); sp.resolution_u = res
    ob = link(bpy.data.objects.new('tube', cu))
    if m: ob.data.materials.append(m)
    return ob

def text(s, loc=(0, 0, 0), size=1.0, m=None, depth=0.12, font=None, align='CENTER', rot=(math.pi / 2, 0, 0), bevel=0.015):
    """extruded 3D text, facing the camera by default"""
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = s
    cu.font = bpy.data.fonts.load(font or FONT_A, check_existing=True)
    cu.size = size; cu.extrude = depth; cu.bevel_depth = bevel; cu.bevel_resolution = 2
    cu.align_x = align; cu.align_y = 'CENTER'
    ob = link(bpy.data.objects.new('txt', cu)); ob.location = loc; ob.rotation_euler = rot
    ob.visible_shadow = False                      # crisp text, no blurry shadow on the board
    ob.data.materials.append(m or plastic(INK))
    return ob

def arrow(a, b, m=None, r=0.06, head=0.22):
    """3D arrow from a to b"""
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; n = d.normalized()
    shaft = tube([tuple(a), tuple(b - n * head * 0.9)], r, m)
    hd = cone(tuple(b - n * head / 2), head * 0.75, head, m)
    hd.rotation_euler = n.to_track_quat('Z', 'Y').to_euler()
    return shaft, hd

def bar(x, h, w=0.6, col=PINK, d=0.6, base=0.0):
    """a 3D bar of a bar chart standing on z=base"""
    return box((x, 0, base + h / 2), (w, d, max(h, 0.01)), plastic(col), bevel=0.05)

def disk(loc=(0, 0, 0), r=2.0, m=None, h=0.15):
    return cylinder(loc, r, h, m or plastic(WHITE, 0.5), seg=96)

def parent(children, loc=(0, 0, 0)):
    e = link(bpy.data.objects.new('grp', None)); e.location = loc
    for c in children:
        if c is None: continue
        mw = c.matrix_world.copy(); c.parent = e; c.matrix_parent_inverse = e.matrix_world.inverted()
    return e

def key(ob, frame, **props):
    """keyframe helper: key(ob, 1, location=(..), rotation_euler=(..), scale=(..))"""
    for k, v_ in props.items():
        setattr(ob, k, v_); ob.keyframe_insert(k, frame=frame)

def spin(ob, frames, deg=360, axis=2, start=0.0):
    """continuous rotation over the clip (loops cleanly if deg=360)"""
    r = list(ob.rotation_euler); r[axis] = start; key(ob, 1, rotation_euler=tuple(r))
    r[axis] = start + math.radians(deg) * frames / (frames - 1 if deg % 360 else frames); key(ob, frames + 1, rotation_euler=tuple(r))
    for fc in _fcurves(ob):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'

def _fcurves(ob):
    ad = ob.animation_data
    if not ad or not ad.action: return []
    a = ad.action
    if hasattr(a, 'fcurves'): return list(a.fcurves)
    out = []                                   # Blender 4.4+ layered actions
    for layer in getattr(a, 'layers', []):
        for strip in layer.strips:
            for cb in strip.channelbags: out += list(cb.fcurves)
    return out

def wobble(ob, frames, amp=8, axis=2, phase=0.0, cycles=1):
    """gentle back-and-forth rotation (degrees) that loops"""
    base = list(ob.rotation_euler)
    for f in range(0, frames + 1, max(1, frames // 8)):
        r = list(base); r[axis] += math.radians(amp) * math.sin(2 * math.pi * cycles * f / frames + phase)
        key(ob, f + 1, rotation_euler=tuple(r))

def bounce(ob, frames, amp=0.15, cycles=1, phase=0.0):
    base = Vector(ob.location)
    for f in range(0, frames + 1, max(1, frames // 8)):
        key(ob, f + 1, location=tuple(base + Vector((0, 0, amp * math.sin(2 * math.pi * cycles * f / frames + phase)))))

def grow(ob, f0, f1, final=None):
    """pop an object in: scale 0 -> final between frames f0..f1 (with overshoot)"""
    s = Vector(final or ob.scale)
    key(ob, 1, scale=(0.001,) * 3) if f0 > 1 else None
    key(ob, f0, scale=(0.001,) * 3)
    key(ob, f0 + (f1 - f0) * 0.7, scale=tuple(s * 1.15))
    key(ob, f1, scale=tuple(s))

# ------------------------------------------------------------------ DR. LUMEN
ARMS = {   # shoulder, elbow, hand in the old SDF space (x right, y up, z to camera)
    'down':  [((0.60, -0.05, 0.25), (0.86, -0.42, 0.30), (0.92, -0.70, 0.32)), ((-0.60, -0.05, 0.25), (-0.86, -0.42, 0.30), (-0.92, -0.70, 0.32))],
    'point': [((0.60, 0.00, 0.25), (1.02, 0.18, 0.38), (1.14, 0.62, 0.40)), ((-0.60, -0.05, 0.25), (-0.86, -0.42, 0.30), (-0.92, -0.70, 0.32))],
    'up':    [((0.60, 0.05, 0.25), (1.00, 0.40, 0.32), (1.12, 0.86, 0.34)), ((-0.60, 0.05, 0.25), (-1.00, 0.40, 0.32), (-1.12, 0.86, 0.34))],
    'shrug': [((0.60, -0.05, 0.25), (1.02, -0.22, 0.34), (1.18, 0.10, 0.40)), ((-0.60, -0.05, 0.25), (-1.02, -0.22, 0.34), (-1.18, 0.10, 0.40))],
}
def P(x, y, z): return (x, -z, y)          # old SDF space -> Blender space

def build_lumen(arms='down', mouth='smile', blink=False, brows='normal'):
    parts = []
    bulb_m = mat('bulb', (255, 212, 80), 0.12, emit=0.45, emit_col=(255, 200, 90), coat=1.0, trans=0.15)
    # glass bulb: lathe profile (radius, height)
    prof = []
    for i in range(0, 41):                                   # sphere part
        a = -math.pi / 2 + math.pi * i / 40
        r, z = 0.85 * math.cos(a), 0.35 + 0.85 * math.sin(a)
        if z < -0.05: continue
        prof.append((r, z))
    prof = sorted(prof, key=lambda p: p[1])
    neck = [(0.55, -0.22), (0.44, -0.42), (0.40, -0.62)]
    prof = list(reversed(neck)) + prof
    me = bpy.data.meshes.new('bulb'); verts = []; faces = []; S = 64
    for (r, z) in prof:
        for k in range(S):
            a = 2 * math.pi * k / S; verts.append((r * math.cos(a), r * math.sin(a), z))
    n = len(prof)
    for i in range(n - 1):
        for k in range(S):
            a0 = i * S + k; a1 = i * S + (k + 1) % S; b0 = a0 + S; b1 = a1 + S
            faces.append((a0, a1, b1, b0))
    me.from_pydata(verts, [], faces); me.update()
    bulb = link(bpy.data.objects.new('bulb', me)); smooth(bulb, 1); setmat(bulb, bulb_m)
    md = bulb.modifiers.new('solid', 'SOLIDIFY'); md.thickness = 0.02
    parts.append(bulb)
    # glowing filament inside
    fil = tube([P(-0.2, -0.3, 0), P(-0.12, 0.25, 0), P(0, 0.05, 0), P(0.12, 0.25, 0), P(0.2, -0.3, 0)], 0.025, glow((255, 190, 90), 30))
    parts.append(fil)
    inner = sphere(P(0, 0.3, 0), 0.5, glow((255, 200, 110), 1.2)); parts.append(inner)
    # screw base
    chrome = metal((210, 212, 222), 0.22)
    parts.append(cylinder(P(0, -0.9, 0), 0.36, 0.48, chrome))
    for y in (-0.72, -0.84, -0.96, -1.08):
        parts.append(torus(P(0, y, 0), 0.37, 0.055, chrome))
    parts.append(sphere(P(0, -1.17, 0), 1.0, plastic(INK), scale=(0.22, 0.22, 0.1)))
    # bow tie
    red = plastic((225, 30, 55), 0.45)
    for s in (1, -1):
        b = sphere(P(s * 0.18, -0.6, 0.45), 1.0, red, scale=(0.18, 0.07, 0.115)); b.rotation_euler = (0, s * 0.25, 0); parts.append(b)
    parts.append(sphere(P(0, -0.6, 0.5), 0.07, red))
    ink = plastic(INK, 0.3); white = plastic(WHITE, 0.25)
    frame_m = plastic((30, 26, 32), 0.25)
    for s in (1, -1):
        if blink:
            parts.append(tube([P(s * 0.38, 0.5, 0.80), P(s * 0.28, 0.46, 0.84), P(s * 0.18, 0.5, 0.82)], 0.028, ink))
        else:
            parts.append(sphere(P(s * 0.28, 0.5, 0.74), 1.0, white, scale=(0.15, 0.1, 0.17)))
            parts.append(sphere(P(s * 0.255, 0.47, 0.83), 0.075, plastic((15, 12, 25), 0.15)))
            parts.append(sphere(P(s * 0.235, 0.51, 0.895), 0.022, glow(WHITE, 4)))
        t = torus(P(s * 0.28, 0.5, 0.88), 0.205, 0.032, frame_m, rot=(math.pi / 2, 0, 0)); parts.append(t)
        # glasses lens (faint)
        parts.append(sphere(P(s * 0.28, 0.5, 0.88), 1.0, mat('lens', (220, 240, 255), 0.02, trans=1.0), scale=(0.19, 0.01, 0.19)))
        if brows == 'up':
            parts.append(tube([P(s * 0.16, 0.86, 0.84), P(s * 0.28, 0.9, 0.82), P(s * 0.38, 0.88, 0.76)], 0.032, plastic((80, 50, 30))))
        elif brows == 'think':
            yy = 0.84 if s > 0 else 0.92
            parts.append(tube([P(s * 0.16, yy, 0.84), P(s * 0.38, yy + 0.02, 0.76)], 0.032, plastic((80, 50, 30))))
        else:
            parts.append(tube([P(s * 0.16, 0.8, 0.86), P(s * 0.28, 0.83, 0.84), P(s * 0.38, 0.82, 0.78)], 0.032, plastic((80, 50, 30))))
        parts.append(sphere(P(s * 0.5, 0.2, 0.62), 1.0, mat('blush', (255, 140, 120), 0.6), scale=(0.11, 0.04, 0.07)))
    parts.append(tube([P(-0.08, 0.53, 0.9), P(0, 0.55, 0.92), P(0.08, 0.53, 0.9)], 0.03, frame_m))
    if mouth == 'smile':
        parts.append(tube([P(-0.16, 0.12, 0.79), P(0, 0.03, 0.83), P(0.16, 0.12, 0.79)], 0.032, ink))
    elif mouth == 'mid':
        parts.append(sphere(P(0, 0.06, 0.79), 1.0, plastic((90, 15, 30), 0.4), scale=(0.13, 0.06, 0.075)))
    else:
        parts.append(sphere(P(0, 0.05, 0.77), 1.0, plastic((90, 15, 30), 0.4), scale=(0.16, 0.07, 0.135)))
        parts.append(sphere(P(0, -0.02, 0.82), 1.0, plastic((250, 110, 130), 0.5), scale=(0.09, 0.04, 0.05)))
    glove = plastic((252, 252, 250), 0.5)
    for (a, b, c) in ARMS[arms]:
        parts.append(tube([P(*a), P(*b), P(*c)], 0.048, ink))
        parts.append(sphere(P(*c), 0.13, glove))
        parts.append(torus(P(c[0], c[1] - 0.1, c[2]), 0.09, 0.035, glove, rot=(0, 0, 0)))
    if arms == 'point':
        c = ARMS[arms][0][2]
        parts.append(tube([P(c[0] - 0.02, c[1] + 0.05, c[2] + 0.04), P(c[0] - 0.05, c[1] + 0.27, c[2] + 0.06)], 0.048, glove))
    root = parent(parts)
    return root

# ------------------------------------------------------------------ host loops
HOST_POSES = [(a, m) for a in ('down', 'point', 'shrug', 'up') for m in ('smile', 'mid', 'wide', 'blink') if (a, m) != ('up', 'blink')]
BLINK_FRAMES = (1, 5, 9, 13)     # a blink lasts 0.12 s: four sway positions are enough
HOST_FRAMES = 16          # one loop = 16 frames, played at 12 fps (1.33 s), ping-free cyclic sway
HOST_RES = (760, 860)

def host_scene(arms, mouth):
    sc = reset()
    sc.cycles.samples = 20
    blink = mouth == 'blink'
    root = build_lumen(arms, 'smile' if blink else mouth, blink,
                       brows='up' if arms in ('point', 'up') else ('think' if arms == 'shrug' else 'normal'))
    camera((0, -14, 0.0), (0, 0, -0.08), lens=118)
    studio()
    sc.render.resolution_x, sc.render.resolution_y = HOST_RES
    sc.frame_start, sc.frame_end = 1, HOST_FRAMES
    for f in range(HOST_FRAMES + 1):
        ph = 2 * math.pi * f / HOST_FRAMES
        key(root, f + 1, rotation_euler=(math.radians(3) * math.sin(ph * 2), math.radians(4) * math.sin(ph + 1.0),
                                          math.radians(14) * math.sin(ph)))
    return sc

def render_host(names=None, frames=None):
    out = os.path.join(C3, 'host'); os.makedirs(out, exist_ok=True)
    for arms, mouth in HOST_POSES:
        name = f'{arms}_{mouth}'
        if names and name not in names: continue
        fr = frames or (BLINK_FRAMES if mouth == 'blink' else range(1, HOST_FRAMES + 1))
        todo = [f for f in fr if not os.path.exists(os.path.join(out, f'{name}_{f:02d}.webp'))]
        if not todo: continue
        sc = host_scene(arms, mouth)
        for f in todo:
            sc.frame_set(f)
            tmp = os.path.join(out, f'_{name}.png'); sc.render.filepath = tmp
            t = time.time(); bpy.ops.render.render(write_still=True)
            _to_webp(tmp, os.path.join(out, f'{name}_{f:02d}.webp'))
            print(name, f, round(time.time() - t, 1), flush=True)

def _to_webp(src, dst, q=92):
    from PIL import Image
    Image.open(src).save(dst, 'WEBP', quality=q, method=4); os.remove(src)

# ------------------------------------------------------------------ background
def render_bg():
    sc = reset(); sc.cycles.samples = 48; sc.render.film_transparent = False
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    w = sc.world.node_tree.nodes['Background']; w.inputs[0].default_value = srgb((40, 30, 90)); w.inputs[1].default_value = 1.0
    camera((0, -20, 1.2), (0, 0, 3.5), lens=40)
    # curved backdrop (cyclorama): floor -> quarter circle -> wall, gradient by height
    prof = [(y, 0.0) for y in range(-40, 4, 2)]
    R = 9.0
    for i in range(0, 25):
        a_ = math.pi / 2 * i / 24
        prof.append((4 + R * math.sin(a_), R - R * math.cos(a_)))
    prof += [(4 + R, R + z) for z in range(2, 46, 2)]
    me = bpy.data.meshes.new('bd'); vs = []; fs = []
    xs = [x for x in range(-40, 41, 4)]
    for (y, z) in prof:
        for x in xs: vs.append((x, y, z))
    nx = len(xs)
    for i in range(len(prof) - 1):
        for j in range(nx - 1):
            fs.append((i * nx + j, i * nx + j + 1, (i + 1) * nx + j + 1, (i + 1) * nx + j))
    me.from_pydata(vs, [], fs); me.update()
    bd = link(bpy.data.objects.new('bd', me)); smooth(bd); bd.location = (0, 0, -3)
    m = bpy.data.materials.new('backdrop'); m.use_nodes = True; nt = m.node_tree
    pr = nt.nodes['Principled BSDF']; pr.inputs['Roughness'].default_value = 0.35
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange')
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Object'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], mr.inputs[0])
    mr.inputs[1].default_value = 0; mr.inputs[2].default_value = 30
    nt.links.new(mr.outputs[0], ramp.inputs[0])
    ramp.color_ramp.elements[0].color = srgb((16, 92, 118)); ramp.color_ramp.elements[1].color = srgb((44, 30, 100))
    nt.links.new(ramp.outputs[0], pr.inputs['Base Color'])
    setmat(bd, m)
    # soft spotlight pool where Dr. Lumen stands + rim lights
    sp = bpy.data.lights.new('spot', 'SPOT'); sp.energy = 9000; sp.spot_size = 0.7; sp.spot_blend = 1.0; sp.color = (1.0, 0.82, 0.5)
    so = link(bpy.data.objects.new('spot', sp)); so.location = (0, -6, 12); so.rotation_euler = (math.radians(28), 0, 0)
    area((-14, -4, 10), energy=6000, size=10, col=(0.55, 0.5, 1.0))
    area((14, -4, 6), energy=5000, size=10, col=(0.4, 0.9, 1.0))
    # floating science props in the far background (out of focus)
    import random
    rnd = random.Random(7)
    cols = [YEL, CYAN, PINK, PURPLE, GRN]
    for i in range(40):
        x = rnd.uniform(-12, 12); z = rnd.uniform(0, 26); y = rnd.uniform(4, 12)
        if abs(x) < 5 and z < 6: continue
        k = rnd.random(); c = cols[i % len(cols)]
        if k < 0.4: sphere((x, y, z), rnd.uniform(0.3, 0.9), plastic(c, 0.3))
        elif k < 0.6: torus((x, y, z), rnd.uniform(0.4, 0.9), 0.14, plastic(c), rot=(rnd.random() * 3, rnd.random() * 3, 0))
        elif k < 0.8: box((x, y, z), (0.9, 0.9, 0.9), plastic(c), rot=(rnd.random() * 3, rnd.random() * 3, rnd.random() * 3))
        else: sphere((x, y, z), rnd.uniform(0.15, 0.35), glow(c, 6))
    # a glowing ring "stage" on the floor
    torus((0, 0, -2.95), 3.4, 0.07, glow(YEL, 5))
    disk((0, 0, -3.0), 3.3, plastic((50, 40, 110), 0.35), 0.08)
    cam = sc.camera.data; cam.dof.use_dof = True; cam.dof.focus_distance = 20; cam.dof.aperture_fstop = 0.35
    os.makedirs(C3, exist_ok=True)
    sc.render.filepath = os.path.join(C3, '_bg.png'); bpy.ops.render.render(write_still=True)
    from PIL import Image
    Image.open(sc.render.filepath).convert('RGB').save(os.path.join(C3, 'bg.jpg'), quality=92); os.remove(sc.render.filepath)

# ------------------------------------------------------------------ illustrations (one per beat key)
ILL_RES = (760, 582)     # shown 1.36x bigger in the video
ILL_FRAMES = 16          # one clip per illustration, played at 12 fps forward then backward (2.5 s). S.once = True: play once, hold the last frame
ILL_FPS = 12
BOARD = (252, 248, 240)

class Stage:
    """Handed to every SCENES3D function.  All helpers of b3d are reachable as S.<name> (S.sphere, S.text, S.plastic,
    S.PINK, S.spin ...).  Stage space: x -4..4 (left/right), z -2.7..3.3 (down/up), y = depth (negative = towards the
    camera, keep props between y -1.5 and 0.6).  A cream 3D board sits behind at y=1.  S.headline('TEXT') puts the
    big 3D title at the top (z=2.5); props go below it (z -2.5..1.6).  S.frames = 24 frames in the clip."""
    def __init__(self):
        self.frames = ILL_FRAMES; self.once = False; self.board = True; self.board_col = BOARD; self.beat = None
    def headline(self, s, col=INK, size=1.15, z=2.45, maxw=7.8):
        t = text(s, (0, -0.35, z), size, plastic(col, 0.3), depth=0.2)
        _fit(t, maxw)
        return t
    def label(self, s, loc, size=0.85, col=INK, maxw=7.8, font=None):
        t = text(s, loc, max(size, 0.62), plastic(col, 0.3), depth=0.1, font=font)
        if maxw: _fit(t, maxw)
        return t
    def __getattr__(self, k):
        try: return globals()[k]
        except KeyError: raise AttributeError(k)

def _fit(ob, maxw):
    bpy.context.view_layer.update()
    w = ob.dimensions.x
    if w > maxw: ob.scale = tuple(s * maxw / w for s in ob.scale)

def board_obj(col=BOARD):
    b = box((0, 1.0, 0.3), (8.9, 0.35, 6.7), plastic(col, 0.55), bevel=0.45)
    rim = box((0, 1.12, 0.3), (9.05, 0.3, 6.85), plastic(INK, 0.4), bevel=0.5)
    return b

def ill_scene(fn, beat=None):
    sc = reset(); sc.cycles.samples = 6
    sc.render.resolution_x, sc.render.resolution_y = ILL_RES
    sc.frame_start, sc.frame_end = 1, ILL_FRAMES
    cam = camera((0, -17, 1.2), (0, 0, 0.3), lens=66)
    studio(0.9)
    S = Stage(); S.beat = beat
    fn(S)
    if S.board: board_obj(S.board_col)
    # the camera sways a little around the scene: makes every card visibly 3D
    piv = link(bpy.data.objects.new('piv', None)); cam.parent = piv
    for f in range(ILL_FRAMES):                      # half a swing; the clip is played forward + backward
        u = -math.cos(math.pi * f / (ILL_FRAMES - 1))
        key(piv, f + 1, rotation_euler=(math.radians(2.0) * u, 0, math.radians(6.0) * u))
    return sc, S

def render_ill(fn, out_dir, beat=None, first_only=False):
    os.makedirs(out_dir, exist_ok=True)
    import inspect, hashlib, glob as _g
    try: h = hashlib.md5((inspect.getsource(fn) + repr(ILL_RES) + str(ILL_FRAMES)).encode()).hexdigest()
    except Exception: h = ''
    hf = os.path.join(out_dir, 'src.md5')
    if not os.path.exists(hf) or open(hf).read() != h:          # scene was edited: throw away old frames
        for p in _g.glob(os.path.join(out_dir, '*.webp')): os.remove(p)
        open(hf, 'w').write(h)
    frames = [1] if first_only else range(1, ILL_FRAMES + 1)
    if all(os.path.exists(os.path.join(out_dir, f'{f:02d}.webp')) for f in frames): return
    sc, S = ill_scene(fn, beat)
    with open(os.path.join(out_dir, 'mode.txt'), 'w') as fh: fh.write('once' if S.once else 'pingpong')
    for f in frames:
        dst = os.path.join(out_dir, f'{f:02d}.webp')
        if os.path.exists(dst): continue
        sc.frame_set(f); tmp = os.path.join(out_dir, f'_{f}.png'); sc.render.filepath = tmp
        bpy.ops.render.render(write_still=True); _to_webp(tmp, dst, 90)

# ------------------------------------------------------------------ giant 3D hook words (BIG:LINE|LINE)
BIG_COLS = [WHITE, YEL, PINK, CYAN]
def render_big(line, i, dst):
    sc = reset(); sc.cycles.samples = 16
    sc.render.resolution_x, sc.render.resolution_y = 1100, 330
    camera((1.2 if i % 2 else -1.2, -30, 1.0), (0, 0, 0), lens=120)
    studio(1.0)
    col = BIG_COLS[i % len(BIG_COLS)]
    front = text(line, (0, 0, 0), 2.0, plastic(col, 0.25), depth=0.12, bevel=0.03)
    back = text(line, (0.07, 0.3, -0.12), 2.0, plastic(INK, 0.4), depth=0.3, bevel=0.03)
    bpy.context.view_layer.update()
    w = max(front.dimensions.x, 0.1)
    for o in (front, back): o.scale = (min(1.0, 8.6 / w),) * 3
    sc.render.filepath = dst.replace('.png', '_tmp.png'); bpy.ops.render.render(write_still=True)
    os.replace(sc.render.filepath, dst)

# ------------------------------------------------------------------ 3D shape library for illustrations
# every function builds at loc (x, y, z), size s ~ 1 = about 2 units tall, returns a parent empty you can animate
def face(loc=(0, 0, 0), s=1.0, col=SKIN, mouth='smile', hair=None, cheeks=True, eyes_closed=False):
    x, y, z = loc; P_ = []
    P_.append(sphere((x, y, z), s, plastic(col, 0.45)))
    for e in (-1, 1):
        if eyes_closed:
            P_.append(tube([(x + e * 0.42 * s, y - 0.88 * s, z + 0.2 * s), (x + e * 0.3 * s, y - 0.94 * s, z + 0.14 * s),
                            (x + e * 0.18 * s, y - 0.9 * s, z + 0.2 * s)], 0.05 * s, plastic(INK)))
        else:
            P_.append(sphere((x + e * 0.32 * s, y - 0.86 * s, z + 0.2 * s), 0.14 * s, plastic(INK, 0.15)))
            P_.append(sphere((x + e * 0.3 * s, y - 0.98 * s, z + 0.26 * s), 0.04 * s, glow(WHITE, 3)))
        if cheeks: P_.append(sphere((x + e * 0.55 * s, y - 0.75 * s, z - 0.15 * s), 1, plastic((255, 150, 160), 0.6), scale=(0.16 * s, 0.05 * s, 0.11 * s)))
    if mouth == 'smile':
        P_.append(tube([(x - 0.3 * s, y - 0.92 * s, z - 0.25 * s), (x, y - 1.0 * s, z - 0.42 * s), (x + 0.3 * s, y - 0.92 * s, z - 0.25 * s)], 0.06 * s, plastic(INK)))
    elif mouth == 'o':
        P_.append(sphere((x, y - 0.95 * s, z - 0.35 * s), 1, plastic((90, 15, 30)), scale=(0.15 * s, 0.06 * s, 0.18 * s)))
    elif mouth == 'flat':
        P_.append(tube([(x - 0.25 * s, y - 0.95 * s, z - 0.32 * s), (x + 0.25 * s, y - 0.95 * s, z - 0.32 * s)], 0.06 * s, plastic(INK)))
    if hair == 'curl':
        P_.append(torus((x, y - 0.1 * s, z + 1.02 * s), 0.18 * s, 0.06 * s, plastic(BROWN), rot=(math.pi / 2, 0, 0)))
    elif hair:
        P_.append(sphere((x, y + 0.1 * s, z + 0.45 * s), 1, plastic(hair, 0.6), scale=(1.03 * s, 1.03 * s, 0.7 * s)))
    return parent(P_)

def baby(loc=(0, 0, 0), s=1.0): return face(loc, s, SKIN, 'smile', 'curl')

def person(loc=(0, 0, 0), s=1.0, col=CYAN):
    x, y, z = loc
    b = cylinder((x, y, z - 0.5 * s), 0.55 * s, 1.1 * s, plastic(col), bevel=0.25 * s)
    h = face((x, y, z + 0.55 * s), 0.45 * s, SKIN)
    return parent([b, h])

def brain(loc=(0, 0, 0), s=1.0, col=(255, 150, 175), lit=None):
    """bumpy pink brain; lit = list of (x, z) offsets that glow yellow"""
    import random
    x, y, z = loc; r = random.Random(3); P_ = []
    m = plastic(col, 0.45)
    for i in range(22):
        a = r.uniform(0, 2 * math.pi); rr = r.uniform(0, 1)
        px = x + math.cos(a) * rr * 1.15 * s; pz = z + math.sin(a) * rr * 0.7 * s
        P_.append(sphere((px, y + r.uniform(-0.1, 0.3) * s, pz), r.uniform(0.38, 0.55) * s, m, seg=24))
    P_.append(sphere((x + 0.75 * s, y + 0.1 * s, z - 0.75 * s), 1, plastic((235, 120, 150)), scale=(0.45 * s, 0.4 * s, 0.32 * s)))
    for (dx, dz) in (lit or []):
        P_.append(sphere((x + dx * s, y - 0.55 * s, z + dz * s), 0.28 * s, glow(YEL, 6)))
    return parent(P_)

def lock(loc=(0, 0, 0), s=1.0, open_=False):
    x, y, z = loc
    body = box((x, y, z - 0.35 * s), (1.5 * s, 0.6 * s, 1.2 * s), plastic(YEL, 0.3), bevel=0.15 * s)
    lift = 0.35 * s if open_ else 0
    sh = torus((x, y, z + 0.35 * s + lift), 0.5 * s, 0.13 * s, metal(), rot=(math.pi / 2, 0, 0))
    hole = cylinder((x, y - 0.31 * s, z - 0.3 * s), 0.13 * s, 0.05 * s, plastic(INK), rot=(math.pi / 2, 0, 0))
    return parent([body, sh, hole])

def key3d(loc=(0, 0, 0), s=1.0, col=YEL):
    x, y, z = loc
    ring = torus((x - 0.6 * s, y, z), 0.32 * s, 0.1 * s, metal(col, 0.2), rot=(math.pi / 2, 0, 0))
    shaft = box((x + 0.3 * s, y, z), (1.2 * s, 0.12 * s, 0.16 * s), metal(col, 0.2), bevel=0.03)
    t1 = box((x + 0.65 * s, y, z - 0.18 * s), (0.12 * s, 0.12 * s, 0.25 * s), metal(col, 0.2), bevel=0.02)
    t2 = box((x + 0.85 * s, y, z - 0.18 * s), (0.12 * s, 0.12 * s, 0.25 * s), metal(col, 0.2), bevel=0.02)
    return parent([ring, shaft, t1, t2])

def frame_pic(loc=(0, 0, 0), s=1.0, kind='ball', col=WHITE):
    """a 3D picture frame with a little 3D thing inside (ball / house / face / star)"""
    x, y, z = loc; P_ = [box((x, y + 0.1 * s, z), (1.8 * s, 0.2 * s, 1.8 * s), plastic((200, 150, 100), 0.5), bevel=0.08 * s),
                        box((x, y - 0.02 * s, z), (1.5 * s, 0.1 * s, 1.5 * s), plastic(col, 0.6), bevel=0.02)]
    if kind == 'ball':
        P_.append(sphere((x, y - 0.35 * s, z), 0.45 * s, plastic(RED, 0.3)))
    elif kind == 'house':
        P_.append(box((x, y - 0.3 * s, z - 0.2 * s), (0.8 * s, 0.4 * s, 0.6 * s), plastic(ORANGE), bevel=0.03))
        P_.append(cone((x, y - 0.3 * s, z + 0.32 * s), 0.6 * s, 0.45 * s, plastic(RED), rot=(0, 0, math.pi / 4)))
    elif kind == 'face':
        P_.append(face((x, y - 0.1 * s, z), 0.5 * s))
    elif kind == 'star':
        P_.append(star((x, y - 0.3 * s, z), 0.55 * s))
    return parent(P_)

def star(loc=(0, 0, 0), s=1.0, col=YEL, points=5, glow_=False):
    x, y, z = loc
    vs = [(0, -0.2 * s, 0), (0, 0.2 * s, 0)]
    for i in range(points * 2):
        a = math.pi / 2 + math.pi * i / points; r = s if i % 2 == 0 else s * 0.45
        vs.append((r * math.cos(a), 0, r * math.sin(a)))
    n = points * 2; fs = []
    for i in range(n):
        a_, b_ = 2 + i, 2 + (i + 1) % n
        fs.append((0, a_, b_)); fs.append((1, b_, a_))
    me = bpy.data.meshes.new('star'); me.from_pydata(vs, [], fs); me.update()
    ob = link(bpy.data.objects.new('star', me)); ob.location = loc
    setmat(ob, glow(col, 4) if glow_ else plastic(col, 0.3))
    return ob

def check(loc=(0, 0, 0), s=1.0, col=GRN):
    x, y, z = loc
    return tube([(x - 0.5 * s, y, z), (x - 0.15 * s, y, z - 0.35 * s), (x + 0.55 * s, y, z + 0.45 * s)], 0.14 * s, plastic(col, 0.3))

def cross(loc=(0, 0, 0), s=1.0, col=RED):
    x, y, z = loc
    a = tube([(x - 0.45 * s, y, z - 0.45 * s), (x + 0.45 * s, y, z + 0.45 * s)], 0.14 * s, plastic(col, 0.3))
    b = tube([(x - 0.45 * s, y, z + 0.45 * s), (x + 0.45 * s, y, z - 0.45 * s)], 0.14 * s, plastic(col, 0.3))
    return parent([a, b])

def qmark(loc=(0, 0, 0), s=1.0, col=PINK):
    return text('?', loc, 2.0 * s, plastic(col, 0.3), depth=0.25)

def mouse(loc=(0, 0, 0), s=1.0, glow_spot=False):
    x, y, z = loc; g = plastic((205, 205, 215), 0.5); pk = plastic((255, 170, 190), 0.5)
    P_ = [sphere((x, y, z), 1, g, scale=(0.9 * s, 0.6 * s, 0.6 * s)),
          sphere((x - 0.8 * s, y - 0.1 * s, z + 0.2 * s), 0.42 * s, g)]
    for e in (-1, 1):
        P_.append(sphere((x - 0.85 * s, y + e * 0.28 * s, z + 0.62 * s), 1, pk, scale=(0.22 * s, 0.06 * s, 0.22 * s)))
    P_.append(sphere((x - 1.0 * s, y - 0.4 * s, z + 0.3 * s), 0.07 * s, plastic(INK)))
    P_.append(sphere((x - 1.2 * s, y - 0.15 * s, z + 0.15 * s), 0.08 * s, pk))
    P_.append(tube([(x + 0.85 * s, y, z - 0.1 * s), (x + 1.3 * s, y, z + 0.2 * s), (x + 1.6 * s, y, z - 0.1 * s)], 0.05 * s, pk))
    if glow_spot: P_.append(sphere((x - 0.8 * s, y - 0.2 * s, z + 0.55 * s), 0.16 * s, glow(YEL, 8)))
    return parent(P_)

def rays(loc=(0, 0, 0), r0=1.0, r1=1.8, n=12, col=YEL, w=0.07):
    x, y, z = loc; P_ = []
    for k in range(n):
        a = 2 * math.pi * k / n
        P_.append(tube([(x + r0 * math.cos(a), y, z + r0 * math.sin(a)), (x + r1 * math.cos(a), y, z + r1 * math.sin(a))], w, glow(col, 5)))
    return parent(P_)

def number(s, loc=(0, 0, 0), size=1.6, col=PINK):
    return text(s, loc, size, plastic(col, 0.3), depth=0.3, bevel=0.03)

# ------------------------------------------------------------------ default scenes used by every episode
def s_intro(S):
    t = S.text('DR. LUMEN', (0, -0.3, 1.2), 1.9, S.plastic(S.YEL, 0.25), depth=0.35, bevel=0.04)
    _fit(t, 7.4)
    S.text('everyday mysteries, explained.', (0, -0.2, -0.6), 0.55, S.plastic(S.INK), depth=0.08, font=FONT_I)
    for k, (x, c) in enumerate(((-3.0, S.PINK), (3.0, S.CYAN), (0, S.GRN))):
        o = S.sphere((x, -0.6, -1.9), 0.35, S.plastic(c)); S.bounce(o, S.frames, 0.25, 1, k * 2.1)
def s_follow(S):
    S.headline('NEW MYSTERY EVERY DAY', S.INK, 0.8)
    btn = S.box((0, -0.4, -0.3), (5.6, 1.0, 1.8), S.plastic(S.PINK, 0.3), bevel=0.5)
    lab = S.text('+ FOLLOW', (0, -1.0, -0.3), 1.05, S.plastic(S.WHITE, 0.3), depth=0.1)
    grp = S.parent([btn, lab])
    for f in range(S.frames + 1):                    # the button gets pressed in each loop
        p = max(0.0, math.sin(2 * math.pi * f / S.frames)) ** 4
        S.key(grp, f + 1, location=(0, 0.35 * p, 0), scale=(1 + 0.04 * p, 1, 1 - 0.06 * p))
    bell = S.sphere((3.4, -0.6, 1.0), 1.0, S.plastic(S.YEL), scale=(0.45, 0.45, 0.55)); S.wobble(bell, S.frames, 18, 1, 0, 2)
DEFAULT_SCENES = {'intro': s_intro, 'follow': s_follow}

def episode_jobs(ep):
    """(kind, key, fn/line, out_dir) for everything 3D an episode needs"""
    sys.path.insert(0, os.path.join(HERE, 'episodes')); sys.path.insert(0, HERE)
    import importlib
    E = importlib.import_module(ep)
    scenes = dict(DEFAULT_SCENES); scenes.update(getattr(E, 'SCENES3D', {}))
    out = os.path.join(HERE, 'out', ep); jobs = []; seen = set()
    for vis, arms, txt in E.BEATS:
        if vis.startswith('BIG:'):
            for i, ln in enumerate(vis[4:].split('|')):
                jobs.append(('big', ln, i, os.path.join(out, 'big', f'{_slug(ln)}_{i}.png')))
        elif vis in scenes and vis not in seen:
            seen.add(vis)
            d = os.path.join(C3, 'ill', vis) if vis in DEFAULT_SCENES and vis not in getattr(E, 'SCENES3D', {}) else os.path.join(out, 'ill', vis)
            beat = {'vis': vis, 'pose': arms, 'text': txt}
            jobs.append(('ill', vis, (scenes[vis], beat), d))
    return jobs

def _slug(s): return ''.join(ch if ch.isalnum() else '_' for ch in s.lower())[:40]

def render_episode(ep, first_only=False):
    t0 = time.time()
    for kind, k, x, dst in episode_jobs(ep):
        if kind == 'big':
            if not os.path.exists(dst):
                os.makedirs(os.path.dirname(dst), exist_ok=True); render_big(k, x, dst)
        else:
            fn, beat = x; render_ill(fn, dst, beat, first_only)
        print('3d', kind, k, round(time.time() - t0, 1), flush=True)

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'host'
    if what == 'host':
        render_host(sys.argv[2:] or None)
    elif what == 'hosttest':                     # one frame per pose for a quick look
        render_host([sys.argv[2]] if len(sys.argv) > 2 else None, frames=[1])
    elif what == 'bg':
        render_bg()
    elif what == 'ill':                          # python b3d.py ill <episode> [first]
        render_episode(sys.argv[2], first_only=len(sys.argv) > 3 and sys.argv[3] == 'first')
