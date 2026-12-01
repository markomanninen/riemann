"""How the stations fit together, the last scene before the close of Part 3.

Narration 1034.53 to 1228.05 s. The four parts and their stations are those of row 1.5 of the list
of claims. The counts of declarations are those that the narrator says, as cone.py gave them on
24 November 2026. The parts use 108, 546, 3,488 and 51,775 declarations, which add up to 55,917, and
together they use 54,874, since 1,043 serve more than one part. The five theorems use 800,344, so
745,470 declarations lie outside the four parts. The formal text and the graph of its declarations
are still being changed, so a stamp on the picture gives the day of the counts. The list of claims
in the riemann-hypothesis repository carries the counts of a later day.

The scene opens over the landscape of the formal text seen from above. The camera flies to the
file that holds the one line at the goal of the route, and the files that this file rests on turn
orange.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403
from part3_levels import LIGHT_TEAL  # noqa: E402

COUNTS = [108, 546, 3488, 51775]; ALL = 54874; USED = 800344
assert sum(COUNTS) - ALL == 1043 and USED - ALL == 745470
PART = [ORANGE_, BLUE_, GREEN_, TEAL_]
DIM = "#3B345A"


def token(w=0.8, h=0.2):
    return VGroup(Rectangle(width=w * 0.62, height=h, stroke_width=0, fill_color=GREEN_, fill_opacity=0.95), Rectangle(width=w * 0.38, height=h, stroke_width=0, fill_color=RED_, fill_opacity=0.95)).arrange(RIGHT, buff=0)


class Together(Timed):
    START = 1034.53

    def construct(self):
        k = kicker("How the stations fit together", MUTED).to_corner(UL, buff=0.5); self.left = L = k.get_left()[0]
        rm = route_map(0, 6).to_corner(UR, buff=0.5); self.route = rm; self.add(k, rm); self.free = []
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        def box(cx, cy, w, h, color):
            return RoundedRectangle(width=w, height=h, corner_radius=0.15, color=color, stroke_width=2.5, fill_color=CARD, fill_opacity=1).move_to(np.array([cx, cy, 0]))
        def up(a, b, color=SOFT, sw=4):
            return Arrow(np.array(a), np.array(b), color=color, stroke_width=sw, buff=0, max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=20)
        def pic(i, s, at):
            return PICS[i - 1](s).move_to(np.array(at))
        def count(n, at):
            return T(f"{n:,}", S_SMALL, INK, SEMIBOLD).move_to(np.array(at), aligned_edge=RIGHT)
        # ---- 1034.6  at the goal of the route the formal text has one single line of text, and it joins four parts
        t0 = head("The map of the proof")
        rng = np.random.default_rng(2)
        one = VGroup(*[RoundedRectangle(width=w_, height=0.26, corner_radius=0.06, stroke_width=0, fill_color=SOFT, fill_opacity=o_) for w_, o_ in zip(rng.uniform(0.3, 1.1, 11), rng.uniform(0.35, 0.9, 11))]).arrange(RIGHT, buff=0.12).move_to(np.array([0, 0.1, 0]))
        ol = T("one line of the formal text, at the goal of the route", S_SMALL, SOFT).next_to(one, UP, buff=0.3)
        land = Footage(self, "top", start=1034.6)
        bn = T("Behind it lies the formal text, seen from above. Orange marks the files that the file of this line rests on.", S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        self.bring_to_back(land)
        self.do(1034.6, FadeIn(t0), land.lit(0.45), run_time=0.5)
        self.do(1036.0, LaggedStart(*[FadeIn(o, shift=RIGHT * 0.15) for o in one], lag_ratio=0.08), FadeIn(ol), FadeIn(bn), run_time=1.6)
        B1, B2 = box(-4.2, 0.625, 4.3, 2.45, PART[0]), box(2.75, 0.625, 6.2, 2.45, PART[1])
        B3, B4 = box(1.2, -1.75, 2.95, 1.5, PART[2]), box(4.35, -1.75, 2.95, 1.5, PART[3])
        boxes = [B1, B2, B3, B4]
        groups = [VGroup(*one[0:3]), VGroup(*one[3:6]), VGroup(*one[6:8]), VGroup(*one[8:11])]
        self.do(1038.9, FadeOut(ol), FadeOut(bn), land.lit(0.0), *[ReplacementTransform(g, b_) for g, b_ in zip(groups, boxes)], run_time=1.6)
        self.remove(land, land.gain)
        # ---- 1042.1  two of the four parts form the chain of two if-then steps
        a21 = up([-0.35, 0.625, 0], [-2.05, 0.625, 0], ORANGE_, 5)
        cl = T("a chain of two if-then steps", S_SMALL, SOFT).move_to(np.array([L, -0.95, 0]), aligned_edge=LEFT)
        self.do(1042.1, pulse(B1), pulse(B2), FadeIn(cl), run_time=1.0)
        self.play(GrowArrow(a21), run_time=0.7)
        # ---- 1046.1  the first is the step of the first station
        x1 = -6.35 + 0.3
        p1 = pic(1, 0.32, [x1 + 0.3, 1.42, 0]); n1 = T("the first step", S_SMALL, PART[0]).move_to(np.array([x1 + 0.8, 1.42, 0]), aligned_edge=LEFT)
        s1 = lines("if the ceiling holds on windows,", "no zero lies to the right of the line", size=S_MIN, color=INK, buff=0.14).move_to(np.array([x1, 0.45, 0]), aligned_edge=LEFT)
        al = T("the ceiling", S_MIN, ORANGE_).move_to(np.array([-1.2, 1.05, 0]))
        self.do(1046.1, FadeIn(p1), FadeIn(n1), run_time=0.6)
        self.do(1047.6, FadeIn(s1[0]), FadeIn(al), run_time=0.6)
        self.do(1050.8, FadeIn(s1[1]), run_time=0.6)
        # ---- 1052.9  this part uses 108 declarations
        c1 = count(COUNTS[0], [-2.05 - 0.3, 1.42, 0])
        top = ValueTracker(COUNTS[0]); amt = [ValueTracker(0) for _ in range(4)]
        bx0 = L + 2.2; by = [-1.6, -2.08, -2.56, -3.04]; blen = 1.6
        names = ["the first step", "the main inequality", "the auxiliary field", "the lattices"]
        def bar(i):
            w_ = max(0.02, blen * amt[i].get_value() / top.get_value())
            return Rectangle(width=w_, height=0.3, stroke_width=0, fill_color=PART[i], fill_opacity=0.95).move_to(np.array([bx0 + w_ / 2, by[i], 0]))
        bars = [always_redraw(lambda i=i: bar(i)) for i in range(4)]
        nums = []
        for i in range(4):
            n_ = Integer(0, font_size=26, color=INK, group_with_commas=True, edge_to_fix=LEFT)
            n_.add_updater(lambda d, i=i: d.set_value(round(amt[i].get_value())).move_to(np.array([bx0 + max(0.02, blen * amt[i].get_value() / top.get_value()) + 0.18, by[i], 0]), aligned_edge=LEFT))
            nums.append(n_)
        bl = [T(nm, S_MIN, PART[i]).move_to(np.array([bx0 - 0.2, by[i], 0]), aligned_edge=RIGHT) for i, nm in enumerate(names)]
        ct = T("declarations that each part uses", S_MIN, MUTED).move_to(np.array([L, -1.02, 0]), aligned_edge=LEFT)
        day = stamp().move_to(np.array([config.frame_width / 2 - 0.5, 2.35, 0]), aligned_edge=RIGHT)  # the day of every count of this scene
        self.free += bars
        self.do(1052.9, FadeOut(cl), FadeIn(ct), FadeIn(c1), FadeIn(bl[0]), FadeIn(bars[0]), FadeIn(nums[0]), FadeIn(day, shift=DOWN * 0.15), run_time=0.5)
        self.play(amt[0].animate.set_value(COUNTS[0]), run_time=1.0)
        # ---- 1058.4  the second is a step that this video calls the main inequality
        x2 = -0.35 + 0.3
        n2 = T("the main inequality", S_SMALL, PART[1]).move_to(np.array([x2, 1.42, 0]), aligned_edge=LEFT)
        self.do(1058.4, FadeIn(n2), pulse(B2), run_time=0.8)
        # ---- 1062.2  if the lattices of the route and the auxiliary field meet two requirements, the ceiling holds
        def tag(y, text, color):
            r_ = RoundedRectangle(width=5.6, height=0.54, corner_radius=0.1, color=color, stroke_width=2).move_to(np.array([2.75, y, 0]))
            return VGroup(r_, T(text, S_MIN, INK).move_to(np.array([2.75 - 2.6, y, 0]), aligned_edge=LEFT))
        two = T("if two requirements are met, the ceiling holds", S_MIN, SOFT).move_to(np.array([2.75 - 2.8, 0.98, 0]), aligned_edge=LEFT)
        ta = tag(0.45, "on the lattices, with the eleven conditions in it", TEAL_)
        tb = tag(-0.17, "on the characters, with square-root size in it", GREEN_)
        for t_ in (ta, tb):
            assert t_[1].width <= 5.6 - 0.4, t_[1].width
        self.do(1062.2, FadeIn(two), run_time=0.6)
        self.play(Create(ta[0]), Create(tb[0]), run_time=0.8)
        self.do(1065.6, Indicate(a21, color=ORANGE_, scale_factor=1.1), Indicate(al, color=ORANGE_, scale_factor=1.2), run_time=0.9)
        self.do(1067.9, FadeIn(ta[1]), run_time=0.6)
        self.do(1071.5, FadeIn(tb[1]), run_time=0.6)
        # ---- 1079.1  the stations of the primes in classes, of the slope and of the exponent told how this goes, and the part uses 546 declarations
        px = {3: 2.95, 4: 3.6, 6: 4.25}
        p2 = {i: pic(i, 0.3 if i != 4 else 0.25, [px[i], 1.45, 0]) for i in (3, 4, 6)}
        self.do(1079.1, FadeIn(p2[3], scale=1.5), run_time=0.5); self.do(1080.4, FadeIn(p2[4], scale=1.5), run_time=0.5); self.do(1081.5, FadeIn(p2[6], scale=1.5), run_time=0.5)
        c2 = count(COUNTS[1], [5.85 - 0.3, 1.42, 0])
        self.do(1083.4, FadeIn(c2), FadeIn(bl[1]), FadeIn(bars[1]), FadeIn(nums[1]), run_time=0.4)
        self.play(amt[1].animate.set_value(COUNTS[1]), top.animate.set_value(COUNTS[1]), pulse(day[0], 5), run_time=1.4)

        # ---- 1087.1  inside the main inequality the proof runs forwards, in another order than this video told it
        chart = VGroup(ct, *bl[:2], *nums[:2])
        self.at(1086.7); self.play(FadeOut(chart), *[FadeOut(b_) for b_ in bars[:2]], run_time=0.4)
        it = T("inside the main inequality, in the order of the proof", S_SMALL, PART[1]).move_to(np.array([L, -0.95, 0]), aligned_edge=LEFT)
        cx = [L + 1.0, L + 3.0, L + 5.0]; order = [4, 3, 6]
        ip = [pic(i, 0.62 if i != 4 else 0.52, [x, -1.7, 0]) for i, x in zip(order, cx)]
        ia = [up([cx[j] + 0.6, -1.7, 0], [cx[j + 1] - 0.6, -1.7, 0], SOFT, 4) for j in range(2)]
        self.do(1087.1, FadeIn(it), *[TransformFromCopy(p2[i], q) for i, q in zip(order, ip)], run_time=1.2)
        self.do(1089.6, GrowArrow(ia[0]), GrowArrow(ia[1]), run_time=0.8)
        def cap(x, a, b):
            return lines(a, b, size=S_MIN, color=SOFT, align=ORIGIN, buff=0.1).move_to(np.array([x, -3.17, 0]))
        # ---- 1092.4  at the station of the slope the conditions squeeze the slope and bound the m weighted sums over primes
        o4 = VGroup(Rectangle(width=0.8, height=0.45, stroke_width=0, fill_color=BLUE_, fill_opacity=0.95), Line(LEFT * 0.55, RIGHT * 0.55, color=ORANGE_, stroke_width=5).shift(UP * 0.34)).move_to(np.array([cx[0], -2.5, 0]))
        k4 = cap(cx[0], "a bound for", "the m sums")
        topb, botb = ip[0].parts["top"], ip[0].parts["bot"]
        self.do(1092.4, topb.animate.shift(DOWN * 0.22), botb.animate.shift(UP * 0.22), run_time=0.7)
        self.play(topb.animate.shift(UP * 0.22), botb.animate.shift(DOWN * 0.22), FadeIn(o4, shift=UP * 0.1), FadeIn(k4), run_time=0.8)
        # ---- 1098.2  at the station of the primes in classes the identity turns that into a bound for m copies of the side of the characters
        o3 = VGroup(VGroup(*[token(0.34, 0.16) for _ in range(4)]).arrange(RIGHT, buff=0.06), Line(LEFT * 0.85, RIGHT * 0.85, color=ORANGE_, stroke_width=5).shift(UP * 0.28)).move_to(np.array([cx[1], -2.5, 0]))
        k3 = cap(cx[1], "a bound for", "m copies")
        self.do(1098.2, Indicate(ip[1], color=INK, scale_factor=1.15), run_time=0.8)
        self.play(FadeIn(o3, shift=UP * 0.1), FadeIn(k3), run_time=0.7)
        # ---- 1104.3  at the station of the exponent the division by m gives the exponent one half for one copy
        o6 = VGroup(token(0.6, 0.2), Line(LEFT * 0.5, RIGHT * 0.5, color=ORANGE_, stroke_width=5).shift(UP * 0.3)).move_to(np.array([cx[2], -2.5, 0]))
        k6 = cap(cx[2], "one copy,", "exponent one half")
        d6 = ip[2].parts["dot"]
        self.do(1104.3, Indicate(ip[2], color=INK, scale_factor=1.15), run_time=0.8)
        self.do(1105.9, FadeIn(o6, shift=UP * 0.1), FadeIn(k6), Flash(d6, color=ORANGE_, flash_radius=0.25), run_time=0.8)
        # ---- 1109.8  and the bound for the unwanted characters leaves the ceiling for the wanted ones
        self.do(1109.8, o6[0][1].animate.set_opacity(0.25), Indicate(o6[1], color=ORANGE_, scale_factor=1.2), run_time=0.9)
        self.play(Indicate(a21, color=ORANGE_, scale_factor=1.1), Indicate(al, color=ORANGE_, scale_factor=1.2), run_time=0.8)

        # ---- 1113.2  the other two parts supply what the main inequality asks for
        inside = VGroup(it, *ip, *ia, o4, k4, o3, k3, o6, k6)
        self.at(1112.8); self.play(FadeOut(inside), run_time=0.4)
        u3, u4 = up([1.2, -1.0, 0], [1.2, -0.6, 0], PART[2]), up([4.35, -1.0, 0], [4.35, -0.6, 0], PART[3])
        self.play(FadeIn(chart), *[FadeIn(b_) for b_ in bars[:2]], run_time=0.4)
        self.do(1113.4, GrowArrow(u3), GrowArrow(u4), pulse(B3), pulse(B4), run_time=1.0)
        # ---- 1116.6  one proves that the auxiliary field exists, with its two primes and with the square-root size of the unwanted characters
        x3 = -0.275 + 0.3
        p3 = pic(2, 0.3, [x3 + 0.25, -1.36, 0])
        s3 = lines("the auxiliary field,", "with square-root size", size=S_MIN, color=INK, buff=0.12).move_to(np.array([x3, -2.02, 0]), aligned_edge=LEFT)
        self.do(1116.6, FadeIn(p3), FadeIn(s3[0]), run_time=0.6)
        self.do(1119.3, FadeIn(s3[1]), Indicate(tb, color=GREEN_, scale_factor=1.02), run_time=0.8)
        # ---- 1123.3  the count of the primes at the station of the auxiliary field belongs to it, and it uses 3,488 declarations
        self.do(1123.3, Indicate(p3, color=INK, scale_factor=1.3), run_time=0.8)
        c3 = count(COUNTS[2], [2.675 - 0.3, -1.36, 0])
        self.do(1126.4, FadeIn(c3), FadeIn(bl[2]), FadeIn(bars[2]), FadeIn(nums[2]), run_time=0.4)
        self.play(amt[2].animate.set_value(COUNTS[2]), top.animate.set_value(COUNTS[2]), pulse(day[0], 5), run_time=1.4)
        # ---- 1129.8  the other proves that the lattices of the route exist and satisfy their conditions
        x4 = 2.875 + 0.3
        p4 = pic(5, 0.32, [x4 + 0.35, -1.36, 0])
        s4 = lines("the lattices,", "with their conditions", size=S_MIN, color=INK, buff=0.12).move_to(np.array([x4, -2.02, 0]), aligned_edge=LEFT)
        self.do(1129.8, FadeIn(p4), FadeIn(s4[0]), run_time=0.6)
        self.do(1132.4, FadeIn(s4[1]), Indicate(ta, color=TEAL_, scale_factor=1.02), run_time=0.8)
        # ---- 1134.0  the bound for one lift belongs to it, and so does the end of the station of the slope
        self.do(1134.0, Indicate(p4, color=INK, scale_factor=1.3), Indicate(self.route[0][4], color=PURPLE_, scale_factor=1.3), run_time=0.9)
        self.do(1137.6, Indicate(self.route[0][3], color=TEAL_, scale_factor=1.3), run_time=0.9)
        # ---- 1143.0  the number m comes with these lattices, and this part uses 51,775 declarations
        c4 = count(COUNTS[3], [5.825 - 0.3, -1.36, 0])
        self.do(1145.2, FadeIn(c4), FadeIn(bl[3]), FadeIn(bars[3]), FadeIn(nums[3]), run_time=0.4)
        self.play(amt[3].animate.set_value(COUNTS[3]), top.animate.set_value(COUNTS[3]), pulse(day[0], 5), run_time=1.8)

        # ---- 1149.1  the four parts together use about 55,000 of the 800,344 declarations that the five theorems use
        for n_ in nums:
            n_.clear_updaters()
        chart = VGroup(ct, *bl, *nums)
        self.at(1148.7); self.play(FadeOut(chart), *[FadeOut(b_) for b_ in bars], run_time=0.4)
        pitch = 0.11; gx, gy = L + 0.05, -1.2
        cells = VGroup(*[Square(0.085, stroke_width=0, fill_color="#333C48", fill_opacity=1).move_to(np.array([gx + pitch * (j + 0.5), gy - pitch * (i + 0.5), 0])) for i in range(16) for j in range(50)])
        ft = T(f"{USED:,} declarations, a square for a thousand", S_MIN, MUTED).move_to(np.array([L, -0.92, 0]), aligned_edge=LEFT)
        self.free += list(cells)
        self.play(FadeIn(ft), FadeIn(cells), run_time=0.6)
        share = [PART[1]] * 1 + [PART[2]] * 3 + [PART[3]] * 51; assert len(share) == round(ALL / 1000) == 55 and len(cells) == round(USED / 1000)
        rt = T("the four parts, about 55,000", S_SMALL, INK).move_to(np.array([L, gy - 16 * pitch - 0.3, 0]), aligned_edge=LEFT)
        self.do(1150.6, LaggedStart(*[c_.animate.set_fill(col, 1) for c_, col in zip(cells, share)], lag_ratio=0.04), run_time=2.0)
        self.do(1152.9, FadeIn(rt), pulse(day[0], 5), run_time=0.6)
        self.do(1155.6, *[Indicate(c_, color=INK, scale_factor=1.08) for c_ in (c1, c2, c3, c4)], run_time=1.0)
        # ---- 1159.7  single steps took statements as given along the way, and the four parts supply those among themselves
        def socket(x, inner):
            r_ = RoundedRectangle(width=0.62, height=0.5, corner_radius=0.08, color=PURPLE_, stroke_width=2.5, fill_color=BG, fill_opacity=1)
            return VGroup(r_, inner.move_to(r_)).move_to(np.array([x, -0.6, 0]))
        g1 = socket(2.3, VGroup(*[Line(LEFT * 0.17, RIGHT * 0.17, color=PURPLE_, stroke_width=2.5).shift(UP * (0.12 - 0.08 * r_)) for r_ in range(4)]))
        g2 = socket(3.25, VGroup(Line(LEFT * 0.2, RIGHT * 0.2, color=PURPLE_, stroke_width=2.5), Rectangle(width=0.14, height=0.26, stroke_width=0, fill_color=PURPLE_, fill_opacity=0.8)))
        self.free += [g1[0], g2[0]]
        self.do(1159.7, FadeIn(g1, scale=1.6), run_time=0.6)
        self.do(1163.2, FadeIn(g2, scale=1.6), run_time=0.6)
        self.do(1165.2, g1[0].animate.set_fill(DIM, 1), g2[0].animate.set_fill(DIM, 1), Indicate(u3, color=INK, scale_factor=1.3), Indicate(u4, color=INK, scale_factor=1.3), run_time=1.0)
        # ---- 1168.8  the four parts together take three statements as given, the three premises of the route
        def prem(n, x):
            r_ = RoundedRectangle(width=1.45, height=0.56, corner_radius=0.12, color=PURPLE_, stroke_width=2.5).move_to(np.array([x, -3.18, 0]))
            return VGroup(r_, T(f"premise {n}", S_MIN, PURPLE_).move_to(r_))
        P1, P2, P3 = prem(1, 3.55), prem(2, 1.2), prem(3, 5.1)
        f1, f2, f3 = up([3.6, -2.9, 0], [3.6, -2.5, 0], PURPLE_, 3), up([1.2, -2.9, 0], [1.2, -2.5, 0], PURPLE_, 3), up([5.1, -2.9, 0], [5.1, -2.5, 0], PURPLE_, 3)
        self.do(1168.8, LaggedStart(FadeIn(P1, shift=UP * 0.15), FadeIn(P2, shift=UP * 0.15), FadeIn(P3, shift=UP * 0.15), lag_ratio=0.3), run_time=1.4)
        self.do(1173.2, GrowArrow(f1), GrowArrow(f2), GrowArrow(f3), run_time=0.8)
        # ---- 1177.2  the other 745,000 or so declarations prove the three premises
        rest = cells[len(share):]
        ot = T("the other 745,000 or so prove the premises", S_SMALL, PURPLE_).move_to(rt, aligned_edge=LEFT)
        self.do(1177.2, FadeOut(rt), FadeIn(ot), LaggedStart(*[c_.animate.set_fill(DIM, 1) for c_ in rest], lag_ratio=0.002), run_time=2.2)
        self.do(1180.4, *[Indicate(p_, color=PURPLE_, scale_factor=1.12) for p_ in (P1, P2, P3)], run_time=1.0)

        # ---- 1184.4  the three premises carry names from advanced mathematics
        self.at(1183.9); self.play(FadeOut(ft, cells, ot, day), run_time=0.4)
        nt = T("the three premises, by name", S_SMALL, PURPLE_).move_to(np.array([L, -0.9, 0]), aligned_edge=LEFT)
        def named(n, y, a, b):
            c_ = VGroup(RoundedRectangle(width=0.46, height=0.46, corner_radius=0.08, stroke_width=0, fill_color=PURPLE_, fill_opacity=0.9), T(str(n), S_MIN, BG, SEMIBOLD)).move_to(np.array([L + 0.23, y, 0]))
            return VGroup(c_, lines(a, b, size=S_MIN, color=INK, buff=0.12).move_to(np.array([L + 0.7, y, 0]), aligned_edge=LEFT))
        N1 = named(1, -1.5, "a parametrisation of the cuspidal characters", "of general linear groups over prime fields")
        N2 = named(2, -2.28, "a bound on lengths of Galois cohomology groups,", "which comes from Galois representations")
        N3 = named(3, -3.06, "a long list of statements about the objects of", "the route, one says that the chains of lifts exist")
        for n_ in (N1, N2, N3):
            assert n_.get_right()[0] < -0.5, n_.get_right()[0]
        self.play(FadeIn(nt), run_time=0.4)
        self.do(1188.6, FadeIn(N1, shift=RIGHT * 0.15), Indicate(P1, color=PURPLE_, scale_factor=1.12), run_time=0.9)
        self.do(1194.0, FadeIn(N2, shift=RIGHT * 0.15), Indicate(P2, color=PURPLE_, scale_factor=1.12), run_time=0.9)
        self.do(1199.8, FadeIn(N3, shift=RIGHT * 0.15), Indicate(P3, color=PURPLE_, scale_factor=1.12), run_time=0.9)
        self.do(1203.4, Indicate(self.route[0][4], color=PURPLE_, scale_factor=1.35), Indicate(N3[1][1], color=PURPLE_, scale_factor=1.03), run_time=1.0)
        # ---- 1207.3  the part that supplies the field takes the second premise, the part that supplies the lattices takes the first and the third
        self.do(1207.3, Indicate(f2, color=INK, scale_factor=1.3), pulse(B3), Indicate(N2[0], color=INK, scale_factor=1.2), run_time=1.0)
        self.do(1209.8, Indicate(f1, color=INK, scale_factor=1.3), Indicate(f3, color=INK, scale_factor=1.3), pulse(B4), Indicate(N1[0], color=INK, scale_factor=1.2), Indicate(N3[0], color=INK, scale_factor=1.2), run_time=1.0)
        # ---- 1213.8  it starts from the long list, and the eleven conditions of the station of the slope are among the things it proves
        spark = Dot(P3.get_center(), radius=0.1, color=INK); self.free.append(spark)
        path = VMobject().set_points_as_corners([P3.get_center(), np.array([5.1, -1.75, 0]), np.array([4.35, -0.85, 0]), ta[0].get_center()])
        self.do(1213.8, FadeIn(spark), run_time=0.2)
        self.play(MoveAlongPath(spark, path), run_time=2.0)
        self.play(FadeOut(spark), Indicate(ta, color=TEAL_, scale_factor=1.03), run_time=0.8)

        # ---- 1219.6  the next videos of the series go deeper, one station at a time in the order of the route
        self.at(1219.2); self.play(FadeOut(nt, N1, N2, N3), run_time=0.4)
        xt = T("the next videos, one station at a time", S_SMALL, SOFT).move_to(np.array([L, -0.95, 0]), aligned_edge=LEFT)
        row = VGroup(*[f(0.42) for f in PICS]).arrange(RIGHT, buff=0.38).move_to(np.array([L + 0.15, -1.85, 0]), aligned_edge=LEFT)
        parts = VGroup(*[T(f"Part {4 + i}", S_MIN, MUTED).move_to(np.array([row[i].get_x(), -2.55, 0])) for i in range(6)])
        for r_ in row:
            set_alpha(r_, 0.3)
        self.play(FadeIn(xt), FadeIn(row), run_time=0.5)
        self.do(1221.8, LaggedStart(*[AnimationGroup(light(r_, 0.3, 1.0), FadeIn(p_)) for r_, p_ in zip(row, parts)], lag_ratio=0.3), run_time=2.0)
        # ---- 1223.9  the next one is about the window of the first station, and the branches follow as they are read
        nw = T("Part 4, the window of the first station", S_SMALL, ORANGE_).move_to(np.array([L, -3.15, 0]), aligned_edge=LEFT)
        self.do(1223.9, *[light(r_, 1.0, 0.3) for r_ in row[1:]], parts[0].animate.set_color(ORANGE_), FadeIn(nw), pulse(B1), run_time=1.0)
        self.do(1226.4, *[Indicate(p_, color=PURPLE_, scale_factor=1.12) for p_ in (P1, P2, P3)], run_time=1.0)
        self.at(1228.05)
