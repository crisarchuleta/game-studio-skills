"""Mesh check for game assets. Run inside Blender (UI or headless).

Reports, per mesh object:
  - triangle count (after modifiers) and size in metres
  - non-manifold edges, loose vertices, zero-area faces
  - inside-out shells (closed shells whose signed volume is negative)
  - the sharpest angle between neighbouring faces (catches pointy artifacts that
    a "bump height" check misses on dense meshes)
And between pairs of objects:
  - overlap (meshes intersect) or the gap between them, in millimetres

Usage, headless:
  blender -b model.blend --python mesh_check.py -- [--pairs A:B,C:D] [--all-pairs]
          [--max-tris 20000] [--gap-mm 2] [--json out.json]
  python mesh_check.py -- --blend model.blend ...      (with `pip install bpy`)

In the Blender UI: open the Scripting tab, load this file, press Run Script.
Results print to the console and are returned as a dict by run().

Exit code 1 when anything fails the limits, so it can gate an export script.
"""

import argparse
import json
import math
import sys

import bpy  # import bpy before bmesh/mathutils (needed with pip bpy)
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def _args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser(description="Check meshes for game export")
    p.add_argument("--blend", help="open this .blend first (pip bpy only)")
    p.add_argument("--objects", help="comma list of object names (default: all meshes)")
    p.add_argument("--pairs", help="comma list A:B of objects that should touch or stay apart")
    p.add_argument("--all-pairs", action="store_true",
                   help="report any two meshes that intersect (clipping) among those whose bounds are close")
    p.add_argument("--max-tris", type=int, default=20000, help="per-mesh triangle limit (Roblox MeshPart: 20000)")
    p.add_argument("--gap-mm", type=float, default=2.0, help="gaps above this between paired parts are reported")
    p.add_argument("--sharp-deg", type=float, default=150.0,
                   help="report edges whose faces fold more than this many degrees from flat. "
                        "150 catches folded-back or flipped faces on hard-surface models; use about 20-30 "
                        "on clothing and organic skin to catch pointy artifacts")
    p.add_argument("--json", help="write results to this JSON file")
    return p.parse_args(argv)


def _evaluated_bmesh(obj, depsgraph):
    eval_obj = obj.evaluated_get(depsgraph)
    mesh = eval_obj.to_mesh()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.transform(obj.matrix_world)
    eval_obj.to_mesh_clear()
    bm.normal_update()
    return bm


def _shells(bm):
    """Split faces into connected shells."""
    seen = set()
    shells = []
    for f in bm.faces:
        if f.index in seen:
            continue
        stack = [f]
        shell = []
        seen.add(f.index)
        while stack:
            cur = stack.pop()
            shell.append(cur)
            for e in cur.edges:
                for nf in e.link_faces:
                    if nf.index not in seen:
                        seen.add(nf.index)
                        stack.append(nf)
        shells.append(shell)
    return shells


def _signed_volume(faces):
    vol = 0.0
    for f in faces:
        verts = [v.co for v in f.verts]
        for i in range(1, len(verts) - 1):
            vol += verts[0].dot(verts[i].cross(verts[i + 1])) / 6.0
    return vol


def _shell_closed(faces):
    for f in faces:
        for e in f.edges:
            if len(e.link_faces) != 2:
                return False
    return True


def check_object(obj, depsgraph, args):
    bm = _evaluated_bmesh(obj, depsgraph)
    bm.faces.ensure_lookup_table()
    tris = sum(len(f.verts) - 2 for f in bm.faces)
    if bm.verts:
        xs = [v.co.x for v in bm.verts]
        ys = [v.co.y for v in bm.verts]
        zs = [v.co.z for v in bm.verts]
        size = (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))
    else:
        size = (0.0, 0.0, 0.0)
    non_manifold = sum(1 for e in bm.edges if not e.is_manifold and not e.is_boundary)
    boundary = sum(1 for e in bm.edges if e.is_boundary)
    loose = sum(1 for v in bm.verts if not v.link_edges)
    zero_area = sum(1 for f in bm.faces if f.calc_area() < 1e-10)

    inside_out = 0
    shells = _shells(bm)
    for shell in shells:
        if _shell_closed(shell) and _signed_volume(shell) < 0:
            inside_out += 1

    sharpest = 0.0
    spikes = 0
    for e in bm.edges:
        if len(e.link_faces) == 2:
            a, b = e.link_faces
            if a.normal.length > 0 and b.normal.length > 0:
                ang = math.degrees(a.normal.angle(b.normal))
                sharpest = max(sharpest, ang)
                if ang > args.sharp_deg:
                    spikes += 1
    bm.free()

    problems = []
    if tris > args.max_tris:
        problems.append(f"{tris} triangles is over the {args.max_tris} limit")
    if non_manifold:
        problems.append(f"{non_manifold} non-manifold edges")
    if inside_out:
        problems.append(f"{inside_out} inside-out shell(s)")
    if zero_area:
        problems.append(f"{zero_area} zero-area faces")
    if loose:
        problems.append(f"{loose} loose vertices")
    if spikes:
        problems.append(f"{spikes} edges folded over {args.sharp_deg:.0f} degrees (spikes or flipped faces)")
    return {
        "name": obj.name,
        "triangles": tris,
        "size_m": [round(s, 4) for s in size],
        "shells": len(shells),
        "open_edges": boundary,
        "non_manifold_edges": non_manifold,
        "inside_out_shells": inside_out,
        "zero_area_faces": zero_area,
        "loose_vertices": loose,
        "sharpest_fold_deg": round(sharpest, 1),
        "problems": problems,
    }


