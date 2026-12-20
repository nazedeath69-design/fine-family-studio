"""Test shot in the Blender Roblox-horror style: dark bedroom, figure faces the wall giggling,
head turns 180 to reveal a creepy face decal, then lunges at the camera.
Run: <venv-with-bpy>/bin/python turn_reveal.py <out_dir>   (writes PNG frames 0001..0096)
"""
import math, sys, os
import numpy as np
import bpy
from mathutils import Matrix

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "out")
FPS, END = 24, 96

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps, sc.frame_start, sc.frame_end = FPS, 1, END


# ---------- materials ----------
def mat(name, rgb, rough=0.45, emit=0.0):
    m = bpy.data.materials.new(name)
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1)
    p.inputs["Roughness"].default_value = rough
    if emit:
        p.inputs["Emission Color"].default_value = (*rgb, 1)
        p.inputs["Emission Strength"].default_value = emit
    return m


# ---------- face decals drawn in numpy (flat 2D, Roblox style) ----------
S = 256
yy, xx = np.mgrid[0:S, 0:S].astype(float)


def ellipse(cx, cy, rx, ry):
    return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1


def face_image(name, layers):
    a = np.zeros((S, S, 4))
    for mask, rgb in layers:
        a[mask] = (*rgb, 1)
    img = bpy.data.images.new(name, S, S, alpha=True)
    img.pixels.foreach_set(np.flipud(a).astype(np.float32).ravel())  # numpy row 0 = top, Blender row 0 = bottom
    img.pack()
    return img


BLACK, WHITE, RED = (0.02, 0.02, 0.02), (0.95, 0.95, 0.9), (0.35, 0.0, 0.0)
# normal: pill eyes + smile arc (ring segment, lower half)
ring = (ellipse(128, 120, 62, 58) & ~ellipse(128, 112, 52, 52)) & (yy > 140)
normal = face_image("face_normal", [(ellipse(100, 100, 9, 18), BLACK),
                                    (ellipse(156, 100, 9, 18), BLACK), (ring, BLACK)])
