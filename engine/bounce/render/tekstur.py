"""Surfaces with something to see on them: plaster, wood, cloth, carpet, tiles, brushed metal. Use these instead of a plain mat() on
every large surface. The Ondel-Ondel episode is the measure (tools/ukur_detail.py: at most 45% empty picture)."""
import bpy
from sets import hexcol


def _mix(h, k):
    """h made darker (k < 1) or lighter (k > 1)."""
    v = [int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    v = [min(255, int(c * k)) if k <= 1 else int(c + (255 - c) * (k - 1)) for c in v]
    return "#%02x%02x%02x" % tuple(v)


def _start(name, rough, metal=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    return m, nt, b, nt.nodes.new("ShaderNodeTexCoord")


def _noise(nt, tc, scale, detail=4.0):
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = scale if isinstance(scale, tuple) else (scale,) * 3
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 1.0
    n.inputs["Detail"].default_value = detail
    nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
    return n.outputs["Fac"]


def _ramp(nt, fac, c1, c2, a=0.35, z=0.65):
    r = nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].position, r.color_ramp.elements[0].color = a, hexcol(c1)
    r.color_ramp.elements[1].position, r.color_ramp.elements[1].color = z, hexcol(c2)
    nt.links.new(fac, r.inputs[0])
    return r.outputs[0]


def _bump(nt, b, fac, strength, dist=0.06, invert=False):
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value, bp.invert = strength, dist, invert
    nt.links.new(fac, bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])


def plester(name, c, depth=0.86, bump=0.35):
    m, nt, b, tc = _start(name, 0.88)
    nt.links.new(_ramp(nt, _noise(nt, tc, 0.55, 6), _mix(c, depth), c), b.inputs["Base Color"])
    _bump(nt, b, _noise(nt, tc, 3.2, 5), bump)
    return m


def kayu(name, c, along="x", depth=0.66, rough=0.6):
    m, nt, b, tc = _start(name, rough)
    s = {"x": (0.28, 3.4, 3.4), "y": (3.4, 0.28, 3.4), "z": (3.4, 3.4, 0.28)}[along]
    f = _noise(nt, tc, s, 5)
    nt.links.new(_ramp(nt, f, _mix(c, depth), c, 0.36, 0.6), b.inputs["Base Color"])
    _bump(nt, b, f, 0.2, 0.04)
    return m


def logam(name, c, along="z", depth=0.7):
    m, nt, b, tc = _start(name, 0.36, 0.45)
    f = _noise(nt, tc, {"x": (0.15, 9, 9), "z": (9, 9, 0.15)}[along], 3)
    nt.links.new(_ramp(nt, f, _mix(c, depth), c), b.inputs["Base Color"])
    return m


def _grid(name, c1, c2, joint, w, h, gap, offset, rough, bump, flat=False, wear=0.0):
    """Bricks, tiles or weave. flat = seen from above (x, y), otherwise on walls (x + y, z)."""
    m, nt, b, tc = _start(name, rough)
    vec = tc.outputs["Object"]
    if not flat:
        sep, comb, add = (nt.nodes.new("ShaderNode" + n) for n in ("SeparateXYZ", "CombineXYZ", "Math"))
        nt.links.new(vec, sep.inputs[0])
        nt.links.new(sep.outputs["X"], add.inputs[0])
        nt.links.new(sep.outputs["Y"], add.inputs[1])
        nt.links.new(add.outputs[0], comb.inputs["X"])
        nt.links.new(sep.outputs["Z"], comb.inputs["Y"])
        vec = comb.outputs[0]
    br = nt.nodes.new("ShaderNodeTexBrick")
    for k, v in (("Color1", c1), ("Color2", c2), ("Mortar", joint)):
        br.inputs[k].default_value = hexcol(v)
    for k, v in (("Scale", 1.0), ("Mortar Size", gap), ("Brick Width", w), ("Row Height", h)):
        br.inputs[k].default_value = v
    br.offset = offset
    nt.links.new(vec, br.inputs["Vector"])
    col = br.outputs["Color"]
    if wear:
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
        mx.inputs[0].default_value = wear
        nt.links.new(col, mx.inputs[6])
        nt.links.new(_ramp(nt, _noise(nt, tc, 0.5, 6), "#9a9a9a", "#ffffff"), mx.inputs[7])
        col = mx.outputs[2]
    nt.links.new(col, b.inputs["Base Color"])
    _bump(nt, b, br.outputs["Fac"], bump, 0.05, invert=True)
    return m


def bata(name, c, joint="#d9c7b8"):
    return _grid(name, c, _mix(c, 0.78), joint, 1.7, 0.62, 0.05, 0.5, 0.85, 0.5, wear=0.5)


def keramik(name, c, c2=None, joint="#ffffff", size=1.0, flat=False):
    return _grid(name, c, c2 or _mix(c, 0.9), joint, size, size, 0.04, 0.0, 0.35, 0.35, flat, wear=0.35)


def kain(name, c, size=0.11, flat=False):
    return _grid(name, c, _mix(c, 0.93), _mix(c, 0.86), size, size, 0.012, 0.0, 0.96, 0.3, flat, wear=0.55)


def karpet(name, c, c2):
    return _grid(name, c, c2, _mix(c, 0.7), 3.0, 3.0, 0.05, 0.0, 0.97, 0.3, True, wear=0.7)
