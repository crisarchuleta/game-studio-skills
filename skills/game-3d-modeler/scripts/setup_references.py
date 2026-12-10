"""Bring reference images into Blender at real-world scale, so you build to them
instead of by eye.

Each image becomes an image empty on its view plane, scaled so a known real
measurement in the picture is the right length in metres, and centred on the
origin. Crop each picture tight to the object first (or pass --span) so the
scale is exact.

Usage, headless (saves a .blend you then open and model in):
  blender -b --python setup_references.py -- \
      --side side.jpg:2.10 --front front.jpg:0.80 --top top.jpg:2.10 \
      --out refs.blend
  python setup_references.py -- ...                  (with `pip install bpy`)

Each argument is IMAGE:METRES, where METRES is the real width of the object as
it appears across the image (side view: length, front view: width, top view:
length). Use IMAGE:METRES:PIXELS when you know the object spans only PIXELS of
the image width (for example a 2.1 m bike that covers 1500 of 2000 pixels).

Views (Blender is Z-up, -Y is front):
  side  -> Y/Z plane, seen from +X (right view, numpad 3). The picture's right edge
           points to +Y; Blender's front is -Y, so use a picture whose front faces left
  front -> X/Z plane facing -Y (front view, numpad 1)
  top   -> X/Y plane, seen from above (numpad 7)

Image empties draw their larger side at the display size, so the size is
corrected for portrait pictures. Opacity is set low and depth to back so the
model stays visible over them.
"""

import argparse
import math
import os
import sys

import bpy

VIEWS = {
    # rotation (radians) that puts the picture on the right plane
    "front": (math.pi / 2, 0.0, 0.0),
    "side": (math.pi / 2, 0.0, math.pi / 2),
    "top": (0.0, 0.0, 0.0),
}


def _args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser(description="Load reference images at real scale")
    for view in VIEWS:
        p.add_argument(f"--{view}", help="IMAGE:METRES[:PIXELS]")
    p.add_argument("--opacity", type=float, default=0.5)
    p.add_argument("--keep-scene", action="store_true", help="don't clear the default scene")
    p.add_argument("--out", help="save the .blend here")
    return p.parse_args(argv)


def _parse(spec):
    parts = spec.rsplit(":", 2)
    # Windows paths have a drive colon; rebuild the path if needed.
    if len(parts) == 3 and not _is_number(parts[1]):
        parts = [parts[0] + ":" + parts[1], parts[2]]
    path = parts[0]
    metres = float(parts[1])
    span_px = float(parts[2]) if len(parts) > 2 else None
    return path, metres, span_px


def _is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False


def add_reference(view, path, metres, span_px=None, opacity=0.5):
    img = bpy.data.images.load(os.path.abspath(path), check_existing=True)
    w, h = img.size
    if w == 0 or h == 0:
        raise ValueError(f"could not read image size for {path}")
    span = span_px or w
    image_width_m = metres * (w / span)  # real width covered by the whole image
    display = image_width_m * max(w, h) / w  # empties draw the larger side at this size

    empty = bpy.data.objects.new(f"REF_{view}", None)
    empty.empty_display_type = "IMAGE"
    empty.data = img
    empty.empty_display_size = display
    empty.empty_image_offset = (-0.5, -0.5)
    empty.empty_image_depth = "BACK"
    empty.use_empty_image_alpha = True
    empty.color[3] = opacity
    empty.rotation_euler = VIEWS[view]
    empty.hide_render = True
    empty["ref_real_width_m"] = metres
    empty["ref_image_width_m"] = image_width_m
    bpy.context.scene.collection.objects.link(empty)
    lock = bpy.data.collections.get("References") or bpy.data.collections.new("References")
    if lock.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(lock)
    bpy.context.scene.collection.objects.unlink(empty)
    lock.objects.link(empty)
    lock.hide_select = True  # can't be grabbed by accident while modelling
    print(f"{view}: {os.path.basename(path)} {w}x{h}px, image width {image_width_m:.3f} m, "
          f"object {metres:.3f} m")
    return empty


def main():
    args = _args()
    if not args.keep_scene:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1.0
    made = []
    for view in VIEWS:
        spec = getattr(args, view)
        if spec:
            path, metres, span = _parse(spec)
            made.append(add_reference(view, path, metres, span, args.opacity))
    if not made:
        print("No references given. Pass --side/--front/--top IMAGE:METRES")
        return
    if args.out:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(args.out))
        print(f"saved {args.out}")


if __name__ == "__main__":
    main()