# creepy: huge white eyes, pin pupils, wide grin full of teeth
grin = ellipse(128, 168, 92, 40) & (yy > 150)
teeth = grin & (((xx.astype(int) // 14) % 2) == 0) & (np.abs(yy - 168) < 26)
creepy = face_image("face_creepy", [
    (ellipse(92, 92, 32, 38), BLACK), (ellipse(92, 92, 26, 32), WHITE), (ellipse(96, 96, 5, 5), BLACK),
    (ellipse(164, 92, 32, 38), BLACK), (ellipse(164, 92, 26, 32), WHITE), (ellipse(160, 96, 5, 5), BLACK),
    (grin, BLACK), (grin & ~ellipse(128, 168, 84, 33), RED), (teeth, WHITE),
    (ellipse(70, 60, 22, 3) | ellipse(186, 60, 22, 3), BLACK),  # strained brows
])


def head_material():
    """Yellow plastic with a face projected flat onto the front (local -Y); a Value node swaps faces."""
    m = mat("head", (0.95, 0.78, 0.25))
    nt, n = m.node_tree, m.node_tree.nodes
    tc, sep = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    u, v = n.new("ShaderNodeMath"), n.new("ShaderNodeMath")
    u.operation = v.operation = "MULTIPLY_ADD"
    for node, axis in ((u, "X"), (v, "Z")):
        nt.links.new(sep.outputs[axis], node.inputs[0])
        node.inputs[1].default_value, node.inputs[2].default_value = 0.85, 0.5
    comb = n.new("ShaderNodeCombineXYZ")
    nt.links.new(u.outputs[0], comb.inputs["X"]); nt.links.new(v.outputs[0], comb.inputs["Y"])
    swap = n.new("ShaderNodeValue"); swap.name = "swap"
    texs = []
    for img in (normal, creepy):
        t = n.new("ShaderNodeTexImage"); t.image, t.extension = img, "CLIP"
        nt.links.new(comb.outputs[0], t.inputs[0]); texs.append(t)
    col = n.new("ShaderNodeMix"); col.data_type = "RGBA"
    alpha = n.new("ShaderNodeMix")
    for mix, out in ((col, "Color"), (alpha, "Alpha")):
        nt.links.new(swap.outputs[0], mix.inputs[0])
        nt.links.new(texs[0].outputs[out], mix.inputs[6 if mix is col else 2])
        nt.links.new(texs[1].outputs[out], mix.inputs[7 if mix is col else 3])
    front = n.new("ShaderNodeMath"); front.operation = "LESS_THAN"
    nt.links.new(sep.outputs["Y"], front.inputs[0]); front.inputs[1].default_value = 0
    fac = n.new("ShaderNodeMath"); fac.operation = "MULTIPLY"
    nt.links.new(alpha.outputs[0], fac.inputs[0]); nt.links.new(front.outputs[0], fac.inputs[1])
    final = n.new("ShaderNodeMix"); final.data_type = "RGBA"
    final.inputs[6].default_value = (0.95, 0.78, 0.25, 1)
    nt.links.new(fac.outputs[0], final.inputs[0]); nt.links.new(col.outputs[2], final.inputs[7])
    nt.links.new(final.outputs[2], n["Principled BSDF"].inputs["Base Color"])
    return m, swap


# ---------- geometry helpers ----------
def block(name, size, loc, material, parent=None, top_pivot=False, bevel=0.07):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object; o.name = name
    o.data.transform(Matrix.Diagonal((*size, 1)))
    if top_pivot:
        o.data.transform(Matrix.Translation((0, 0, -size[2] / 2)))
    o.location = loc
    o.data.materials.append(material)
    if bevel:
        b = o.modifiers.new("bevel", "BEVEL"); b.width, b.segments = bevel, 3
    bpy.ops.object.shade_smooth()
    o.parent = parent
    return o


root = bpy.data.objects.new("root", None); sc.collection.objects.link(root)
skin, shirt, pants = mat("skin", (0.95, 0.78, 0.25)), mat("shirt", (0.08, 0.1, 0.25), 0.7), mat("pants", (0.12, 0.12, 0.13), 0.8)
block("torso", (2, 1, 2), (0, 0, 3), shirt, root)
legL = block("legL", (1, 1, 2), (-0.5, 0, 2), pants, root, True)
legR = block("legR", (1, 1, 2), (0.5, 0, 2), pants, root, True)
armL = block("armL", (1, 1, 2), (-1.5, 0, 4), skin, root, True)
armR = block("armR", (1, 1, 2), (1.5, 0, 4), skin, root, True)

hmat, swap = head_material()
neck = bpy.data.objects.new("neck", None); sc.collection.objects.link(neck)
neck.parent, neck.location = root, (0, 0, 4)
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.62, depth=1.2, location=(0, 0, 0.62))
head = bpy.context.object; head.parent = neck; head.data.materials.append(hmat)
b = head.modifiers.new("bevel", "BEVEL"); b.width, b.segments = 0.22, 5
bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.7, location=(0, 0.1, 1.15))  # long messy hair
hair = bpy.context.object; hair.scale = (1.05, 1.05, 0.55); hair.parent = neck
hair.data.materials.append(mat("hair", (0.55, 0.55, 0.55), 0.9))  # gray
bpy.ops.object.shade_smooth()
block("hairback", (1.4, 0.4, 1.6), (0, 0.55, 0.5), hair.data.materials[0], neck, bevel=0.15)

# ---------- bedroom set ----------
wood, wall, sheet = mat("wood", (0.25, 0.13, 0.06), 0.6), mat("wall", (0.35, 0.37, 0.42), 0.9), mat("sheet", (0.7, 0.72, 0.8), 0.9)
block("floor", (16, 16, 0.2), (0, 0, -0.1), wood, bevel=0)
block("backwall", (16, 0.3, 10), (0, 3.3, 5), wall, bevel=0)
block("sidewall", (0.3, 16, 10), (-5, 0, 5), wall, bevel=0)
block("window", (0.05, 2.4, 2.4), (-4.82, 0.5, 5), mat("glass", (0.3, 0.45, 1.0), 0.1, emit=3.0), bevel=0)
block("bed", (2.6, 4.2, 1.2), (-2.9, -1.0, 0.6), wood)
block("mattress", (2.4, 4.0, 0.5), (-2.9, -1.0, 1.4), sheet)
block("nightstand", (1.2, 1.0, 1.4), (3.2, 1.8, 0.7), wood)
block("lampshade", (0.7, 0.7, 0.6), (3.2, 1.8, 2.0), mat("shade", (1.0, 0.55, 0.2), 0.5, emit=6.0), bevel=0.05)

# ---------- lights: blue moonlight through the window, weak warm lamp ----------
def light(kind, loc, rgb, energy, rot=(0, 0, 0), size=1.0):
    d = bpy.data.lights.new(kind, kind); d.color, d.energy = rgb, energy
    if kind == "AREA": d.size = size
    if kind == "POINT": d.shadow_soft_size = 0.3
    o = bpy.data.objects.new(kind, d); o.location, o.rotation_euler = loc, rot
    sc.collection.objects.link(o)


light("AREA", (-4.6, 0.5, 5), (0.45, 0.6, 1.0), 900, (0, -math.radians(90), 0), 2.4)
light("POINT", (3.2, 1.6, 2.6), (1.0, 0.55, 0.25), 120)
light("AREA", (2, -3, 7), (0.5, 0.55, 0.8), 80, (math.radians(30), 0, 0), 4)  # faint fill
sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.005, 0.007, 0.015)

