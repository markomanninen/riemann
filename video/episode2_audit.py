"""Check the scenes of the animated Part 2 video for text outside the safe margin and for near-empty frames.

Usage:
  python3 video/episode2_audit.py

For every scene the script sets the picture at its start, its middle and its end. It reports every
visible text that reaches outside the safe area, every text that overlaps another visible text, and
every text that crosses the border of a card, such as an axis label that sticks out of its chart.
It then walks through each scene in steps of one second and reports the moments at which less than
a quarter of a percent of the picture below the chapter line is lit.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import matplotlib.text as mt  # noqa: E402
from episode2_render import *  # noqa: E402,F401,F403

CARD_RGB = mpl.colors.to_rgb(CARD)


def cards(fig, r):
    """The boxes of the cards of a figure, in pixels. A card is a rounded box in the card colour."""
    out = []
    for q in fig.findobj(FancyBboxPatch):
        if tuple(q.get_facecolor()[:3]) == CARD_RGB and q.get_visible():
            out.append(q.get_window_extent(r))
    return out


def visible(t):
    return t.get_text().strip() and t.get_visible() and (t.get_alpha() is None or t.get_alpha() > 0.05)


def main():
    tl, sched = schedule(); outside, overlap, sparse, crossing = [], [], [], []
    for i, (e0, e1, fn, kw, name) in enumerate(sched):
        T = e1 - e0; fig = plt.figure(figsize=(W, H), dpi=DPI); up = fn(fig, T, **kw)
        for moment in (0.0, T * 0.5, T - 0.05):
            up(moment); fig.canvas.draw(); r = fig.canvas.get_renderer(); boxes = []; frames_ = cards(fig, r)
            for t in fig.findobj(mt.Text):
                if not visible(t): continue
                b = t.get_window_extent(r); label = t.get_text()[:38].replace("\n", " ")
                if b.x0 < 50 or b.x1 > 1230 or b.y0 < 34 or b.y1 > 686:
                    outside.append((name, round(moment, 1), label, int(b.x0), int(b.x1), int(b.y0), int(b.y1)))
                for c in frames_:  # a text that touches a card has to lie inside it, with four pixels of air
                    touches = min(b.x1, c.x1) - max(b.x0, c.x0) > 2 and min(b.y1, c.y1) - max(b.y0, c.y0) > 2
                    inside = b.x0 >= c.x0 + 4 and b.x1 <= c.x1 - 4 and b.y0 >= c.y0 + 4 and b.y1 <= c.y1 - 4
                    if touches and not inside:
                        crossing.append((name, label, f"text {int(b.x0)} to {int(b.x1)} px, card {int(c.x0)} to {int(c.x1)} px"))
                boxes.append((b, label, t))
            for a in range(len(boxes)):
                for c in range(a + 1, len(boxes)):
                    b1, l1, t1 = boxes[a]; b2, l2, t2 = boxes[c]
                    if t1.axes is not t2.axes: continue
                    w = min(b1.x1, b2.x1) - max(b1.x0, b2.x0); h = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
                    if w > 6 and h > 6: overlap.append((name, round(moment, 1), l1, l2))
        plt.close(fig)
        fig = plt.figure(figsize=(W, H), dpi=40); up = fn(fig, T, **kw); low = []
        for moment in np.arange(0.9, T, 1.0):
            up(moment); fig.canvas.draw(); a = np.asarray(fig.canvas.buffer_rgba())[..., :3].astype(int)[30:, :]
            lit = (a.max(axis=2) > 70).sum() / a[..., 0].size * 100
            if lit < 0.25: low.append((round(float(moment), 1), round(lit, 2)))
        plt.close(fig)
        if low: sparse.append((name, f"{T:.0f} s", low[:10]))
    for row in sorted(set(outside)): print("outside the safe area", row)
    for row in sorted(set(overlap)): print("texts overlap", row)
    for row in sorted(set(crossing)): print("text crosses the border of a card", row)
    for row in sparse: print("near-empty", row)
    print(f"{len(sched)} scenes checked, {len(set(outside))} texts outside, {len(set(overlap))} overlaps, {len(set(crossing))} texts across a card border, "
          f"{len(sparse)} scenes with near-empty moments")


if __name__ == "__main__":
    main()
