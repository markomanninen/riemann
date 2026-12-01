"""The numbers of the list of station 4 drawn as levels, shared by the two scenes of that station.

The levels are numbers of the drawing. They are chosen so that the four conditions of the station
hold for them, which the file checks, and they claim nothing about the sizes in the proof.
"""
import numpy as np
from part3_common import *  # noqa: F401,F403

LV = dict(mu0=2.2, mu=[3.75, 3.55, 4.0, 3.7], h=[1.2, 1.0, 1.4, 1.1], log=0.35, corr=0.25, C=3.65, errors=0.25, main=3.4, beta=3.45, loss=0.25, A=3.62)
LV["lc"] = LV["log"] + LV["corr"]                                             # the logarithm and the corrections together
LV["mh"] = float(np.mean(LV["h"]))                                            # the average height bound
LV["md"] = float(np.mean([a - b for a, b in zip(LV["mu"], LV["h"])]))          # the average of slope minus height bound
assert all(LV["mu0"] + h <= LV["C"] for h in LV["h"]), "the first condition"
assert LV["md"] - LV["lc"] <= LV["mu0"], "the second condition"
assert LV["beta"] <= min(LV["mu"]), "the third condition"
assert LV["A"] <= LV["beta"] + LV["loss"], "the fourth condition"
assert abs(LV["C"] - LV["main"] - LV["errors"]) < 1e-9
LIGHT_TEAL = "#A6E6DD"


def Y(v):
    """The height on the screen of a level of the drawing."""
    return -2.75 + (v - 1.7) * 1.4


def numchip(n, color=TEAL_):
    sq = RoundedRectangle(width=0.46, height=0.46, corner_radius=0.08, stroke_width=0, fill_color=color, fill_opacity=0.9)
    return VGroup(sq, T(str(n), S_MIN, BG, SEMIBOLD).move_to(sq))


class Levels:
    def __init__(self, L):
        v = LV; self.L = L; self.X0 = L + 1.5; self.XU = [L + 2.8 + 0.85 * k for k in range(4)]; self.XS = L + 6.8
        self.axis = Arrow(np.array([L + 0.45, Y(1.7) - 0.15, 0]), np.array([L + 0.45, Y(4.5) + 0.3, 0]), color=AXIS, stroke_width=2.5, buff=0, max_tip_length_to_length_ratio=0.035)
        self.axl = T("larger", S_MIN, MUTED).next_to(self.axis, UP, buff=0.14)
        self.mu0 = self.mark(self.X0, v["mu0"], TEAL_, 1.0, 6)
        # A symbol of the drawing carries the name that the narrator uses for it, and the name comes and goes with the symbol.
        self.mu0l = VGroup(MathTex(r"\mu_0", font_size=34, color=TEAL_).move_to(np.array([self.X0, Y(v["mu0"]) + 0.32, 0])),
                           T("the slope of the first lattice", S_MIN, TEAL_).move_to(np.array([self.X0 - 0.5, Y(v["mu0"]) - 0.63, 0]), aligned_edge=LEFT))  # below the level that the second condition draws under the slope
        self.mu = VGroup(*[self.mark(x, m, LIGHT_TEAL, 0.56, 4) for x, m in zip(self.XU, v["mu"])])
        self.mul = VGroup(*[MathTex(rf"\mu_{k + 1}", font_size=28, color=LIGHT_TEAL).move_to(np.array([x, Y(m) + 0.3, 0])) for k, (x, m) in enumerate(zip(self.XU, v["mu"]))])
        hi = int(np.argmax(v["mu"])); top_ = self.mul[hi]
        self.mul.submobjects[hi] = VGroup(top_, T("the slopes of the further lattices", S_MIN, LIGHT_TEAL).move_to(np.array([(self.XU[0] + self.XU[3]) / 2 - 0.3, Y(max(v["mu"])) + 0.74, 0])))
        self.beta = Line(np.array([self.XU[0] - 0.42, Y(v["beta"]), 0]), np.array([self.XU[3] + 0.42, Y(v["beta"]), 0]), color=PURPLE_, stroke_width=4)
        self.betal = MathTex(r"\beta", font_size=36, color=PURPLE_).move_to(np.array([self.XU[0] - 0.75, Y(v["beta"]), 0]))
        self.betan = T("the bridge number", S_MIN, PURPLE_).move_to(np.array([(self.XU[1] + self.XU[2]) / 2, Y(v["beta"]) - 0.3, 0]))
        self.carry = DashedLine(np.array([self.XU[3] + 0.42, Y(v["beta"]), 0]), np.array([self.XS + 0.4, Y(v["beta"]), 0]), color=PURPLE_, stroke_width=2.5, dash_length=0.08)
        xb = self.XS + 0.55; top = Y(v["beta"] + v["loss"])
        self.lossb = VGroup(Line(np.array([xb, Y(v["beta"]), 0]), np.array([xb, top, 0]), color=PURPLE_, stroke_width=3),
                            Line(np.array([xb - 0.1, top, 0]), np.array([xb + 0.1, top, 0]), color=PURPLE_, stroke_width=3))
        self.lossl = T("the loss", S_MIN, PURPLE_).move_to(np.array([xb, Y(v["beta"]) - 0.3, 0]))  # under the bracket, clear of the column of the conditions
        self.sums = self.mark(self.XS, v["A"], BLUE_, 0.7, 6)
        self.sumsl = VGroup(MathTex(r"A_1+\dots+A_m", font_size=26, color=BLUE_).move_to(np.array([self.XS, Y(v["A"]) + 0.5, 0])),
                            lines("the m weighted sums", "over primes", size=S_MIN, color=BLUE_, align=ORIGIN, buff=0.09).move_to(np.array([self.XS, Y(v["A"]) + 1.12, 0])))
        self.panel = self.conditions()

    @staticmethod
    def mark(x, v, color, w=0.7, sw=5):
        return Line(np.array([x - w / 2, Y(v), 0]), np.array([x + w / 2, Y(v), 0]), color=color, stroke_width=sw)

    @staticmethod
    def conditions(x=1.7):
        rows = [(1.55, "First condition", "for every lattice u", [r"\mu_0 + h_u\ \leq\ m\cdot(\text{main term}) + \text{errors}"]),
                (0.4, "Second condition", "", [r"\text{average of }(\mu_u - h_u)", r"-\ \log J\ -\ \text{corrections}\ \leq\ \mu_0"]),
                (-1.25, "Third condition", "for every lattice u", [r"\beta\ \leq\ \mu_u"]),
                (-2.4, "Fourth condition", "", [r"A_1 + \dots + A_m\ \leq\ \beta + \text{loss}"])]
        out = VGroup()
        for n, (y, name, every, fs) in enumerate(rows, 1):
            c = numchip(n).move_to(np.array([x + 0.23, y, 0]))
            t = T(name, S_SMALL, SOFT).move_to(np.array([x + 0.68, y, 0]), aligned_edge=LEFT)
            e = T(every, S_MIN, MUTED).next_to(t, RIGHT, buff=0.22).align_to(t, DOWN) if every else VGroup()
            f = para(VGroup(*[MathTex(s, font_size=28, color=INK) for s in fs]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)).next_to(c, DOWN, buff=0.2, aligned_edge=LEFT)
            out.add(VGroup(c, t, e, f))
        return out

    def base(self):
        """What the drawing shows when all four conditions have been told."""
        return VGroup(self.axis, self.axl, self.mu0, self.mu0l, self.mu, self.mul, self.beta, self.betal, self.betan, self.carry, self.lossb, self.lossl, self.sums, self.sumsl, self.panel)
