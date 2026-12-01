"""The six stations of Part 3 and how they hang together.

Narration 142.92 to 205.87 s. Each station is a pictogram that draws itself when the narrator names
it. The pictograms then move into the structure of the route, a chain of two if-then steps and two
parts that supply it.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403

NAMES = [("A statement", "about zeros"), ("An auxiliary", "field"), ("A sum over primes", "in classes"), ("One slope", "between two bounds"), ("A chain", "of lifts"), ("The exponent", "one half")]


class Stations(Timed):
    START = 142.92

    def construct(self):
        k = kicker("Predicting Primes · Part 3", MUTED).to_corner(UL, buff=0.5); self.add(k); L = k.get_left()[0]
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.55, 0]), aligned_edge=LEFT)
        title = head("The whole route, in six stations")
        self.do(143.0, FadeIn(title, shift=UP * 0.15), run_time=0.7)
        xs = np.linspace(-5.6, 5.6, 6); y = -0.15
        line = Line(np.array([-6.5, y - 1.2, 0]), np.array([6.5, y - 1.2, 0]), color=AXIS, stroke_width=3)
        self.play(Create(line), run_time=2.7, rate_func=smooth)  # the ends of the line get no label, since the names of the stations come to stand there
        pics = [f(1.25).move_to(np.array([x, y, 0])) for f, x in zip(PICS, xs)]
        stops = [Dot(np.array([x, y - 1.2, 0]), radius=0.09, color=ORANGE_) for x in xs]
        nums = [T(str(i + 1), S_MIN, ORANGE_, SEMIBOLD).next_to(stops[i], DOWN, buff=0.2) for i in range(6)]
        names = [lines(*NAMES[i], size=S_MIN, color=INK, align=ORIGIN, buff=0.09).next_to(nums[i], DOWN, buff=0.14) for i in range(6)]
        # each station draws itself with a small movement of its own
        def intro(i):
            p = pics[i]; base = [FadeIn(stops[i], scale=2.0), FadeIn(nums[i]), FadeIn(names[i], shift=UP * 0.1)]
            if i == 0:
                br = p.parts["bracket"]; br.shift(LEFT * 0.55)
                self.play(FadeIn(p.parts["strip"]), Create(p.parts["line"]), FadeIn(p[3]), *base, run_time=0.45)
                self.play(LaggedStart(*[FadeIn(d, scale=3) for d in p.parts["dots"]], lag_ratio=0.2), FadeIn(br), br.animate.shift(RIGHT * 0.55), run_time=0.8)
            elif i == 1:
                self.play(Create(p.parts["ring"]), FadeIn(p.parts["outer"]), *base, run_time=0.5)
                self.play(Create(p.parts["inner"]), FadeIn(p.parts["core"], scale=2.2), run_time=0.7)
            elif i == 2:
                self.play(FadeIn(p[1]), *base, run_time=0.3)
                self.play(LaggedStart(*[FadeIn(sq, shift=DOWN * 0.5) for col in p.parts["cols"] for sq in col], lag_ratio=0.06), run_time=1.2)
            elif i == 3:
                top, bot = p.parts["top"], p.parts["bot"]; top.shift(UP * 0.22); bot.shift(DOWN * 0.22)
                self.play(FadeIn(p[0]), FadeIn(p.parts["bar"]), FadeIn(top), FadeIn(bot), *base, run_time=0.35)
                self.play(top.animate.shift(DOWN * 0.22), bot.animate.shift(UP * 0.22), run_time=0.5)
            elif i == 4:
                self.play(*base, run_time=0.25)
                self.play(LaggedStart(*[FadeIn(b, shift=LEFT * 0.2) for b in p.parts["boxes"]], lag_ratio=0.25), FadeIn(p[0]), run_time=0.9)
            else:
                dot = p.parts["dot"]; end = dot.get_center().copy(); dot.move_to(p[1].get_start())
                self.play(FadeIn(p[0]), Create(p[1]), Create(p[2]), *base, run_time=0.6)
                self.play(FadeIn(dot), dot.animate.move_to(end), run_time=0.9)
        for i, t in enumerate([148.2, 149.8, 151.4, 153.4, 154.5, 156.0]):
            self.at(t); intro(i)

        # ---- 158.2  how the stations hang together
        title2 = head("How the stations hang together")
        self.do(158.2, FadeOut(title, shift=UP * 0.1), FadeIn(title2, shift=UP * 0.1), run_time=0.7)
        # ---- 162.2  a chain of two if-then steps
        A = RoundedRectangle(width=5.5, height=2.6, corner_radius=0.15, stroke_color=ORANGE_, stroke_width=2.5, fill_color=CARD, fill_opacity=1).move_to(np.array([L, 0.3, 0]), aligned_edge=LEFT)
        B = RoundedRectangle(width=6.6, height=2.6, corner_radius=0.15, stroke_color=ORANGE_, stroke_width=2.5, fill_color=CARD, fill_opacity=1).next_to(A, RIGHT, buff=1.1)
        A.set_z_index(-1); B.set_z_index(-1)
        s1 = DashedVMobject(RoundedRectangle(width=3.2, height=2.0, corner_radius=0.15, color=BLUE_, stroke_width=2.5), num_dashes=48).move_to(np.array([B.get_left()[0] + 1.6, -2.62, 0]))
        s2 = DashedVMobject(RoundedRectangle(width=3.2, height=2.0, corner_radius=0.15, color=PURPLE_, stroke_width=2.5), num_dashes=48).move_to(np.array([B.get_left()[0] + 5.0, -2.62, 0]))
        self.at(162.2)
        self.play(FadeOut(line, *stops, *nums, *names), run_time=0.4)
        slot = {0: A.get_left() + RIGHT * 1.05, 2: B.get_left() + RIGHT * 1.25 + UP * 0.35, 3: B.get_left() + RIGHT * 3.3 + UP * 0.35, 5: B.get_left() + RIGHT * 5.3 + UP * 0.35}
        self.play(FadeIn(A), FadeIn(B), *[pics[i].animate.scale(0.7).move_to(slot[i]) for i in slot],
                  pics[1].animate.scale(0.47).move_to(s1.get_center() + UP * 0.35), pics[4].animate.scale(0.65).move_to(s2.get_center() + UP * 0.35), run_time=1.4)
        self.inside(A, pics[0], what="box of the first step"); self.inside(B, pics[2], pics[3], pics[5], what="box of the second step")
        self.inside(s1, pics[1], what="box of the field"); self.inside(s2, pics[4], what="box of the lattices")
        # every pictogram keeps the number of its station
        away = {0: (0.14, 0.0), 1: (0.27, 0.0), 3: (0.27, -0.12)}  # how far the number stands to the left of and above the corner of its pictogram
        tags = VGroup(*[T(str(i + 1), S_MIN, ORANGE_, SEMIBOLD).move_to(pics[i].get_corner(UL) + LEFT * away.get(i, (0.27, 0.1))[0] + UP * away.get(i, (0.27, 0.1))[1]) for i in range(6)])
        self.play(FadeIn(tags), run_time=0.3)
        ta = T("first step", S_SMALL, ORANGE_, SEMIBOLD).next_to(A, UP, buff=0.2, aligned_edge=LEFT)
        tb = T("second step", S_SMALL, ORANGE_, SEMIBOLD).next_to(B, UP, buff=0.2, aligned_edge=LEFT)
        arr = Arrow(B.get_left(), A.get_right(), color=ORANGE_, stroke_width=6, buff=0.18, max_tip_length_to_length_ratio=0.3)
        self.play(FadeIn(ta), FadeIn(tb), GrowArrow(arr), run_time=0.7)
        # ---- 164.9  two further parts supply what the chain asks for
        a1 = Arrow(s1.get_top(), np.array([s1.get_x(), B.get_bottom()[1], 0]), color=BLUE_, stroke_width=5, buff=0.12); a2 = Arrow(s2.get_top(), np.array([s2.get_x(), B.get_bottom()[1], 0]), color=PURPLE_, stroke_width=5, buff=0.12)
        self.do(164.9, Create(s1), Create(s2), run_time=0.9)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.6)
        # ---- 168.1  the video walks the chain backwards from the goal
        back = lines("The video walks the chain", "backwards, from the goal.", size=S_SMALL, color=SOFT).move_to(np.array([L, -2.3, 0]), aligned_edge=LEFT)
        # the direction of the telling, as an arrow from the goal back under the two steps
        walker = Arrow(A.get_bottom() + DOWN * 0.35 + LEFT * 2.0, B.get_bottom() + DOWN * 0.35 + LEFT * 2.75, color=INK, stroke_width=5, buff=0, max_tip_length_to_length_ratio=0.05)
        self.do(168.1, FadeIn(back), run_time=0.5)
        self.play(GrowArrow(walker), run_time=1.6, rate_func=smooth); self.play(FadeOut(walker), run_time=0.4)
        # ---- 170.8  the first step is the first station, and no zero lies to the right of the line if a ceiling holds
        self.do(170.8, Indicate(A, color=ORANGE_, scale_factor=1.03), run_time=0.9)
        strip = pics[0].parts["strip"]; br = pics[0].parts["bracket"]
        iff = lines("If a ceiling holds,", "no zero lies to the right", "of the line.", size=S_SMALL, color=INK).move_to(A.get_left() + RIGHT * 2.15 + UP * 0.45, aligned_edge=LEFT)
        hatch = Rectangle(width=strip.width / 2, height=strip.height, stroke_width=0, fill_color=GREEN_, fill_opacity=0.35).move_to(strip.get_right(), aligned_edge=RIGHT)
        self.do(173.1, FadeIn(iff[0]), Indicate(br, color=ORANGE_, scale_factor=1.6), run_time=1.0)
        # the line is the line of real part one half, and the ceiling has an exponent just above one half
        re = MathTex(r"\operatorname{Re}s=\tfrac12", font_size=30, color=ORANGE_).next_to(pics[0], DOWN, buff=0.16)
        ce = MathTex(r"\text{a ceiling }x^{\theta},\ \theta>\tfrac12", font_size=28, color=SOFT).next_to(iff, DOWN, buff=0.22, aligned_edge=LEFT)
        mir = lines("Inside the strip the zeros mirror across the line,", "so none lies to the left of it either.", size=S_MIN, color=MUTED).move_to(np.array([L, -1.52, 0]), aligned_edge=LEFT)
        self.play(FadeIn(iff[1]), FadeIn(iff[2]), FadeIn(hatch), FadeIn(re), FadeIn(ce), run_time=0.9); self.inside(A, iff, re, ce, what="box of the first step")
        self.play(FadeIn(mir), run_time=0.5)
        # ---- 176.4  the second step takes three stations
        self.do(176.4, Indicate(B, color=ORANGE_, scale_factor=1.03), run_time=0.9)
        for i, t in zip((2, 3, 5), (178.7, 180.3, 181.2)):
            self.do(t, Indicate(pics[i], color=ORANGE_, scale_factor=1.25), run_time=0.7)
        # ---- 182.2  the ceiling holds if two things are given
        ifb = T("If two things are given, the ceiling holds.", S_SMALL, INK).next_to(B.get_bottom(), UP, buff=0.32)
        self.do(182.2, FadeIn(ifb), run_time=0.8); self.inside(B, ifb, what="box of the second step")
        l1 = lines("an auxiliary field", "with a property", size=S_MIN, color=BLUE_, buff=0.09, align=ORIGIN).move_to(s1.get_center() + DOWN * 0.47)
        l2 = lines("lattices with", "their conditions", size=S_MIN, color=PURPLE_, buff=0.09, align=ORIGIN).move_to(s2.get_center() + DOWN * 0.47)
        self.do(184.3, FadeIn(l1), Indicate(s1, color=BLUE_, scale_factor=1.05), run_time=0.9); self.inside(s1, l1, what="box of the field")
        self.do(187.5, FadeIn(l2), Indicate(s2, color=PURPLE_, scale_factor=1.05), run_time=0.9); self.inside(s2, l2, what="box of the lattices")
        # ---- 191.2  the other two stations belong to the supplies
        self.do(191.2, Indicate(pics[1], color=BLUE_, scale_factor=1.2), Indicate(pics[4], color=PURPLE_, scale_factor=1.2), run_time=1.0)
        w1 = lines("Station 2 tells where", "the field comes from.", size=S_SMALL, color=SOFT).move_to(np.array([L, -1.95, 0]), aligned_edge=LEFT)
        w2 = lines("Station 5 belongs to the part", "that proves the conditions.", size=S_SMALL, color=SOFT).next_to(w1, DOWN, buff=0.35, aligned_edge=LEFT)
        self.do(193.9, FadeOut(back), FadeOut(mir), FadeIn(w1), Flash(pics[1], color=BLUE_, flash_radius=0.8), run_time=0.9)
        self.do(197.2, FadeIn(w2), Flash(pics[4], color=PURPLE_, flash_radius=0.8), run_time=0.9)
        # ---- 201.8  the last scene puts the four parts together, the two steps and the two supplies
        bt2 = T("two supplies", S_SMALL, SOFT, SEMIBOLD).move_to(np.array([(s1.get_x() + s2.get_x()) / 2, (s1.get_top()[1] + B.get_bottom()[1]) / 2, 0]))
        self.do(201.8, FadeOut(title2), run_time=0.4)
        self.do(203.8, pulse(A), pulse(B), Indicate(ta, color=INK), Indicate(tb, color=INK), run_time=0.9)
        self.play(FadeIn(bt2), Indicate(s1, color=BLUE_, scale_factor=1.03), Indicate(s2, color=PURPLE_, scale_factor=1.03), run_time=0.9)
        self.at(205.87)
