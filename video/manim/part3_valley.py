"""The two deciding parts of the error for one copy as bars on a logarithmic scale, shared by the scenes of station 6.

The example takes x as one million. In suitable units the first part is x divided by m and the
second is m, as the reader's map has it, and the remaining parts stay at about the square root of
x or below.
"""
import numpy as np
from part3_common import *  # noqa: F401,F403

LOGX = 6                      # x is ten to the power six in the example
DEC = 0.55                    # the height of one power of ten on the screen
GREY = "#7C838D"


class Bars:
    def __init__(self, L, logm=1.0):
        self.L = L; self.t = ValueTracker(logm); self.y0 = -2.6; self.x0 = L + 1.3
        y0, x0 = self.y0, self.x0
        self.axis = VGroup(Line(np.array([x0, y0, 0]), np.array([x0, y0 + LOGX * DEC + 0.2, 0]), color=AXIS, stroke_width=2.5), Line(np.array([x0, y0, 0]), np.array([x0 + 4.9, y0, 0]), color=AXIS, stroke_width=2.5),
                           *[Line(np.array([x0 - 0.08, y0 + k * DEC, 0]), np.array([x0, y0 + k * DEC, 0]), color=AXIS, stroke_width=2) for k in range(0, LOGX + 1, 2)])
        self.ticks = VGroup(*[T("1" if k == 0 else pow10(k), S_MIN, MUTED).move_to(np.array([x0 - 0.22, y0 + k * DEC, 0]), aligned_edge=RIGHT) for k in range(0, LOGX + 1, 2)])
        self.xb, self.xg, self.xr = x0 + 0.9, x0 + 2.1, [x0 + 3.3, x0 + 4.2]
        def bar(x, h, color, w=0.75):
            h = max(h, 0.02); return Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=0.95).move_to(np.array([x, y0 + h / 2, 0]))
        self.blue = always_redraw(lambda: bar(self.xb, (LOGX - self.t.get_value()) * DEC, BLUE_))
        self.green = always_redraw(lambda: bar(self.xg, self.t.get_value() * DEC, GREEN_))
        self.bn = Integer(10, font_size=26, color=BLUE_, group_with_commas=True)
        self.bn.add_updater(lambda m: m.set_value(round(10 ** (LOGX - self.t.get_value()))).move_to(np.array([self.xb, y0 + (LOGX - self.t.get_value()) * DEC + 0.32, 0])))
        self.gn = Integer(10, font_size=26, color=GREEN_, group_with_commas=True)
        self.gn.add_updater(lambda m: m.set_value(round(10 ** self.t.get_value())).move_to(np.array([self.xg, y0 + self.t.get_value() * DEC + 0.32, 0])))
        self.bn.update(); self.gn.update()
        self.bl = MathTex(r"x/m", font_size=30, color=BLUE_).move_to(np.array([self.xb, y0 - 0.35, 0]))
        self.gl = MathTex(r"m", font_size=30, color=GREEN_).move_to(np.array([self.xg, y0 - 0.35, 0]))
        self.grey = VGroup(bar(self.xr[0], LOGX / 2 * DEC, GREY, 0.6), bar(self.xr[1], np.log10(2) * DEC, GREY, 0.6))
        self.greyl = T("the remaining parts", S_MIN, GREY).move_to(np.array([(self.xr[0] + self.xr[1]) / 2, y0 - 0.35, 0]))
        # the slider of the number of lifts, on a logarithmic scale from 10 to 100,000
        self.sy = 1.3; self.s0, self.s1 = x0, x0 + 4.9
        self.track = Line(np.array([self.s0, self.sy, 0]), np.array([self.s1, self.sy, 0]), color=AXIS, stroke_width=4)
        self.knob = always_redraw(lambda: Circle(radius=0.14, color=PURPLE_, stroke_width=0, fill_color=PURPLE_, fill_opacity=1).move_to(np.array([self.sx(self.t.get_value()), self.sy, 0])))
        self.sl = T("the number of lifts m", S_MIN, PURPLE_).move_to(np.array([self.s0, self.sy + 0.38, 0]), aligned_edge=LEFT)

    def sx(self, t):
        return self.s0 + (t - 1) / 4 * (self.s1 - self.s0)

    def shapes(self):
        return [self.blue, self.green, *self.grey]

    def main(self):
        return VGroup(self.axis, self.ticks, self.blue, self.green, self.bn, self.gn, self.bl, self.gl, self.track, self.knob, self.sl)

    def freeze(self):
        """Stop the numbers from following the slider, before the drawing is faded out."""
        self.bn.clear_updaters(); self.gn.clear_updaters()
