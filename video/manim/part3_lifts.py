"""The small chain of lifts and the frame of the first condition, shared by the two scenes of station 5."""
import numpy as np
from part3_common import *  # noqa: F401,F403

BLOCK = "#1F5566"                     # the colour of a main term, as in stations 3 and 4
OFFS = [0.0, 1.3, 2.6, 4.3, 5.6]      # the spaces 0, 1, 2, m - 1 and the last one along a chain
DOTS = 3.45                           # where the spaces that the drawing leaves out stand


def chain_row(x0, y, s=1.0, node=0.3):
    """A chain through five drawn spaces, with the lifts 1, 2 and m and dots for the lifts between."""
    xs = [x0 + s * o for o in OFFS]
    nodes = VGroup(*[Square(node, color=PURPLE_, stroke_width=2.5, fill_color=CARD, fill_opacity=1).move_to(np.array([x, y, 0])) for x in xs])
    def link(a, b):
        return Line(np.array([a, y, 0]), np.array([b, y, 0]), color=ORANGE_, stroke_width=3)
    h = node / 2; xd = x0 + s * DOTS
    lifts = VGroup(link(xs[0] + h, xs[1] - h), link(xs[1] + h, xs[2] - h), link(xs[3] + h, xs[4] - h))
    rest = VGroup(link(xs[2] + h, xd - 0.3), link(xd + 0.3, xs[3] - h), *[Dot(np.array([xd + d, y, 0]), radius=0.035, color=ORANGE_) for d in (-0.15, 0, 0.15)])
    g = VGroup(rest, lifts, nodes); g.nodes, g.lifts, g.rest, g.xs = nodes, lifts, rest, xs
    return g


def frame_parts():
    """The right side of the first condition as a frame that the lifts fill with main terms."""
    fx, fy = 5.2, -1.25
    frame = RoundedRectangle(width=2.3, height=3.3, corner_radius=0.15, color=ORANGE_, stroke_width=2.5).move_to(np.array([fx, fy, 0]))
    label = lines("the right side of", "the first condition", size=S_SMALL, color=ORANGE_, align=ORIGIN).move_to(np.array([fx, 0.95, 0]))
    ys = [-2.35, -1.6, -0.5]
    blocks = VGroup(*[VGroup(Rectangle(width=1.8, height=0.6, stroke_width=0, fill_color=BLOCK, fill_opacity=1), T("main term", S_MIN, INK)).move_to(np.array([fx, y, 0])) for y in ys])
    vdots = VGroup(*[Dot(np.array([fx, -1.05 + d, 0]), radius=0.035, color=SOFT) for d in (-0.12, 0, 0.12)])
    brace = BraceBetweenPoints(np.array([fx - 1.25, ys[0] - 0.3, 0]), np.array([fx - 1.25, ys[2] + 0.3, 0]), direction=LEFT, color=SOFT)
    mlabel = MathTex(r"m\cdot(\text{main term})", font_size=30, color=INK).next_to(brace, LEFT, buff=0.2)
    return dict(frame=frame, label=label, blocks=blocks, vdots=vdots, brace=brace, mlabel=mlabel, ys=ys, fx=fx)