def _bvh(obj, depsgraph):
    bm = _evaluated_bmesh(obj, depsgraph)
    tree = BVHTree.FromBMesh(bm)
    verts = [v.co.copy() for v in bm.verts]
    bm.free()
    return tree, verts


def _bounds(obj):
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi


def _bounds_near(a, b, margin):
    alo, ahi = _bounds(a)
    blo, bhi = _bounds(b)
    return all(alo[i] - margin <= bhi[i] and blo[i] - margin <= ahi[i] for i in range(3))


def check_pair(a, b, depsgraph, args, cache, report_gap=True):
    for o in (a, b):
        if o.name not in cache:
            cache[o.name] = _bvh(o, depsgraph)
    ta, va = cache[a.name]
    tb, vb = cache[b.name]
    overlaps = len(ta.overlap(tb))
    gap = math.inf
    for verts, tree in ((va, tb), (vb, ta)):
        for co in verts:
            hit = tree.find_nearest(co)
            if hit[0] is not None:
                gap = min(gap, hit[3])
    gap_mm = None if gap == math.inf else round(gap * 1000, 2)
    result = {"a": a.name, "b": b.name, "intersecting_face_pairs": overlaps, "gap_mm": gap_mm, "problems": []}
    if overlaps:
        result["problems"].append(f"meshes intersect ({overlaps} face pairs)")
    elif report_gap and gap_mm is not None and gap_mm > args.gap_mm:
        result["problems"].append(f"gap of {gap_mm} mm (limit {args.gap_mm} mm)")
    return result


def run(args=None):
    args = args or _args()
    if args.blend:
        bpy.ops.wm.open_mainfile(filepath=args.blend)
    depsgraph = bpy.context.evaluated_depsgraph_get()
    if args.objects:
        objs = [bpy.data.objects[n] for n in args.objects.split(",")]
    else:
        objs = [o for o in bpy.context.scene.objects if o.type == "MESH"]

    report = {"objects": [check_object(o, depsgraph, args) for o in objs], "pairs": []}

    # Named pairs are checked for gaps and overlap. --all-pairs only looks for
    # meshes that intersect (clipping), because most neighbours aren't meant to touch.
    pairs = {}
    if args.pairs:
        for item in args.pairs.split(","):
            n1, n2 = item.split(":")
            pairs[frozenset((n1, n2))] = (bpy.data.objects[n1], bpy.data.objects[n2], True)
    if args.all_pairs:
        margin = max(args.gap_mm / 1000.0, 0.001) * 5
        for i, a in enumerate(objs):
            for b in objs[i + 1:]:
                key = frozenset((a.name, b.name))
                if key not in pairs and _bounds_near(a, b, margin):
                    pairs[key] = (a, b, False)
    cache = {}
    for a, b, report_gap in pairs.values():
        report["pairs"].append(check_pair(a, b, depsgraph, args, cache, report_gap))

    failed = 0
    print("\n=== Mesh check ===")
    for r in report["objects"]:
        status = "OK  " if not r["problems"] else "FAIL"
        failed += bool(r["problems"])
        sx, sy, sz = r["size_m"]
        print(f"{status} {r['name']}: {r['triangles']} tris, {sx:.3f} x {sy:.3f} x {sz:.3f} m, "
              f"sharpest fold {r['sharpest_fold_deg']} deg")
        for p in r["problems"]:
            print(f"       - {p}")
    for r in report["pairs"]:
        status = "OK  " if not r["problems"] else "FAIL"
        failed += bool(r["problems"])
        detail = "intersecting" if r["intersecting_face_pairs"] else f"gap {r['gap_mm']} mm"
        print(f"{status} {r['a']} <-> {r['b']}: {detail}")
        for p in r["problems"]:
            print(f"       - {p}")
    print(f"=== {failed} problem item(s) ===\n")
    report["failed"] = failed
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(report, fh, indent=2)
    return report


if __name__ == "__main__":
    result = run()
    if bpy.app.background and result["failed"]:
        sys.exit(1)
