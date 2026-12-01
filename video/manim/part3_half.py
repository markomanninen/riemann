"""Station 6 of Part 3, second scene. Where the exponent one half comes from, the premise on m and the ceiling.

Narration 957.3 to 1034.53 s. The scene starts from the bars that the first scene of the station
ends with. The valley is the larger of x divided by m and m, drawn over m on logarithmic scales
for x equal to one million, and its lowest point is at m equal to one thousand.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403
from part3_lifts import chain_row  # noqa: E402
from part3_valley import DEC, GREY, LOGX, Bars  # noqa: E402


class Half(Timed):
    START = 957.3

    def construct(self):
        self.header(6); L = self.left; R = config.frame_width / 2 - 0.5; self.free = []
        self.name_station(3, 1011.6, pulse=False); self.name_station(2, 1015.4, pulse=False); self.name_station(1, 1023.6)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        def note(s):
            return T(s, S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        B = Bars(L); t = B.t
        t2 = head("The bound for one copy")
        rm2 = kicker("According to the reader's map").move_to(np.array([1.2, 1.3, 0]), aligned_edge=LEFT)
        ex = MathTex(r"x = 1{,}000{,}000", font_size=34, color=INK).move_to(np.array([1.2, 0.75, 0]), aligned_edge=LEFT)
        mt = MathTex(r"m\ =", font_size=34, color=PURPLE_).move_to(np.array([4.2, 0.75, 0]), aligned_edge=LEFT)
        mv = Integer(10, font_size=34, color=PURPLE_, group_with_commas=True, edge_to_fix=LEFT)
        mv.add_updater(lambda d: d.set_value(round(10 ** t.get_value())).next_to(mt, RIGHT, buff=0.2)); mv.update()
        rest = MathTex(r"\text{the remaining parts}\ \lesssim\ \sqrt{x}\ =\ 1{,}000", font_size=30, color=GREY).move_to(np.array([1.2, 0.15, 0]), aligned_edge=LEFT)
        exn = note("An example with x as one million. The heights are on a logarithmic scale.")
        self.free += B.shapes()
        self.add(t2, B.main(), B.grey, B.greyl, rm2, ex, mt, mv, rest, exn)
        # ---- 957.4  the larger of the two parts decides the size of the error
        t3 = head("The larger part decides")
        def larger():
            v = t.get_value(); x = B.xb if v <= LOGX / 2 else B.xg; top = B.y0 + max(LOGX - v, v) * DEC   # a mark on top of the larger bar
            return Line(np.array([x - 0.5, top, 0]), np.array([x + 0.5, top, 0]), color=ORANGE_, stroke_width=7)
        frame = always_redraw(larger)
        self.do(957.4, FadeOut(t2), FadeIn(t3), FadeOut(rest), FadeIn(frame), run_time=0.6)
        # the plot of the two parts over m, both on logarithmic scales
        px, py, ux, uy = 1.7, -2.6, 1.05, 0.44
        def P(a, b): return np.array([px + (a - 1) * ux, py + b * uy, 0])
        axes = VGroup(Line(P(1, 0), P(5.15, 0), color=AXIS, stroke_width=2.5), Line(P(1, 0), P(1, 6.2), color=AXIS, stroke_width=2.5),
                      *[Line(P(a, 0), P(a, 0) + DOWN * 0.08, color=AXIS, stroke_width=2) for a in (1, 3, 5)], *[Line(P(1, b), P(1, b) + LEFT * 0.08, color=AXIS, stroke_width=2) for b in (0, 3, 6)])
        xt = VGroup(*[T(s_, S_MIN, MUTED).move_to(P(a, 0) + DOWN * 0.38) for a, s_ in ((1, "10"), (3, "1,000"), (5, "100,000"))])
        yt = VGroup(*[T(s_, S_MIN, MUTED).move_to(P(1, b) + LEFT * 0.3, aligned_edge=RIGHT) for b, s_ in ((0, "1"), (3, "1,000"), (6, pow10(6)))])
        xn = T("m", S_MIN, PURPLE_).move_to(P(5.15, 0) + RIGHT * 0.25)
        def trace():
            v = t.get_value(); pts = [P(1, 5)] + [P(min(v, 3), 6 - min(v, 3))] + ([P(v, v)] if v > 3 else [])
            return VMobject(color=ORANGE_, stroke_width=6).set_points_as_corners(pts)
        tr = always_redraw(trace)
        dot = always_redraw(lambda: Dot(P(t.get_value(), max(6 - t.get_value(), t.get_value())), radius=0.1, color=ORANGE_))
        self.do(958.6, Create(axes), FadeIn(xt), FadeIn(yt), FadeIn(xn), run_time=0.7)
        self.add(tr, dot)
        self.play(t.animate.set_value(5), run_time=2.4, rate_func=linear)
        # ---- 962.0  one part falls and the other grows as m grows
        full = VMobject(color=ORANGE_, stroke_width=6).set_points_as_corners([P(1, 5), P(3, 3), P(5, 5)])
        self.remove(tr); self.add(full, dot)
        fall = Line(P(1, 5), P(5, 1), color=BLUE_, stroke_width=3); rise = Line(P(1, 1), P(5, 5), color=GREEN_, stroke_width=3)
        fl = MathTex(r"x/m", font_size=28, color=BLUE_).move_to(P(4.7, 2.75)); rl = MathTex(r"m", font_size=28, color=GREEN_).move_to(P(1.4, 2.5))
        self.do(962.0, Create(fall), FadeIn(fl), run_time=0.9)
        self.play(Create(rise), FadeIn(rl), run_time=0.9)
        self.bring_to_front(full, dot)
        # ---- 964.6  so the larger part is smallest where the two are equal
        self.do(964.6, t.animate.set_value(3), run_time=1.8)
        self.play(Flash(dot, color=ORANGE_, flash_radius=0.35), run_time=0.6)
        # ---- 968.9  they are equal when m is the square root of x, and each of them is then about the square root of x
        drop = DashedLine(P(3, 3), P(3, 0), color=ORANGE_, stroke_width=2.5, dash_length=0.08)
        eq = MathTex(r"m = \sqrt{x}", font_size=30, color=ORANGE_).move_to(P(3, 5.0))
        self.do(968.9, Create(drop), FadeIn(eq), Indicate(mv, color=ORANGE_, scale_factor=1.2), run_time=0.9)
        self.do(971.4, Indicate(B.bn, color=INK, scale_factor=1.3), Indicate(B.gn, color=INK, scale_factor=1.3), run_time=0.9)
        # ---- 974.1  the square root of x is x to the power one half, and that is where the exponent comes from
        mv.clear_updaters()
        fH = MathTex(r"\sqrt{1{,}000{,}000}\ =\ 1{,}000\ =\ x^{\,", r"1/2", r"}", font_size=36, color=INK).move_to(np.array([1.2, 0.72, 0]), aligned_edge=LEFT)
        self.do(974.1, FadeOut(ex), FadeOut(mt), FadeOut(mv), FadeOut(rm2), Write(fH), run_time=1.2)
        self.do(976.6, fH[1].animate.set_color(ORANGE_), run_time=0.4)
        hl = T("the exponent", S_SMALL, ORANGE_).next_to(fH, UP, buff=0.3).align_to(fH, RIGHT)
        self.play(FadeIn(hl, shift=DOWN * 0.1), Indicate(fH[1], color=ORANGE_, scale_factor=1.5), run_time=0.9)
        # ---- 980.3  according to the author, whose note says Time to take m like the square root of X, this is the length of the chain
        B.freeze()
        self.at(979.8); self.play(FadeOut(B.main(), B.grey, B.greyl, frame, exn, t3), run_time=0.4)
        t4 = head("The length of the chain")
        au = kicker("According to the author").move_to(np.array([L, 1.0, 0]), aligned_edge=LEFT)
        qt = H("“Time to take m like √X”", 44).move_to(np.array([L, 0.35, 0]), aligned_edge=LEFT)
        row = chain_row(L + 0.5, -1.0)
        br = BraceBetweenPoints(row.nodes[0].get_corner(DL) + DOWN * 0.1, row.nodes[4].get_corner(DR) + DOWN * 0.1, direction=DOWN, color=PURPLE_)
        bl = T("m lifts, the length of the chain", S_SMALL, PURPLE_).next_to(br, DOWN, buff=0.15)
        self.play(FadeIn(t4), FadeIn(au), run_time=0.4)
        self.do(981.2, Write(qt), run_time=1.5)
        self.do(983.8, FadeIn(row), GrowFromCenter(br), FadeIn(bl), run_time=0.9)
        # ---- 986.4  this step of the proof takes as given that m lies in a range around the square root of x
        band = Rectangle(width=0.5 * ux, height=6.1 * uy, stroke_width=0, fill_color=PURPLE_, fill_opacity=0.3).move_to(P(2.95, 3.05))
        self.free.append(band)
        fR = MathTex(r"x^{1/2-\varepsilon}\ \leq\ m\ \leq\ x^{1/2+\varepsilon/2}", font_size=38, color=INK).move_to(np.array([L, 0.5, 0]), aligned_edge=LEFT)
        gv = T("taken as given by this step", S_SMALL, PURPLE_).next_to(fR, DOWN, buff=0.35, aligned_edge=LEFT)
        t5 = head("A premise on the number of lifts")
        self.at(986.0); self.play(FadeOut(au, qt, row, br, bl, t4, eq), FadeIn(t5), run_time=0.4)
        self.do(986.6, FadeIn(band), Write(fR), run_time=1.2)
        self.play(FadeIn(gv), run_time=0.4)
        # ---- 990.0  and it makes no choice of m
        for goal in (2.78, 3.14, 2.9, 3.0):
            self.play(t.animate.set_value(goal), run_time=0.55)
        # ---- 993.1  a statement that a step takes as given is called a premise
        pr = T("a premise", 30, PURPLE_, SEMIBOLD).next_to(gv, DOWN, buff=0.4, aligned_edge=LEFT)
        self.do(993.1, FadeIn(pr, shift=UP * 0.1), Indicate(band, color=PURPLE_, scale_factor=1.05), run_time=0.9)
        # ---- 996.2  the number m is given together with the lattices and the chains of the route
        row2 = chain_row(L + 0.5, -2.05, 0.8, 0.24)
        gm = lines("m comes with the lattices and the chains of the route.", "The last scene says where those come from.", size=S_SMALL, color=SOFT).move_to(np.array([L, -2.85, 0]), aligned_edge=LEFT)
        self.do(996.2, FadeIn(row2), FadeIn(gm[0]), run_time=0.8)
        self.do(999.6, FadeIn(gm[1]), run_time=0.6)

        # ---- 1003.0  the bound for one copy becomes a ceiling for the wanted characters
        self.at(1002.5); self.play(FadeOut(t5, fR, gv, pr, row2, gm, band, axes, xt, yt, xn, full, dot, fall, rise, fl, rl, drop, fH, hl), run_time=0.5)
        t6 = head("A ceiling for the wanted characters")
        # The bound for one copy holds the wanted characters together with the unwanted ones that did not cancel.
        # The unwanted ones may enter with the opposite sign, so the wanted characters alone may stand above that bound,
        # by at most the size of the unwanted ones. The picture shows the wanted bar above the bound and below the new ceiling.
        yb = -2.6; xc = L + 2.6; w = 1.7; hg, hr, gap, hu = 1.5, 0.55, 0.3, 1.0; lx = xc + 1.45
        cy = yb + hg + hr + gap                                    # the level of the bound for one copy
        ground = Line(np.array([xc - 1.5, yb, 0]), np.array([xc + 1.5, yb, 0]), color=AXIS, stroke_width=2)
        green = Rectangle(width=w, height=hg, stroke_width=0, fill_color=GREEN_, fill_opacity=0.95).move_to(np.array([xc, yb + hg / 2, 0]))
        red = Rectangle(width=w, height=hr, stroke_width=0, fill_color=RED_, fill_opacity=0.95).move_to(np.array([xc, yb + hg + hr / 2, 0]))
        cap = Line(np.array([xc - 1.2, cy, 0]), np.array([xc + 1.2, cy, 0]), color=ORANGE_, stroke_width=6)
        gl = T("the wanted characters", S_SMALL, GREEN_).move_to(np.array([lx, green.get_y(), 0]), aligned_edge=LEFT)
        rl2 = T("unwanted ones that did not cancel", S_SMALL, RED_).move_to(np.array([lx, red.get_y(), 0]), aligned_edge=LEFT)
        cl = T("the bound for one copy", S_SMALL, ORANGE_).move_to(np.array([lx, cy, 0]), aligned_edge=LEFT)
        self.free += [green, red]
        self.play(FadeIn(t6), Create(ground), GrowFromEdge(green, DOWN), FadeIn(gl), run_time=0.6)
        self.play(GrowFromEdge(red, DOWN), FadeIn(rl2), run_time=0.5)
        self.do(1004.6, FadeIn(cap, shift=DOWN * 0.4), FadeIn(cl), run_time=0.7)
        # ---- 1006.8  once the prime sums of some unwanted characters are added to it
        over, hr2 = 0.45, 0.8                                       # the wanted bar now stands this far above the bound, and the unwanted part takes this much off it
        green2 = Rectangle(width=w, height=cy - yb + over, stroke_width=0, fill_color=GREEN_, fill_opacity=0.95).move_to(np.array([xc, yb + (cy - yb + over) / 2, 0]))
        red2 = Rectangle(width=w, height=hr2, stroke_color=RED_, stroke_width=3, fill_color=RED_, fill_opacity=0.45).move_to(np.array([xc, cy + over - hr2 / 2, 0]))
        minus = MathTex("-", font_size=44, color=INK).move_to(np.array([xc, cy + 0.25, 0]))  # in the part of the red box that stands above the bound
        rl3 = T("the unwanted ones may take off", S_SMALL, RED_).move_to(np.array([lx, cy - 0.32, 0]), aligned_edge=LEFT)
        ub = DashedVMobject(Rectangle(width=w + 0.5, height=hu, color=ORANGE_, stroke_width=3), num_dashes=40).move_to(np.array([xc, cy + hu / 2, 0]))
        ul = T("a bound for their prime sums", S_SMALL, ORANGE_).move_to(np.array([lx + 0.25, cy + hu / 2 + 0.1, 0]), aligned_edge=LEFT)
        cap2 = cap.copy().set_y(cy + hu)
        cl2 = T("a ceiling for the wanted characters", S_SMALL, ORANGE_, SEMIBOLD).move_to(np.array([lx + 0.25, cy + hu + 0.32, 0]), aligned_edge=LEFT)
        self.free += [green2, red2, minus]
        self.do(1006.8, Transform(green, green2), Transform(red, red2), FadeIn(minus), FadeOut(rl2), FadeIn(rl3), FadeOut(cl), run_time=0.9)
        self.play(Create(ub), FadeIn(ul), run_time=0.6)
        self.do(1008.6, cap.animate.set_stroke(opacity=0.45), TransformFromCopy(cap, cap2), run_time=0.9)
        self.play(FadeIn(cl2), run_time=0.4)
        # ---- 1011.2  they did not cancel at the station of the primes in classes, and the station of the auxiliary field bounded their prime sums
        three, two, one = self.route[0][2], self.route[0][1], self.route[0][0]
        self.do(1011.2, Indicate(three, color=RED_, scale_factor=1.35), Indicate(rl3, color=RED_, scale_factor=1.05), pulse(red, 7), run_time=1.0)
        self.do(1014.5, Indicate(two, color=ORANGE_, scale_factor=1.35), Indicate(ul, color=ORANGE_, scale_factor=1.06), run_time=1.0)
        # ---- 1018.7  the exponent of the ceiling is one half plus a constant times ε
        fC = MathTex(r"\text{the ceiling}\ =\ x^{\,", r"1/2", r"\,+\,(C+3)\,\varepsilon}", font_size=44, color=ORANGE_).move_to(np.array([R, -1.75, 0]), aligned_edge=RIGHT)
        fe = T("ε is the small number of the first station", S_SMALL, MUTED).next_to(fC, DOWN, buff=0.35, aligned_edge=RIGHT)
        self.do(1018.7, Write(fC), run_time=1.4)
        self.do(1021.2, Indicate(fC[1], color=INK, scale_factor=1.3), run_time=0.8)
        self.do(1022.6, FadeIn(fe), run_time=0.5)
        # ---- 1025.2  this is the ceiling that the first station asked for on its windows
        bar = Line(fC.get_corner(DL) + DOWN * 0.22, fC.get_corner(DR) + DOWN * 0.22, color=ORANGE_, stroke_width=6)
        self.do(1025.0, FadeOut(fe), Create(bar), run_time=0.5)
        self.play(bar.copy().animate.set_width(0.7).move_to(one.get_left() + LEFT * 0.6), Indicate(one, color=ORANGE_, scale_factor=1.35), run_time=1.3)
        # ---- 1028.7  and from it the claimed proof concludes, as at the first station, that no zero lies to the right of the line
        self.at(1028.1); self.play(FadeOut(ground, green, red, minus, cap, cap2, ub, ul, gl, rl3, cl2), run_time=0.4)
        cc = kicker("The claimed proof concludes").move_to(np.array([L, 1.75, 0]), aligned_edge=LEFT)
        sx0, sx1, sy0, sy1 = L + 0.9, L + 5.3, -2.75, 1.25
        strip = Rectangle(width=sx1 - sx0, height=sy1 - sy0, stroke_color=AXIS, stroke_width=2.5, fill_color=CARD, fill_opacity=1).move_to(np.array([(sx0 + sx1) / 2, (sy0 + sy1) / 2, 0]))
        mid = (sx0 + sx1) / 2
        line = Line(np.array([mid, sy0, 0]), np.array([mid, sy1, 0]), color=ORANGE_, stroke_width=4)
        zeros = VGroup(*[Dot(np.array([mid, sy0 + u * (sy1 - sy0), 0]), radius=0.07, color=INK) for u in (0.1, 0.24, 0.36, 0.52, 0.63, 0.78, 0.9)])
        free = Rectangle(width=(sx1 - sx0) / 2 - 0.04, height=sy1 - sy0 - 0.06, stroke_width=0, fill_color=GREEN_, fill_opacity=0.22).move_to(np.array([(mid + sx1) / 2 + 0.01, (sy0 + sy1) / 2, 0]))
        nz = lines("no zero", "to the right", "of the line", size=S_SMALL, color=GREEN_, align=ORIGIN).move_to(free)
        al = VGroup(MathTex("0", font_size=26, color=MUTED).move_to(np.array([sx0, sy0 - 0.3, 0])), MathTex(r"\tfrac{1}{2}", font_size=26, color=ORANGE_).move_to(np.array([mid, sy0 - 0.32, 0])), MathTex("1", font_size=26, color=MUTED).move_to(np.array([sx1, sy0 - 0.3, 0])))
        self.free += [strip, free, line]
        self.play(FadeIn(cc), FadeIn(strip), Create(line), FadeIn(al), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(z, scale=2.5) for z in zeros], lag_ratio=0.1), run_time=0.9)
        self.do(1031.0, FadeIn(free), run_time=0.8)
        self.play(FadeIn(nz), run_time=0.5)
        self.at(1034.53)