# ---------- camera ----------
cd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam); sc.camera = cam
cd.dof.use_dof, cd.dof.aperture_fstop = True, 1.8
cd.dof.focus_object = head
track = cam.constraints.new("TRACK_TO"); track.target, track.track_axis, track.up_axis = neck, "TRACK_NEGATIVE_Z", "UP_Y"

# ---------- animation ----------
def key(obj, path, frame, value, idx=None):
    attr = getattr(obj, path)
    if idx is None: setattr(obj, path, value)
    else: attr[idx] = value
    obj.keyframe_insert(path, index=-1 if idx is None else idx, frame=frame)


root.location = (0, 2.2, 0)
key(root, "rotation_euler", 1, (0, 0, math.pi))              # back to camera, facing the wall
for f in range(1, 44, 3):                                    # giggling shoulders
    key(root, "location", f, (0, 2.2, 0.05 if (f // 3) % 2 else 0))
key(root, "location", 44, (0, 2.2, 0))
key(neck, "rotation_euler", 1, (0, 0, 0))
key(neck, "rotation_euler", 46, (0, 0, 0))
key(neck, "rotation_euler", 56, (0, 0.0, math.pi))            # head alone spins to the camera
key(neck, "rotation_euler", 70, (0, 0.3, math.pi))            # creepy tilt
key(neck, "rotation_euler", 84, (0, 0.3, math.pi))
swap.outputs[0].default_value = 0; swap.outputs[0].keyframe_insert("default_value", frame=1)
swap.outputs[0].default_value = 1; swap.outputs[0].keyframe_insert("default_value", frame=51)
# lunge: body swings round under the head, arms reach out, rushes the lens
key(root, "rotation_euler", 84, (0, 0, math.pi))
key(root, "rotation_euler", 92, (0, 0, 2 * math.pi))
key(neck, "rotation_euler", 92, (0, 0.1, 0))
key(root, "location", 84, (0, 2.2, 0))
key(root, "location", 96, (0, -3.2, 0.4))
for arm in (armL, armR):
    key(arm, "rotation_euler", 84, (0, 0, 0))
    key(arm, "rotation_euler", 90, (-math.radians(95), 0, 0))
key(cam, "location", 1, (1.2, -6.5, 4.6))
key(cam, "location", 56, (0.9, -5.0, 4.6))
key(cd, "lens", 56, 45)
key(cd, "lens", 62, 75)                                       # snap zoom on the reveal
key(cd, "lens", 84, 75)
key(cd, "lens", 92, 40)

for action in bpy.data.actions:                              # face swap is a hard cut, not a fade
    for fc in getattr(action, "fcurves", []):
        if "default_value" in fc.data_path:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
if hasattr(bpy.types, "ActionChannelbag"):                   # Blender 5 layered actions
    for action in bpy.data.actions:
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    for fc in bag.fcurves:
                        if "default_value" in fc.data_path:
                            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

# ---------- render ----------
r = sc.render
r.engine, r.resolution_x, r.resolution_y = "CYCLES", 540, 960
r.use_motion_blur = True
sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising = "CPU", 32, True
sc.view_settings.view_transform, sc.view_settings.look = "AgX", "AgX - Medium High Contrast"
r.image_settings.file_format = "PNG"
if len(sys.argv) > 2:                                         # preview: render only the listed frames
    for f in map(int, sys.argv[2].split(",")):
        sc.frame_set(f); r.filepath = f"{OUT}/still_{f:04d}.png"
        bpy.ops.render.render(write_still=True)
else:
    r.filepath = OUT + "/f_"
    bpy.ops.render.render(animation=True)
