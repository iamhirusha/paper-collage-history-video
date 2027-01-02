"""Quick object-wipe transitions between scenes.

The hero object of the story (a block, a chest, a coin) sweeps across the frame
in about 0.32 s. It covers the cut in the middle, and the next scene is already
underneath for the second half. It never stops on top of the subject.

The object is scaled so it covers both the full height and the full width of the
frame, whatever its shape. Its path starts and ends far enough outside the frame
that the whole object, including its tilt and shadow, is off screen at both ends,
so it never pops in or out.

Usage in a render script:

  from transitions import rounded_starts, wipe_windows, active_wipe, wipe_pose, scene_under_wipe

  STARTS = rounded_starts([5.75, 10.85, 20.15])  # whole-frame scene starts
  WIPES = wipe_windows(STARTS)          # 0.32 s windows centered on each cut

  def render_frame(t):
      canvas = Image.new("RGBA", (W, H), (0, 0, 0, 255))
      scene_under_wipe(t, SCENES, WIPES)(canvas, t)
      w = active_wipe(t, WIPES)
      if w:
          x, y, rot, scale = wipe_pose(w, hero)
          paste_sprite(canvas, hero, x, y, scale=scale, rot=rot)
      canvas = paper_grade(canvas)
      ...draw caption...

  wipe_pose(w, hero) returns the position, tilt, and scale for that moment.
  Pass the same sprite that you paste. The sprite's anchor should be its center.

Keep backgrounds full frame during a wipe. Do not slide a background in, or a
black edge shows while the wipe object leaves.
"""
import math

from engine import W, H, lerp, prog, ease_in_out

WIPE_SECONDS = 0.32
FPS = 30


def frame_time(t, fps=FPS):
    """Round a time to the nearest whole frame, so cuts land on a frame."""
    return round(t * fps) / fps


def rounded_starts(scene_starts, fps=FPS):
    """Scene starts rounded to whole frames; use for scene list AND wipes."""
    return [frame_time(st, fps) for st in scene_starts]


def wipe_windows(scene_starts, duration=WIPE_SECONDS):
    """Windows (start, middle, end) centered on each scene change.

    Middles are rounded to whole frames with frame_time, the same rounding
    scene_for applies to the scene list, so the wipe middle and the scene
    cut are the same instant even for tall or round wipe objects.
    """
    half = duration / 2
    return [(st - half, st, st + half) for st in rounded_starts(scene_starts)]


def active_wipe(t, windows):
    """Return (progress 0..1, middle) if t is inside a wipe, else None."""
    for a, mid, b in windows:
        if a <= t <= b:
            return prog(t, a, b - a), mid
    return None


def _sprite_size(sprite):
    im = sprite.img if hasattr(sprite, "img") else sprite
    return im.width, im.height


def wipe_scale(sprite, margin=1.15):
    """Scale that makes the sprite cover the full frame height and width, so it hides the cut."""
    w, h = _sprite_size(sprite)
    return margin * max(H / max(1, h), W / max(1, w))


def wipe_pose(wipe, sprite, y=None, margin=1.15, rot_from=-10, rot_to=8, pad=60):
    """Position, tilt, and scale of the wipe object.

    Returns (x, y, rot, scale). The object crosses from fully off the left edge
    to fully off the right edge. The end positions come from the scaled size,
    the largest tilt, and pad pixels for the shadow.
    """
    p, _ = wipe
    e = ease_in_out(p)
    scale = wipe_scale(sprite, margin)
    sw, sh = (v * scale for v in _sprite_size(sprite))
    tilt = math.radians(max(abs(rot_from), abs(rot_to)))
    half_w = (sw * math.cos(tilt) + sh * math.sin(tilt)) / 2 + pad
    x_from = -half_w
    x_to = W + half_w
    return lerp(x_from, x_to, e), (H / 2 if y is None else y), lerp(rot_from, rot_to, e), scale


def scene_for(t, scenes):
    """scenes is a list of (start, scene_function) in time order.

    Starts are rounded to whole frames, matching wipe_windows.
    """
    fn = scenes[0][1]
    for st, f in scenes:
        if t >= frame_time(st):
            fn = f
    return fn


def scene_under_wipe(t, scenes, windows):
    """The scene to draw: the next scene once a wipe passes its middle."""
    for a, mid, b in windows:
        if mid < t <= b:
            return scene_for(mid + 0.001, scenes)
    return scene_for(t, scenes)
