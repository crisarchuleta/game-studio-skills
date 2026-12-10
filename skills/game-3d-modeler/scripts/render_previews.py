"""Grey clay preview renders of a model from several views, headless and CPU only.

Use them to check shapes against references, to catch clipping and inside-out
faces before export, and as the pictures you show the user before they choose.
Grey renders are also the check before any character or clothing upload.

Usage:
  blender -b model.blend --python render_previews.py -- --out previews/ [--objects A,B]
          [--views front,side,back,top,three_quarter] [--size 1024] [--samples 16]
  python render_previews.py -- --blend model.blend --out previews/  (with `pip install bpy`)

Writes one PNG per view, named <view>.png. Reference empties and hidden objects
are left out. The camera is orthographic for straight views (measurable against
references) and perspective for the three-quarter view.
"""

import argparse
import math
import os
import sys

import bpy  # import bpy before mathutils (needed with pip bpy)
from mathutils import Vector

VIEWS = {
    # direction from the model centre to the camera (Blender: -Y is front, Z up)
    "front": Vector((0, -1, 0)),
    "back": Vector((0, 1, 0)),
    "side": Vector((1, 0, 0)),
    "left": Vector((-1, 0, 0)),
    "top": Vector((0, 0, 1)),
    "three_quarter": Vector((1, -1.3, 0.8)),
}


def _args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser(description="Clay preview renders")
    p.add_argument("--blend")
    p.add_argument("--out", default="previews")
    p.add_argument("--objects", help="comma list of objects to show (default: all visible meshes)")
    p.add_argument("--views", default="front,side,top,three_quarter")
    p.add_argument("--size", type=int, default=1024)
    p.add_argument("--samples", type=int, default=16)
    return p.parse_args(argv)


def _bounds(objs):
    pts = []
    for o in objs:
        pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi


def main():
    args = _args()
    if args.blend:
        bpy.ops.wm.open_mainfile(filepath=args.blend)
    scene = bpy.context.scene
    if args.objects:
        wanted = set(args.objects.split(","))
        objs = [o for o in scene.objects if o.name in wanted]
    else:
        objs = [o for o in scene.objects if o.type == "MESH" and not o.hide_render and o.visible_get()]
    if not objs:
        print("No meshes to render")
        return
    shown = set(o.name for o in objs)
    for o in scene.objects:
        if o.type in {"MESH", "CURVE", "SURFACE", "META", "FONT"} and o.name not in shown:
            o.hide_render = True

    clay = bpy.data.materials.get("_preview_clay") or bpy.data.materials.new("_preview_clay")
    clay.diffuse_color = (0.7, 0.7, 0.7, 1.0)
    clay.use_nodes = True
    bsdf = clay.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.7, 0.7, 0.7, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.6
    scene.view_layers[0].material_override = clay

    lo, hi = _bounds(objs)
    centre = (lo + hi) / 2
    radius = max((hi - lo).length / 2, 0.01)

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = args.samples
    scene.cycles.use_denoising = False
    scene.render.resolution_x = args.size
    scene.render.resolution_y = args.size
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"

    world = scene.world or bpy.data.worlds.new("_preview_world")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.08, 0.09, 0.11, 1.0)  # dark backdrop so grey clay stands out
        bg.inputs["Strength"].default_value = 1.0

    sun_data = bpy.data.lights.new("_preview_sun", "SUN")
    sun_data.energy = 3.0
    sun = bpy.data.objects.new("_preview_sun", sun_data)
    sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(35))
    scene.collection.objects.link(sun)
    fill_data = bpy.data.lights.new("_preview_fill", "SUN")
    fill_data.energy = 1.2
    fill = bpy.data.objects.new("_preview_fill", fill_data)
    fill.rotation_euler = (math.radians(-60), math.radians(0), math.radians(-150))
    scene.collection.objects.link(fill)

    cam_data = bpy.data.cameras.new("_preview_cam")
    cam = bpy.data.objects.new("_preview_cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam

    os.makedirs(args.out, exist_ok=True)
    for view in args.views.split(","):
        direction = VIEWS[view].normalized()
        cam.location = centre + direction * radius * 4
        up = Vector((0, 1, 0)) if view == "top" else Vector((0, 0, 1))
        cam.rotation_euler = (centre - cam.location).to_track_quat("-Z", "Y" if up.y else "Z").to_euler()
        if view == "top":
            cam.rotation_euler = (0, 0, 0)
        if view == "three_quarter":
            cam_data.type = "PERSP"
            cam_data.lens = 50
            cam_data.clip_end = radius * 20
        else:
            cam_data.type = "ORTHO"
            cam_data.ortho_scale = radius * 2.2
            cam_data.clip_end = radius * 20
        path = os.path.join(os.path.abspath(args.out), f"{view}.png")
        scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
