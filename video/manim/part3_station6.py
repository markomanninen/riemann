"""Station 6 of Part 3, first scene. The parts of the total error and the division by the number of lifts.

Narration 899.99 to 957.3 s. The four terms of the total error are written as the script gives
them. The picture of the two deciding parts follows the reader's map, with x as one million in
the example.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403
from part3_valley import GREY, Bars  # noqa: E402


def token(w=0.8, h=0.2):
    """The side of the characters, with its wanted and its unwanted part."""
    return VGroup(Rectangle(width=w * 0.62, height=h, stroke_width=0, fill_color=GREEN_, fill_opacity=0.95), Rectangle(width=w * 0.38, height=h, stroke_width=0, fill_color=RED_, fill_opacity=0.95)).arrange(RIGHT, buff=0)


class Station6(Timed):
    START = 899.99

    def construct(self):
        self.header(6); L = self.left; R = config.frame_width / 2 - 0.5; self.free = []
        self.name_station(4, 907.3); self.name_station(1, 928.0); self.name_station(3, 937.0)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        def note(s):
            return T(s, S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        # ---- 900.1  the card of the station
        big = pic_half(2.3).move_to(np.array([L + 2.0, -0.5, 0]))
        st = kicker("Station 6 of 6").move_to(np.array([L + 4.6, 0.0, 0]), aligned_edge=LEFT)
        name = H("The exponent one half", 54).next_to(st, DOWN, buff=0.3, aligned_edge=LEFT)
        dot = big.parts["dot"]; home = dot.get_center().copy(); dot.move_to(big[1].get_start())
        self.do(900.1, FadeIn(big[0]), Create(big[1]), Create(big[2]), FadeIn(st), FadeIn(name, shift=UP * 0.15), run_time=0.8)
        self.play(FadeIn(dot), run_time=0.2); self.play(dot.animate.move_to(home), run_time=0.7)
        # ---- 902.4  here the video turns round and walks forwards to the goal
        self.at(902.2); self.play(FadeOut(big, st, name), run_time=0.3)
        t0 = head("The video turns round")
        row = VGroup(*[f(0.85) for f in PICS]).arrange(RIGHT, buff=1.05).move_to(np.array([0, 0.4, 0]))
        base = Line(row.get_left() + LEFT * 0.2 + DOWN * 1.0, row.get_right() + RIGHT * 0.2 + DOWN * 1.0, color=FAINT, stroke_width=3)
        goal = T("the goal, no zero to the right of the line", S_SMALL, ORANGE_).move_to(np.array([row[0].get_left()[0], -1.05, 0]), aligned_edge=LEFT)
        walk = Arrow(np.array([row[0].get_x(), -1.75, 0]), np.array([row[5].get_x(), -1.75, 0]), color=INK, stroke_width=6, buff=0, max_tip_length_to_length_ratio=0.04)
        back = T("so far, backwards from the goal", S_SMALL, SOFT).move_to(np.array([0, -2.25, 0]))
        fwd = T("from here, forwards to the goal", S_SMALL, ORANGE_).move_to(np.array([0, -2.25, 0]))
        self.play(FadeIn(t0), FadeIn(row), Create(base), FadeIn(goal), GrowArrow(walk), FadeIn(back), run_time=0.7)
        self.do(903.8, Rotate(walk, PI), FadeOut(back), FadeIn(fwd), run_time=1.0)
        walk.set_color(ORANGE_)
        self.play(Indicate(row[0], color=ORANGE_, scale_factor=1.15), run_time=0.7)

        # ---- 906.0  the total error of the station of the slope is a sum of parts, and two of them decide the result
        self.at(905.6); self.play(FadeOut(t0, row, base, goal, walk, fwd), run_time=0.4)
        t1 = head("The total error is a sum of parts")
        fT = MathTex(r"\text{total error}\ \leq\ x^{C\varepsilon}\,\Big[\ ", r"n_T\,a_E", r"\ +\ ", r"n_T\,a_E\,m^{2}/k", r"\ +\ ", r"m\cdot B", r"\ +\ ", r"m\cdot N", r"\ \Big]", font_size=34, color=INK).move_to(np.array([L, 1.35, 0]), aligned_edge=LEFT)
        self.play(FadeIn(t1), run_time=0.3)
        self.do(906.0, Write(fT), run_time=1.6)
        self.do(909.6, fT[1].animate.set_color(BLUE_), fT[5].animate.set_color(GREEN_), fT[3].animate.set_color(GREY), fT[7].animate.set_color(GREY), run_time=0.8)
        self.play(Indicate(fT[1], color=BLUE_, scale_factor=1.2), Indicate(fT[5], color=GREEN_, scale_factor=1.2), run_time=0.9)
        # ---- 912.4  one part carries no factor m, the other is m times an allowance, and the allowance is itself a multiple of m
        bc = np.array([L + 1.5, -1.2, 0])
        blue = Rectangle(width=2.4, height=1.6, stroke_width=0, fill_color=BLUE_, fill_opacity=0.95).move_to(bc)
        bt = T("no factor m", S_SMALL, BLUE_).next_to(blue, UP, buff=0.25)
        self.free.append(blue)
        self.do(912.4, ReplacementTransform(fT[1].copy(), blue), FadeIn(bt), run_time=0.9)
        m = ValueTracker(2); cs = 0.3; go = np.array([L + 6.6, -2.3, 0])
        def cells():
            n = int(round(m.get_value()))
            return VGroup(*[Square(cs - 0.04, stroke_width=0, fill_color=GREEN_, fill_opacity=0.95).move_to(go + np.array([cs * (j + 0.5), cs * (i + 0.5), 0])) for i in range(n) for j in range(n)])
        grid = always_redraw(cells)
        rowl = always_redraw(lambda: BraceBetweenPoints(go + LEFT * 0.08, go + LEFT * 0.08 + UP * cs * round(m.get_value()), direction=LEFT, color=SOFT))
        coll = always_redraw(lambda: BraceBetweenPoints(go + UP * (cs * round(m.get_value()) + 0.08), go + UP * (cs * round(m.get_value()) + 0.08) + RIGHT * cs * round(m.get_value()), direction=UP, color=SOFT))
        rt = lines("m lifts,", "one allowance each", size=S_MIN, color=SOFT, align=RIGHT).move_to(np.array([go[0] - 0.7, go[1] + 0.45, 0]), aligned_edge=RIGHT)
        ct = always_redraw(lambda: T("an allowance, a multiple of m", S_MIN, SOFT).move_to(np.array([go[0], go[1] + cs * round(m.get_value()) + 0.9, 0]), aligned_edge=LEFT))
        self.do(914.3, ReplacementTransform(fT[5].copy(), grid), run_time=0.8)
        self.add(grid); self.play(FadeIn(rowl), FadeIn(rt), run_time=0.5)
        self.do(920.1, FadeIn(coll), FadeIn(ct), run_time=0.5)
        sx0, sx1, sy = 2.7, 5.8, -2.3
        track = Line(np.array([sx0, sy, 0]), np.array([sx1, sy, 0]), color=AXIS, stroke_width=4)
        knob = always_redraw(lambda: Circle(radius=0.14, stroke_width=0, fill_color=PURPLE_, fill_opacity=1).move_to(np.array([sx0 + (m.get_value() - 2) / 5 * (sx1 - sx0), sy, 0])))
        ml = T("the number of lifts m", S_MIN, PURPLE_).move_to(np.array([sx0, sy + 0.38, 0]), aligned_edge=LEFT)
        mn = Integer(2, font_size=30, color=PURPLE_); mn.add_updater(lambda d: d.set_value(round(m.get_value())).move_to(np.array([sx1 + 0.4, sy, 0]))); mn.update()
        self.play(Create(track), FadeIn(knob), FadeIn(ml), FadeIn(mn), run_time=0.5)
        self.play(m.animate.set_value(7), run_time=2.0, rate_func=linear)
        # ---- 923.5  according to the reader's map, in suitable units the first part is about x and the second about m times m
        rm = VGroup(kicker("According to the reader's map"), T("in suitable units", S_MIN, MUTED)).arrange(RIGHT, buff=0.3).move_to(np.array([L, 0.55, 0]), aligned_edge=LEFT)
        bx = MathTex(r"\approx\ x", font_size=40, color=BLUE_).next_to(blue, DOWN, buff=0.3)
        gx = MathTex(r"\approx\ m\cdot m", font_size=40, color=GREEN_).move_to(np.array([2.7, -1.1, 0]), aligned_edge=LEFT)
        xn = T("x is the number up to which the primes run", S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        self.do(923.5, FadeIn(rm), run_time=0.5)
        self.do(925.6, FadeIn(bx, shift=UP * 0.1), Indicate(blue, color=INK, scale_factor=1.04), run_time=0.8)
        self.do(927.6, FadeIn(xn), run_time=0.4)
        self.do(930.3, FadeIn(gx, shift=UP * 0.1), m.animate.set_value(4), run_time=1.0)
        self.play(m.animate.set_value(5), run_time=0.5)

        # ---- 932.8  the bound so far is for m copies of the side of the characters
        mn.clear_updaters()
        grid0 = cells(); self.remove(grid, rowl, coll, ct, knob); self.add(grid0)
        self.at(932.4); self.play(FadeOut(t1, fT, bt, rt, track, ml, mn, rm, xn), run_time=0.4)
        t2 = head("The bound for one copy")
        toks = VGroup(*[token(0.9, 0.24).move_to(np.array([L + 0.75 + 1.1 * k, 1.35, 0])) for k in range(5)])
        tb = BraceBetweenPoints(toks.get_corner(DL) + DOWN * 0.08, toks.get_corner(DR) + DOWN * 0.08, direction=DOWN, color=SOFT)
        tt = T("m copies of the side of the characters, from station 3", S_SMALL, SOFT).next_to(tb, DOWN, buff=0.15).align_to(toks, LEFT)
        self.free += [p for t_ in toks for p in t_]
        self.play(FadeIn(t2), LaggedStart(*[FadeIn(t_, shift=DOWN * 0.15) for t_ in toks], lag_ratio=0.15), run_time=0.9)
        self.play(GrowFromCenter(tb), FadeIn(tt), run_time=0.6)
        # ---- 936.3  the proof divides the error by a multiple of m, and that gives the bound for one copy
        cuts = VGroup(*[Line(np.array([blue.get_left()[0] + 2.4 * j / 5, blue.get_bottom()[1], 0]), np.array([blue.get_left()[0] + 2.4 * j / 5, blue.get_top()[1], 0]), color=BG, stroke_width=4) for j in range(1, 5)])
        veil = Rectangle(width=2.4 * 4 / 5, height=1.6, stroke_width=0, fill_color=BG, fill_opacity=0.75).move_to(np.array([blue.get_left()[0] + 2.4 / 5 + 2.4 * 2 / 5, bc[1], 0]))
        gveil = Rectangle(width=cs * 5, height=cs * 4, stroke_width=0, fill_color=BG, fill_opacity=0.75).move_to(go + np.array([cs * 2.5, cs * 3, 0]))
        self.free += [veil, gveil] + list(cuts)
        self.do(936.3, LaggedStart(*[Create(c_) for c_ in cuts], lag_ratio=0.2), run_time=1.0)
        bx2 = MathTex(r"\approx\ x/m", font_size=40, color=BLUE_).move_to(bx); gx2 = MathTex(r"\approx\ m", font_size=40, color=GREEN_).move_to(gx, aligned_edge=LEFT)
        self.play(FadeIn(veil), FadeIn(gveil), Transform(bx, bx2), Transform(gx, gx2), run_time=0.9)
        one = T("one copy", S_SMALL, INK).next_to(toks[0], DOWN, buff=0.3, aligned_edge=LEFT)
        self.do(940.0, *[light(t_, 1.0, 0.25) for t_ in toks[1:]], FadeOut(tb), FadeOut(tt), Indicate(toks[0], color=INK, scale_factor=1.25), run_time=0.9)
        self.play(FadeIn(one), run_time=0.4)
        # ---- 943.3  according to the reader's map, the first part is then about x divided by m and the second is about m
        B = Bars(L)
        self.at(942.9); self.play(FadeOut(blue, cuts, veil, grid0, gveil, bx, gx, toks, one), run_time=0.4)
        rm2 = kicker("According to the reader's map").move_to(np.array([1.2, 1.3, 0]), aligned_edge=LEFT)
        self.free += B.shapes()
        self.play(FadeIn(rm2), Create(B.axis), FadeIn(B.ticks), Create(B.track), FadeIn(B.knob), FadeIn(B.sl), run_time=0.6)
        ex = MathTex(r"x = 1{,}000{,}000", font_size=34, color=INK).move_to(np.array([1.2, 0.75, 0]), aligned_edge=LEFT)
        mt = MathTex(r"m\ =", font_size=34, color=PURPLE_).move_to(np.array([4.2, 0.75, 0]), aligned_edge=LEFT)
        mv = Integer(10, font_size=34, color=PURPLE_, group_with_commas=True, edge_to_fix=LEFT)
        mv.add_updater(lambda d: d.set_value(round(10 ** B.t.get_value())).next_to(mt, RIGHT, buff=0.2)); mv.update()
        self.do(944.9, FadeIn(B.blue), FadeIn(B.bn), FadeIn(B.bl), FadeIn(ex), FadeIn(mt), FadeIn(mv), run_time=0.7)
        self.do(947.6, FadeIn(B.green), FadeIn(B.gn), FadeIn(B.gl), run_time=0.6)
        exn = note("An example with x as one million. The heights are on a logarithmic scale.")
        self.play(FadeIn(exn), run_time=0.3)
        # ---- 949.7  more lifts thin out the first part and thicken the second
        self.do(949.7, B.t.animate.set_value(3), run_time=1.3)
        self.play(B.t.animate.set_value(5), run_time=1.3)
        # ---- 953.0  the remaining parts of the error stay at about the square root of x or below, whatever m is
        rest = MathTex(r"\text{the remaining parts}\ \lesssim\ \sqrt{x}\ =\ 1{,}000", font_size=30, color=GREY).move_to(np.array([1.2, 0.15, 0]), aligned_edge=LEFT)
        self.do(953.0, LaggedStart(*[GrowFromEdge(g_, DOWN) for g_ in B.grey], lag_ratio=0.3), FadeIn(B.greyl), FadeIn(rest), run_time=1.0)
        self.do(954.6, B.t.animate.set_value(1), run_time=2.2)
        self.at(957.3)
