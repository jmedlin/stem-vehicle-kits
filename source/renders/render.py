"""Blender --background --factory-startup --python render.py -- MESHDIR OUTDIR KIT|all [samples] [width]
Draws one kit, or the whole collection, from the meshes that meshes.mjs writes. Lengths are in cm."""
import base64, json, math, os, sys
import bpy, numpy as np
from mathutils import Vector

MESH, OUT, WHAT, *rest = sys.argv[sys.argv.index('--') + 1:]
SAMPLES = int(rest[0]) if rest else 160
WIDTH = int(rest[1]) if len(rest) > 1 else 1600
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
lin = lambda h: [(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))]
mats = {}


def principled(name, color, **kw):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    for k, v in kw.items():
        b.inputs[k.replace('_', ' ')].default_value = v
    return m, m.node_tree, b


def wood(color, grain, thin, name, panel):
    """Natural birch: soft streaks along the grain, and slightly darker laser-cut edges on the panels"""
    m, t, b = principled(name, color, Roughness=.62)
    N, L = t.nodes, t.links
    pos, mp = N.new('ShaderNodeTexCoord'), N.new('ShaderNodeMapping')
    s = [9, 9, 9]
    s[grain] = .55
    mp.inputs['Scale'].default_value = s
    mp.inputs['Location'].default_value = [hash(name + str(i)) % 97 / 7 for i in range(3)]
    L.new(pos.outputs['Object'], mp.inputs['Vector'])
    n = N.new('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value, n.inputs['Detail'].default_value, n.inputs['Distortion'].default_value = .9, 5, .5
    L.new(mp.outputs['Vector'], n.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .32, .68
    r.color_ramp.elements[0].color = (*[c * f for c, f in zip(color, (.80, .74, .66))], 1)
    r.color_ramp.elements[1].color = (*[min(1, c * 1.06) for c in color], 1)
    L.new(n.outputs['Fac'], r.inputs['Fac'])
    out = r.outputs['Color']
    if panel:
        g, sep, ab = N.new('ShaderNodeNewGeometry'), N.new('ShaderNodeSeparateXYZ'), N.new('ShaderNodeMath')
        vt = N.new('ShaderNodeVectorTransform')
        vt.vector_type, vt.convert_from, vt.convert_to = 'NORMAL', 'WORLD', 'OBJECT'
        L.new(g.outputs['True Normal'], vt.inputs['Vector'])
        L.new(vt.outputs['Vector'], sep.inputs['Vector'])
        ab.operation = 'ABSOLUTE'
        L.new(sep.outputs[thin], ab.inputs[0])
        mix = N.new('ShaderNodeMix')
        mix.data_type = 'RGBA'
        mix.inputs['A'].default_value = (*[c * f for c, f in zip(color, (.50, .40, .30))], 1)
        L.new(ab.outputs[0], mix.inputs['Factor'])
        L.new(out, mix.inputs['B'])
        out = mix.outputs['Result']
    L.new(out, b.inputs['Base Color'])
    bump = N.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value, bump.inputs['Distance'].default_value = .08, .02
    L.new(n.outputs['Fac'], bump.inputs['Height'])
    L.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


def material(p, lo, hi):
    kind, hexc = p['material'], p['color']
    d = [hi[i] - lo[i] for i in range(3)]
    if kind.startswith('Birch'):
        return wood(lin(hexc), d.index(max(d)), d.index(min(d)), p['key'], 'plywood' in kind)
    k = (kind, hexc)
    if k in mats:
        return mats[k]
    c, kw = lin(hexc), dict(Roughness=.42)
    if p['file'].startswith('led_'): kw = dict(Roughness=.3, Emission_Color=(*c, 1), Emission_Strength=2.5)
    elif 'stainless' in kind: kw = dict(Metallic=1, Roughness=.28)
    elif kind.startswith('TPU'): kw = dict(Roughness=.55, Specular_IOR_Level=.4)
    elif kind in ('PE foam', 'Cardstock', 'Nylon'): kw = dict(Roughness=.9, Specular_IOR_Level=.2)
    elif kind == 'Rubber': kw = dict(Roughness=.6)
    elif kind in ('Silicone', 'Polypropylene', 'PTFE'): kw = dict(Roughness=.3, Transmission_Weight=.35 if kind != 'PTFE' else .1)
    mats[k] = principled(kind + hexc, c, **kw)[0]
    return mats[k]


def kit(name, at=(0, 0), turn=0):
    d = json.load(open(f'{MESH}/{name}.json'))
    root = bpy.data.objects.new(name, None)
    scene.collection.objects.link(root)
    mid = [(d['lo'][i] + d['hi'][i]) / 2 for i in range(2)] + [d['lo'][2]]
    for p in d['parts']:
        get = lambda k, t: np.frombuffer(base64.b64decode(p[k]), t)
        P, N, I = get('P', np.float32).reshape(-1, 3), get('N', np.float32).reshape(-1, 3), get('idx', np.uint32)
        P = (P - np.array(mid, np.float32)) / 10
        me = bpy.data.meshes.new(p['name'])
        me.from_pydata(P.tolist(), [], I.reshape(-1, 3).tolist())
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        me.normals_split_custom_set_from_vertices(N.tolist())
        p['key'] = f"{name}/{p['name']}"
        me.materials.append(material(p, P.min(0).tolist(), P.max(0).tolist()))
        o = bpy.data.objects.new(p['key'], me)
        o.parent = root
        scene.collection.objects.link(o)
    root.location, root.rotation_euler = (*at, 0), (0, 0, math.radians(turn))
    s = [(d['hi'][i] - d['lo'][i]) / 10 for i in range(3)]
    return root, s


def studio(size, span):
    """A seamless warm white sweep, one big soft key light and a gentle fill"""
    m, t, b = principled('backdrop', lin('#f1eee8'), Roughness=.95, Specular_IOR_Level=.1)
    me = bpy.data.meshes.new('floor')
    k = span * 40
    me.from_pydata([(-k, -k, 0), (k, -k, 0), (k, k, 0), (-k, k, 0)], [], [(0, 1, 2, 3)])
    me.materials.append(m)
    scene.collection.objects.link(bpy.data.objects.new('floor', me))
    for name, d, at, power, col in (('key', 1.3, (-1.1, -1.3, 2.1), .95, (1, .96, .9)), ('fill', 1.6, (1.6, -.8, 1.0), .28, (.9, .95, 1)), ('back', 3, (.2, 2.6, 2.6), 1.5, (1, 1, 1))):
        l = bpy.data.lights.new(name, 'AREA')
        l.size, l.color, l.energy = d * span, col, power * 34 * span * span
        o = bpy.data.objects.new(name, l)
        o.location = Vector(at) * span
        o.rotation_euler = (Vector((0, 0, size[2] * .4)) - o.location).to_track_quat('-Z', 'Y').to_euler()
        scene.collection.objects.link(o)
    w = bpy.data.worlds.new('world')
    scene.world = w
    w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = (.95, .97, 1, 1)
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = .75


def shoot(toward, W, H, file, lens=70, margin=1.1):
    """Points the camera along a direction, then backs off until every mesh corner is in frame"""
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in scene.objects if o.type == 'MESH' and o.name != 'floor' for c in o.bound_box]
    cam = bpy.data.cameras.new('camera')
    cam.lens, cam.sensor_width, cam.clip_end = lens, 36, 1e5
    o = bpy.data.objects.new('camera', cam)
    scene.collection.objects.link(o)
    scene.camera = o
    f = Vector(toward).normalized()
    q = f.to_track_quat('Z', 'Y')
    r, u = q @ Vector((1, 0, 0)), q @ Vector((0, 1, 0))
    tx, ty = 18 / lens / margin, 18 / lens * H / W / margin
    # the camera point where all four sides of the frame just touch the kit
    a = [(p.dot(r), p.dot(u), p.dot(f)) for p in pts]
    xr, xl = max(x + z * tx for x, y, z in a), min(x - z * tx for x, y, z in a)
    yt, yb = max(y + z * ty for x, y, z in a), min(y - z * ty for x, y, z in a)
    dist = max((xr - xl) / 2 / tx, (yt - yb) / 2 / ty)
    o.location = r * ((xr + xl) / 2) + u * ((yt + yb) / 2) + f * dist
    o.rotation_euler = q.to_euler()
    rd = scene.render
    rd.resolution_x, rd.resolution_y, rd.engine = W, H, 'CYCLES'
    cy = scene.cycles
    cy.samples, cy.use_denoising, cy.max_bounces = SAMPLES, True, 8
    pr = bpy.context.preferences.addons['cycles'].preferences
    try:
        pr.compute_device_type = 'METAL'
        pr.get_devices()
        for v in pr.devices: v.use = v.type != 'CPU'
        cy.device = 'GPU'
    except TypeError:
        pass  # no Metal here, so the CPU draws it
    scene.view_settings.view_transform = 'Khronos PBR Neutral'
    rd.image_settings.file_format = 'JPEG'
    rd.image_settings.quality = 90
    rd.filepath = file
    bpy.ops.render.render(write_still=True)


# Which way each kit faces the camera: (x, y, z) toward the viewer
VIEW = dict(dragster=(1, -1.15, .72), sail_car=(1, -1.2, .5), locomotive=(1, -1.2, .6), helicopter=(1, -1.2, .62), night_bus=(1, -1.15, .6),
            dump_truck=(1.1, -1, .62), tank=(1, -1.2, .75), paddle_boat=(1, -1.2, .8), moon_rover=(1, -1.2, .7), cable_car=(1.5, -.75, .45))
if WHAT == 'all':
    # Two rows, tall kits at the back
    rows = [('dragster', 'tank', 'moon_rover', 'dump_truck', 'paddle_boat'), ('locomotive', 'helicopter', 'sail_car', 'cable_car', 'night_bus')]
    for j, row in enumerate(rows):
        for i, n in enumerate(row):
            kit(n, ((i - 2) * 25, j * 27 - 13), 38 if n != 'cable_car' else 62)
    studio((125, 55, 23), 75)
    shoot((.05, -1, .62), WIDTH, round(WIDTH * .42), f'{OUT}/collection.jpg', lens=75, margin=1.03)
else:
    _, s = kit(WHAT)
    studio(s, max(s))
    shoot(VIEW[WHAT], WIDTH, round(WIDTH * .75), f'{OUT}/{WHAT}.jpg', margin=1.16)
