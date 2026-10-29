"""asset_qc.py - Blender 场景资产质检：三角面/非流形边/n-gon/法线翻转/UV 越界/未应用变换"""
import bpy, bmesh

def tris(me):
    return sum(len(p.vertices) - 2 for p in me.polygons)

def iss(me):
    bm = bmesh.new(); bm.from_mesh(me)
    oe = sum(1 for e in bm.edges if not e.is_manifold)
    ng = sum(1 for f in bm.faces if len(f.verts) > 4)
    v  = bm.calc_volume(signed=True) if len(bm.faces) else 0
    bm.free()
    return oe, ng, v < 0

def uv(me):
    if not me.uv_layers or me.uv_layers.active is None:
        return "NO_UV"
    d = me.uv_layers.active.data
    b = sum(1 for c in d if min(c.uv.x, c.uv.y) < -1e-4 or max(c.uv.x, c.uv.y) > 1.0001)
    return "OK" if b == 0 else f"OUT({b})"

for o in bpy.context.scene.objects:
    if o.type != 'MESH':
        continue
    oe, ng, fl = iss(o.data)
    print(o.name, tris(o.data), oe, ng, 'FLIP' if fl else '', uv(o.data),
          '' if all(abs(s - 1) < 1e-4 for s in o.scale) else 'NOSCALE')