"""Quick object-wipe transitions between scenes.

The hero object of the story (a block, a chest, a coin) sweeps across the frame
in about 0.32 s. It covers the cut in the middle, and the next scene is already
underneath for the second half. It never stops on top of the subject.

Usage in a render script:

  from transitions import wipe_windows, active_wipe, wipe_pose, scene_under_wipe

  STARTS = [5.75, 10.85, 20.15]          # start time of every scene after the first
  WIPES = wipe_windows(STARTS)          # 0.32 s windows centered on each cut

  def render_frame(t):
      canvas = Image.new("RGBA", (W, H), (0, 0, 0, 255))
      scene_under_wipe(t, SCENES, WIPES)(canvas, t)
      w = active_wipe(t, WIPES)
      if w:
          x, y, rot = wipe_pose(w)
          paste_sprite(canvas, hero, x, y, scale=wipe_scale(hero), rot=rot)
      canvas = paper_grade(canvas)
      ...draw caption...

Keep backgrounds full frame during a wipe. Do not slide a background in, or a
black edge shows while the wipe object leaves.
"""
from engine import W, H, lerp, prog, ease_in_out

WIPE_SECONDS = 0.32


def wipe_windows(scene_starts, duration=WIPE_SECONDS):
    """Windows (start, middle, end) centered on each scene change."""
    half = duration / 2
    return [(st - half, st, st + half) for st in scene_starts]


def active_wipe(t, windows):
    """Return (progress 0..1, middle) if t is inside a wipe, else None."""
    for a, mid, b in windows:
        if a <= t <= b:
            return prog(t, a, b - a), mid
    return None


def wipe_pose(wipe, y=None, x_from=-900, x_to=W + 900, rot_from=-10, rot_to=8):
    """Position and tilt of the wipe object: it crosses from off the left edge to off the right."""
    p, _ = wipe
    e = ease_in_out(p)
    return lerp(x_from, x_to, e), (H / 2 if y is None else y), lerp(rot_from, rot_to, e)


def wipe_scale(sprite, margin=1.15):
    """Scale that makes the sprite taller than the frame, so it hides the cut."""
    h = sprite.img.height if hasattr(sprite, "img") else sprite.height
    return margin * H / max(1, h)


def scene_for(t, scenes):
    """scenes is a list of (start, scene_function) in time order."""
    fn = scenes[0][1]
    for st, f in scenes:
        if t >= st:
            fn = f
    return fn


def scene_under_wipe(t, scenes, windows):
    """The scene to draw: the next scene once a wipe passes its middle."""
    for a, mid, b in windows:
        if mid < t <= b:
            return scene_for(mid + 0.001, scenes)
    return scene_for(t, scenes)
