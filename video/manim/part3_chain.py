"""Station 4 of Part 3, second scene. The chain of the four conditions and where two of them come from.

Narration 654.3 to 750.77 s. The scene starts from the drawing that the first scene of the station
ends with, and it performs the four spoken steps of the chain on the levels of that drawing.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403
from part3_levels import LV, LIGHT_TEAL, Y, Levels, numchip  # noqa: E402
from part3_station4 import A0, B0, grid  # noqa: E402


class Chain(Timed):
    START = 654.3

    def construct(self):
        self.header(4); L = self.left; R = config.frame_width / 2 - 0.5; self.free = []
        self.name_station(3, 711.2)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        lv = Levels(L); v = LV; P = lv.panel
        t3 = head("Four conditions")
        ex3 = T("A drawing of the conditions. The levels are chosen for the picture.", S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        self.add(t3, ex3, lv.base())
        lit = [1.0] * 4
        def focus(n):
            """Light one condition of the panel and dim the other three."""
            out = []
            for i in range(4):
                goal = 1.0 if i == n else 0.3
                if lit[i] != goal:
                    out.append(light(P[i], lit[i], goal)); lit[i] = goal
            return out
        def strip(a, b, ca, cb):
            m = MathTex(a, r"\ \leq\ ", b, font_size=28, color=INK).move_to(np.array([L + 1.0, 1.72, 0]), aligned_edge=LEFT)
            m[0].set_color(ca); m[2].set_color(cb); return m
        def swap(old, new, **kw):
            return [FadeOut(old, shift=UP * 0.12), FadeIn(new, shift=UP * 0.12)]
        def arrow(x, lo, hi, color=INK, sw=4):
            return Arrow(np.array([x, Y(lo), 0]), np.array([x, Y(hi), 0]), color=color, stroke_width=sw, buff=0, max_tip_length_to_length_ratio=0.12)
        xa, xb = lv.XU[0] - 0.42, lv.XU[3] + 0.42
        def level(val, color, x0=None, x1=None, sw=4):
            return Line(np.array([xa if x0 is None else x0, Y(val), 0]), np.array([xb if x1 is None else x1, Y(val), 0]), color=color, stroke_width=sw)

        # ---- 654.6  the four conditions form a chain, and it starts at the bridge number
        t4 = head("The four conditions form a chain")
        s1 = strip(r"\beta", r"\mu_u", PURPLE_, LIGHT_TEAL)
        self.do(654.6, FadeOut(t3), FadeIn(t4), FadeOut(lv.axl), *focus(2), run_time=0.7)
        self.do(656.6, Indicate(VGroup(lv.beta, lv.betal), color=PURPLE_, scale_factor=1.12), run_time=0.9)
        # ---- 658.6  the bridge number lies below the slope of every further lattice
        gaps = VGroup(*[DashedLine(np.array([x, Y(v["beta"]), 0]), np.array([x, Y(m_), 0]), color=SOFT, stroke_width=2.5, dash_length=0.05) for x, m_ in zip(lv.XU, v["mu"])])
        self.do(658.6, FadeIn(s1), LaggedStart(*[Create(g) for g in gaps], lag_ratio=0.2), run_time=1.0)
        self.play(*[Indicate(m_, color=INK, scale_factor=1.25) for m_ in lv.mu], run_time=0.8)
        # ---- 662.1  take the height bound of that lattice off both sides
        side = VGroup(lv.carry, lv.lossb, lv.lossl, lv.sums, lv.sumsl)
        td = VGroup(*[arrow(x - 0.14, m_, m_ - h_, LIGHT_TEAL) for x, m_, h_ in zip(lv.XU, v["mu"], v["h"])])
        pd = VGroup(*[arrow(x + 0.14, v["beta"], v["beta"] - h_, PURPLE_) for x, h_ in zip(lv.XU, v["h"])])
        tm = VGroup(*[Line(np.array([x - 0.27, Y(m_ - h_), 0]), np.array([x - 0.02, Y(m_ - h_), 0]), color=LIGHT_TEAL, stroke_width=4) for x, m_, h_ in zip(lv.XU, v["mu"], v["h"])])
        pm = VGroup(*[Line(np.array([x + 0.02, Y(v["beta"] - h_), 0]), np.array([x + 0.27, Y(v["beta"] - h_), 0]), color=PURPLE_, stroke_width=4) for x, h_ in zip(lv.XU, v["h"])])
        self.do(662.1, FadeOut(gaps), FadeOut(lv.betan), light(side, 1.0, 0.3), LaggedStart(*[AnimationGroup(GrowArrow(a_), GrowArrow(b_)) for a_, b_ in zip(td, pd)], lag_ratio=0.2), run_time=1.6)
        self.play(FadeIn(tm), FadeIn(pm), light(VGroup(lv.mu, lv.mul), 1.0, 0.35), light(lv.beta, 1.0, 0.35), run_time=0.5)
        # ---- 664.6  and average over the further lattices
        tline, pline = level(v["md"], LIGHT_TEAL), level(v["beta"] - v["mh"], PURPLE_)
        self.do(664.6, FadeOut(td), FadeOut(pd), *[m_.animate.set_y(Y(v["md"])) for m_ in tm], *[m_.animate.set_y(Y(v["beta"] - v["mh"])) for m_ in pm], run_time=0.9)
        self.play(FadeIn(tline), FadeIn(pline), FadeOut(tm), FadeOut(pm), run_time=0.4)
        # ---- 666.8  the bridge number minus the average height bound then lies below the average of slope minus height bound
        s2 = strip(r"\beta - \text{average of } h_u", r"\text{average of }(\mu_u - h_u)", PURPLE_, LIGHT_TEAL)
        self.do(666.8, *swap(s1, s2), run_time=0.6)
        # the two levels get the names that the narrator gives them, each as he says it
        pn = T("bridge number minus average height bound", S_MIN, PURPLE_).move_to(np.array([xa, Y(v["beta"] - v["mh"]) - 0.3, 0]), aligned_edge=LEFT)
        tn = T("average of slope minus height bound", S_MIN, LIGHT_TEAL).move_to(np.array([xa, Y(v["md"]) + 0.3, 0]), aligned_edge=LEFT)
        self.play(Indicate(pline, color=PURPLE_, scale_factor=1.04), FadeIn(pn), run_time=0.8)
        self.do(669.8, Indicate(tline, color=LIGHT_TEAL, scale_factor=1.04), FadeIn(tn), run_time=0.8)
        # ---- 672.8  by the second condition
        self.do(672.8, *focus(1), FadeOut(pn), run_time=0.7)
        # ---- 674.3  that average is at most the slope of the first lattice with the logarithm and the corrections added
        s3 = strip(r"\text{average of }(\mu_u - h_u)", r"\mu_0 + \log J + \text{corrections}", LIGHT_TEAL, TEAL_)
        add = arrow(lv.X0 + 0.38, v["mu0"], v["mu0"] + v["lc"], TEAL_)
        top3 = level(v["mu0"] + v["lc"], TEAL_, sw=5)
        link = DashedLine(np.array([lv.X0 + 0.38, Y(v["mu0"] + v["lc"]), 0]), np.array([xa, Y(v["mu0"] + v["lc"]), 0]), color=TEAL_, stroke_width=2.5, dash_length=0.08)
        self.do(674.3, *swap(s2, s3), Indicate(lv.mu0, color=INK, scale_factor=1.15), FadeOut(tn), run_time=0.7)
        self.play(GrowArrow(add), run_time=0.7)
        self.play(Create(link), Create(top3), run_time=0.8)
        # ---- 679.0  the bridge number is therefore at most the slope of the first lattice plus the average height bound
        s4 = strip(r"\beta", r"\mu_0 + \text{average of } h_u + \log J + \text{corrections}", PURPLE_, TEAL_)
        xl = xb + 0.33
        lift = arrow(xl, v["beta"] - v["mh"], v["beta"], INK)
        ll = MathTex(r"+\ \text{average of } h_u", font_size=26, color=INK).move_to(np.array([xl + 0.25, Y(v["beta"] - v["mh"] / 2), 0]), aligned_edge=LEFT)
        self.do(679.0, FadeOut(tline), FadeOut(add), FadeOut(link), FadeOut(lv.mu), FadeOut(lv.mul), GrowArrow(lift), FadeIn(ll), run_time=0.8)
        self.play(pline.animate.set_y(Y(v["beta"])), top3.animate.set_y(Y(v["mu0"] + v["lc"] + v["mh"])), run_time=1.4)
        self.remove(pline); set_alpha(lv.beta, 1.0)
        self.do(682.3, *swap(s3, s4), run_time=0.6)
        self.play(Indicate(lv.beta, color=PURPLE_, scale_factor=1.04), Indicate(top3, color=TEAL_, scale_factor=1.04), run_time=0.9)
        # ---- 686.7  by the first condition
        self.do(686.7, *focus(0), FadeOut(lift), FadeOut(ll), light(lv.beta, 1.0, 0.3), light(top3, 1.0, 0.3), run_time=0.7)
        # ---- 688.1  the slope of the first lattice plus any one height bound is at most m times the main term plus errors
        s5 = strip(r"\mu_0 + \text{average of } h_u", r"m\cdot(\text{main term}) + \text{errors}", TEAL_, ORANGE_)
        ref = DashedLine(np.array([lv.X0 + 0.5, Y(v["mu0"]), 0]), np.array([xb, Y(v["mu0"]), 0]), color=TEAL_, stroke_width=2, dash_length=0.08)
        ups = VGroup(*[arrow(x, v["mu0"], v["mu0"] + h_) for x, h_ in zip(lv.XU, v["h"])])
        ceil = level(v["C"], ORANGE_, sw=5)
        self.do(688.1, Create(ref), LaggedStart(*[GrowArrow(a_) for a_ in ups], lag_ratio=0.2), run_time=1.4)
        self.do(690.6, FadeIn(ceil, shift=DOWN * 0.5), run_time=0.7)
        # ---- 693.7  and the same holds with the average height bound
        ups2 = VGroup(*[arrow(x, v["mu0"], v["mu0"] + v["mh"]) for x in lv.XU])
        mid = level(v["mu0"] + v["mh"], TEAL_)
        self.do(693.7, *[Transform(a_, b_) for a_, b_ in zip(ups, ups2)], run_time=0.9)
        self.play(FadeIn(mid), *swap(s4, s5), run_time=0.6)
        # ---- 696.0  the bridge number is therefore at most m times the main term plus errors, the logarithm and the corrections
        s6 = strip(r"\beta", r"m\cdot(\text{main term}) + \text{errors} + \log J + \text{corrections}", PURPLE_, ORANGE_)
        self.do(696.0, FadeOut(ups), FadeOut(ref), light(lv.beta, 0.3, 1.0), light(top3, 0.3, 1.0), run_time=0.6)
        addc = arrow(lv.XU[0], v["mu0"] + v["mh"], v["mu0"] + v["mh"] + v["lc"], TEAL_)
        self.play(GrowArrow(addc), run_time=0.6)
        cap6 = level(v["C"] + v["lc"], ORANGE_, sw=5)
        addo = arrow(lv.XU[0], v["C"], v["C"] + v["lc"], ORANGE_)
        self.play(Transform(addc, addo), ReplacementTransform(mid, cap6), FadeOut(top3), run_time=1.2)
        self.do(699.6, *swap(s5, s6), ceil.animate.set_stroke(opacity=0.35), run_time=0.6)
        self.play(Indicate(lv.beta, color=PURPLE_, scale_factor=1.04), Indicate(cap6, color=ORANGE_, scale_factor=1.04), run_time=0.9)
        # ---- 702.4  by the last of the four conditions the m sums together are at most that plus the loss
        self.do(702.4, *focus(3), light(side, 0.3, 1.0), run_time=0.8)
        s7 = strip(r"A_1+\dots+A_m", r"m\cdot(\text{main term}) + \text{errors} + \log J + \text{corrections} + \text{loss}", BLUE_, ORANGE_)
        cap7 = level(v["C"] + v["lc"] + v["loss"], ORANGE_, x1=lv.XS + 0.45, sw=5)
        addl = arrow(lv.XS - 0.6, v["C"] + v["lc"], v["C"] + v["lc"] + v["loss"], PURPLE_)
        self.do(704.2, FadeOut(P), *swap(s6, s7), FadeOut(addc), cap6.animate.set_stroke(opacity=0.35), lv.sumsl[1].animate.set_opacity(0), run_time=0.7)  # the name of the sums gives way to the level that comes to stand there
        self.play(GrowArrow(addl), run_time=0.5)
        self.play(Create(cap7), Indicate(lv.sums, color=INK, scale_factor=1.2), run_time=0.9)

        # ---- 708.0  the bound of this station amounts to the m main terms of the station before plus a total error
        self.at(707.4); self.play(FadeOut(lv.axis, lv.mu0, lv.mu0l, lv.beta, lv.betal, side, ceil, cap6, cap7, addl, s7, ex3, t4), run_time=0.5)
        t5 = head("The bound of this station")
        yb = -2.6; xo = L + 3.9; bw = 1.4; mh_, eh = 0.6, 0.36
        names = ["1", "2", "3", "m"]
        blocks = VGroup(*[Rectangle(width=bw, height=mh_, stroke_color=BG, stroke_width=2, fill_color="#1F5566", fill_opacity=1).move_to(np.array([xo, yb + mh_ * (j + 0.5), 0])) for j in range(4)])
        bl = VGroup(*[MathTex(rf"M_{nm}", font_size=28, color=INK).move_to(b_) for b_, nm in zip(blocks, names)])
        parts = [("errors", ORANGE_), ("the logarithm", LIGHT_TEAL), ("the corrections", TEAL_), ("the loss", PURPLE_)]
        strips = VGroup(*[Rectangle(width=bw, height=eh, stroke_color=BG, stroke_width=2, fill_color=c, fill_opacity=0.9).move_to(np.array([xo, yb + 4 * mh_ + eh * (j + 0.5), 0])) for j, (_, c) in enumerate(parts)])
        sl = para(VGroup(*[T(nm, S_MIN, c).move_to(np.array([xo - bw / 2 - 0.25, s_.get_y(), 0]), aligned_edge=RIGHT) for s_, (nm, c) in zip(strips, parts)]))
        self.free += list(blocks) + list(strips)
        mb = BraceBetweenPoints(blocks.get_corner(DL) + LEFT * 0.12 + UP * 0.05, blocks.get_corner(UL) + LEFT * 0.12 + DOWN * 0.2, direction=LEFT, color=SOFT)
        ml = lines("the m main terms", "of station 3", size=S_SMALL, color=SOFT, align=RIGHT).next_to(mb, LEFT, buff=0.2)
        tb = BraceBetweenPoints(strips.get_corner(DR) + RIGHT * 0.12, strips.get_corner(UR) + RIGHT * 0.12, direction=RIGHT, color=ORANGE_)
        tl = T("the total error", S_LABEL, ORANGE_, SEMIBOLD).next_to(tb, RIGHT, buff=0.2)
        ground = Line(np.array([xo - 1.0, yb, 0]), np.array([L + 9.6, yb, 0]), color=AXIS, stroke_width=2)
        f8 = MathTex(r"\text{the bound}\ =\ M_1 + \dots + M_m\ +\ ", r"\text{total error}", font_size=30, color=INK).move_to(np.array([R, 1.6, 0]), aligned_edge=RIGHT)
        f8[1].set_color(ORANGE_)
        self.play(FadeIn(t5), Create(ground), run_time=0.4)
        self.do(708.0, LaggedStart(*[AnimationGroup(GrowFromEdge(b_, DOWN), FadeIn(l_)) for b_, l_ in zip(blocks, bl)], lag_ratio=0.3), run_time=1.6)
        self.play(GrowFromCenter(mb), FadeIn(ml), run_time=0.6)
        self.do(711.6, LaggedStart(*[GrowFromEdge(s_, DOWN) for s_ in strips], lag_ratio=0.25), FadeIn(sl), run_time=1.2)
        self.play(GrowFromCenter(tb), FadeIn(tl), Write(f8), run_time=1.0)
        # ---- 714.4  a later explainer of this series shows how the main terms match
        later = lines("how they match is told", "in a later part", size=S_MIN, color=MUTED, align=RIGHT).next_to(ml, DOWN, buff=0.25, aligned_edge=RIGHT)
        self.do(714.4, FadeIn(later), *[Indicate(l_, color=INK, scale_factor=1.2) for l_ in bl], run_time=1.0)
        # ---- 718.0  the m sums therefore exceed their main terms by at most that total error
        xs = L + 8.6; ah = 4 * mh_ + 0.5
        sums = Rectangle(width=bw, height=ah, stroke_width=0, fill_color=BLUE_, fill_opacity=0.95).move_to(np.array([xs, yb + ah / 2, 0]))
        sml = MathTex(r"A_1+\dots+A_m", font_size=28, color=BLUE_).move_to(np.array([xs, yb - 0.4, 0]))
        bnl = T("the bound", S_SMALL, INK).move_to(np.array([xo, yb - 0.4, 0]))
        mark = DashedLine(np.array([xo + bw / 2, yb + 4 * mh_, 0]), np.array([xs + bw / 2 + 0.5, yb + 4 * mh_, 0]), color=SOFT, stroke_width=2, dash_length=0.08)
        exa = DoubleArrow(np.array([xs + bw / 2 + 0.3, yb + 4 * mh_, 0]), np.array([xs + bw / 2 + 0.3, yb + ah, 0]), color=BLUE_, stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.3)
        exl = T("the excess", S_SMALL, BLUE_).next_to(exa, RIGHT, buff=0.2)
        f9 = MathTex(r"A_1+\dots+A_m\ -\ (M_1+\dots+M_m)\ \leq\ ", r"\text{total error}", font_size=30, color=INK).move_to(np.array([R, 1.0, 0]), aligned_edge=RIGHT)
        f9[1].set_color(ORANGE_)
        self.free += [sums, mark]
        self.do(718.0, GrowFromEdge(sums, DOWN), FadeIn(sml), FadeIn(bnl), run_time=1.0)
        self.play(Create(mark), GrowFromCenter(exa), FadeIn(exl), run_time=0.8)
        self.play(Write(f9), run_time=1.0)
        # ---- 722.1  which holds the errors, the logarithm, the corrections and the loss
        for when, j in ((722.5, 0), (723.6, 1), (724.6, 2), (725.7, 3)):
            self.do(when, Indicate(strips[j], color=INK, scale_factor=1.1), Indicate(sl[j], color=INK, scale_factor=1.15), run_time=0.7)

        # ---- 727.4  the proof also derives the second condition
        self.at(726.9); self.play(FadeOut(t5, blocks, bl, strips, sl, mb, ml, tb, tl, ground, f8, later, sums, sml, bnl, mark, exa, exl, f9), run_time=0.5)
        t6 = head("Where the second condition comes from")
        c2 = Levels.conditions(x=L)[1]; c2.shift(np.array([0, 1.5 - c2[0].get_y(), 0]))
        self.play(FadeIn(t6), FadeIn(c2), run_time=0.5)
        # ---- 730.4  it holds when the further lattices are many, each of small dimension
        Fc = np.array([L + 3.5, -1.5, 0]); k = 1.0 / 2.2; s0 = 0.62
        frame = RoundedRectangle(width=2.0, height=2.0, corner_radius=0.12, color=FAINT, stroke_width=2).move_to(Fc)
        first = VGroup(frame, VGroup(*[Dot(Fc + p, radius=0.028, color=TEAL_) for _, _, _, p in grid(k * s0 * A0, k * s0 * B0, 1.0)]))
        rng = np.random.default_rng(3); N = 14
        small = VGroup()
        for j in range(N):
            ang = TAU * j / N + 0.22; c = Fc + np.array([3.0 * np.cos(ang), 1.38 * np.sin(ang), 0])
            a = 0.1 * np.array([np.cos(rng.uniform(-0.3, 0.3)), np.sin(rng.uniform(-0.3, 0.3)), 0]) * rng.uniform(0.9, 1.25)
            b = 0.1 * np.array([rng.uniform(-0.3, 0.3), 1, 0]) * rng.uniform(0.9, 1.25)
            fr = RoundedRectangle(width=0.5, height=0.5, corner_radius=0.06, color=FAINT, stroke_width=1.5).move_to(c)
            small.add(VGroup(fr, VGroup(*[Dot(c + p, radius=0.02, color=LIGHT_TEAL) for _, _, _, p in grid(a, b, 0.25, 0.04)])))
        xr = 0.9
        many = lines("many further lattices,", "each of small dimension", size=S_SMALL, color=LIGHT_TEAL).move_to(np.array([xr, 1.25, 0]), aligned_edge=LEFT)
        self.play(FadeIn(first), run_time=0.4)
        self.do(730.4, LaggedStart(*[FadeIn(s_, scale=0.4) for s_ in small], lag_ratio=0.12), FadeIn(many), run_time=2.6)
        # ---- 733.5  and when three bounds on matrices of the maps hold
        mats = VGroup(*[MathTex(r"\begin{bmatrix}\cdot&\cdot&\cdot\\ \cdot&\cdot&\cdot\\ \cdot&\cdot&\cdot\end{bmatrix}", font_size=26, color=INK) for _ in range(3)]).arrange(RIGHT, buff=0.6).move_to(np.array([xr, -0.05, 0]), aligned_edge=LEFT)
        caps = VGroup(*[Line(m_.get_corner(UL) + UP * 0.2 + LEFT * 0.05, m_.get_corner(UR) + UP * 0.2 + RIGHT * 0.05, color=ORANGE_, stroke_width=4) for m_ in mats])
        mt = T("three bounds on matrices of the maps", S_SMALL, ORANGE_).next_to(mats, DOWN, buff=0.3, aligned_edge=LEFT)
        self.do(733.5, LaggedStart(*[FadeIn(m_, shift=UP * 0.1) for m_ in mats], lag_ratio=0.3), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(c_, shift=DOWN * 0.3) for c_ in caps], lag_ratio=0.3), FadeIn(mt), run_time=1.2)
        # ---- 738.1  according to the reader's map, the maps nearly keep lengths in the mean
        rm = kicker("According to the reader's map").move_to(np.array([xr, -1.45, 0]), aligned_edge=LEFT)
        self.do(738.1, FadeIn(rm), run_time=0.5)
        keep = T("the maps nearly keep lengths on average", S_SMALL, INK).next_to(rm, DOWN, buff=0.25, aligned_edge=LEFT)
        ratios = [0.88, 1.1, 1.0, 0.94, 1.08]; assert abs(np.mean(ratios) - 1.0) < 1e-9
        pairs = VGroup()
        for j, r_ in enumerate(ratios):
            x0 = xr + 1.1 * j; y0 = keep.get_y() - 0.5
            pairs.add(VGroup(Line(np.array([x0, y0, 0]), np.array([x0 + 0.7, y0, 0]), color=SOFT, stroke_width=5), Line(np.array([x0, y0 - 0.17, 0]), np.array([x0 + 0.7 * r_, y0 - 0.17, 0]), color=ORANGE_, stroke_width=5)))
        rulers = VGroup(); images = VGroup()
        for j in range(5):
            s_ = small[(3 * j + 1) % N]; c = s_.get_center(); ang = 0.5 + 1.2 * j
            rulers.add(Line(c + LEFT * 0.16, c + RIGHT * 0.16, color=SOFT, stroke_width=5))
            d = np.array([np.cos(ang), np.sin(ang), 0]); images.add(Line(Fc - 0.16 * ratios[j] * d + 0.3 * np.array([np.cos(2.1 * j), np.sin(2.1 * j), 0]), Fc + 0.16 * ratios[j] * d + 0.3 * np.array([np.cos(2.1 * j), np.sin(2.1 * j), 0]), color=ORANGE_, stroke_width=5))
        self.do(739.6, FadeIn(keep), LaggedStart(*[Create(r_) for r_ in rulers], lag_ratio=0.15), run_time=0.9)
        self.play(LaggedStart(*[TransformFromCopy(r_, i_) for r_, i_ in zip(rulers, images)], lag_ratio=0.15), run_time=1.3)
        self.play(LaggedStart(*[AnimationGroup(TransformFromCopy(r_, p_[0]), TransformFromCopy(i_, p_[1])) for r_, i_, p_ in zip(rulers, images, pairs)], lag_ratio=0.12), run_time=1.2)
        # ---- 743.4  and the images of the maps fill the first lattice evenly
        fill = T("and their images fill the first lattice evenly", S_SMALL, INK).move_to(np.array([xr, pairs.get_bottom()[1] - 0.4, 0]), aligned_edge=LEFT)
        star = VGroup(*[Line(Fc - 0.85 * np.array([np.cos(PI * j / N), np.sin(PI * j / N), 0]), Fc + 0.85 * np.array([np.cos(PI * j / N), np.sin(PI * j / N), 0]), color=LIGHT_TEAL, stroke_width=2.5, stroke_opacity=0.85) for j in range(N)])
        self.do(743.4, FadeOut(rulers), FadeOut(images), FadeIn(fill), LaggedStart(*[Create(l_) for l_ in star], lag_ratio=0.1), run_time=2.0)
        # ---- 746.1  the first condition comes from the chains of lifts, which the next station tells
        c1 = VGroup(numchip(1).move_to(c2[0]), T("First condition", S_SMALL, SOFT).move_to(c2[1], aligned_edge=LEFT))
        f1 = MathTex(r"\mu_0 + h_u\ \leq\ ", r"m\cdot(\text{main term}) + \text{errors}", font_size=28, color=INK).next_to(c1[0], DOWN, buff=0.2, aligned_edge=LEFT)
        t7 = head("Where the first condition comes from")
        self.at(746.05); self.play(FadeOut(c2, many, mats, caps, mt, rm, keep, pairs, fill, t6), light(VGroup(first, small, star), 1.0, 0.3), run_time=0.4)
        self.do(746.5, FadeIn(t7), FadeIn(c1), Write(f1), run_time=0.7)
        five = self.route[0][4]
        fly = Line(f1[1].get_corner(DL) + DOWN * 0.22, f1[1].get_corner(DR) + DOWN * 0.22, color=ORANGE_, stroke_width=6)
        self.do(747.6, f1[1].animate.set_color(ORANGE_), Create(fly), run_time=0.5)
        self.play(fly.copy().animate.set_width(0.7).move_to(five.get_center() + DOWN * 0.62), light(five), run_time=1.3)
        from5 = T("from the chains of lifts", S_MIN, PURPLE_).move_to(np.array([0, five.get_y() - 0.62 - 0.3, 0])).align_to(self.route, RIGHT)
        self.play(FadeIn(from5), Indicate(five, color=PURPLE_, scale_factor=1.3), run_time=0.8)
        self.at(750.77)
