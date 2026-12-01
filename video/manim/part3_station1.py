"""Station 1 of Part 3, one statement and a window.

Narration 205.87 to 297.39 s. The plot of the weighted sum uses its real values up to one million.
The windows on the logarithmic axis are drawn to scale, and the curve of the difference inside
them is a sketch, which the picture says.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403

GAMMA = 0.5772156649015329


def weighted_sum(limit=1_000_000, samples=600):
    """S(x), the sum of Λ(n)(x/n − 1) over n ≤ x, and its main term x log x − (1 + γ)x, at sample points."""
    lam = np.zeros(limit + 1); sieve = np.ones(limit + 1, bool); sieve[:2] = False
    for p in range(2, limit + 1):
        if sieve[p]:
            sieve[p * p::p] = False
            q = p
            while q <= limit:
                lam[q] = np.log(p); q *= p
    n = np.arange(limit + 1, dtype=float); n[0] = 1
    a, psi = np.cumsum(lam / n), np.cumsum(lam)
    xs = np.unique(np.linspace(1000, limit, samples).astype(int))
    S = xs * a[xs] - psi[xs]; main = xs * np.log(xs) - (1 + GAMMA) * xs
    return xs, S, main


class Station1(Timed):
    START = 205.87

    def construct(self):
        self.header(1); L = self.left; R = config.frame_width / 2 - 0.5
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        # ---- 205.9  the card of the station
        big = pic_zeros(2.2).move_to(np.array([L + 1.9, -0.5, 0]))
        st = kicker("Station 1 of 6").move_to(np.array([L + 4.4, 0.2, 0]), aligned_edge=LEFT)
        name = para(VGroup(H("One statement", 54), H("and a window", 54)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)).next_to(st, DOWN, buff=0.3, aligned_edge=LEFT)
        br = big.parts["bracket"]; br.shift(LEFT * 0.8)
        self.do(205.95, FadeIn(big.parts["strip"]), Create(big.parts["line"]), FadeIn(big[3]), FadeIn(st), FadeIn(name, shift=UP * 0.15), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(d, scale=3) for d in big.parts["dots"]], lag_ratio=0.2), FadeIn(br), br.animate.shift(RIGHT * 0.8), run_time=1.0)

        # ---- 208.3  the five theorems come down to one statement
        title = head("From five theorems to one statement")
        self.at(208.2); self.play(FadeOut(big, st, name), FadeIn(title), run_time=0.5)
        def card(s, c, w=4.1):
            r = RoundedRectangle(width=w, height=0.62, corner_radius=0.1, stroke_color=c, stroke_width=2, fill_color=CARD, fill_opacity=1)
            return VGroup(r, T(s, S_SMALL, INK).move_to(r))
        five = VGroup(card("the Riemann Hypothesis", BLUE_), card("the same for the zeta function", BLUE_), card("every Dirichlet L-function", PURPLE_),
                      card("its zeros in the strip", PURPLE_), card("the primitive characters", PURPLE_)).arrange(DOWN, buff=0.16).move_to(np.array([L, -0.75, 0]), aligned_edge=LEFT)
        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in five], lag_ratio=0.12), run_time=1.5)
        one = RoundedRectangle(width=4.1, height=1.25, corner_radius=0.12, stroke_color=ORANGE_, stroke_width=3, fill_color=CARD, fill_opacity=1).move_to(five)
        one_t = lines("one statement", "about zeros", size=S_LABEL, color=ORANGE_, align=ORIGIN, weight=SEMIBOLD).move_to(one)
        self.do(210.6, *[c.animate.move_to(one).set_opacity(0) for c in five], FadeIn(one), FadeIn(one_t), run_time=1.1)
        self.remove(five); self.inside(one, one_t, what="card of the one statement")

        # ---- 212.8  no Dirichlet L-function has a zero to the right of the line at one half
        sw, sh = 4.2, 3.4
        strip = Rectangle(width=sw, height=sh, stroke_color=AXIS, stroke_width=2, fill_color=CARD, fill_opacity=1).move_to(np.array([2.6, -0.55, 0]))
        mid = Line(strip.get_bottom(), strip.get_top(), color=ORANGE_, stroke_width=3)
        zs = VGroup(*[Dot(mid.point_from_proportion(u), radius=0.07, color=INK) for u in (0.12, 0.3, 0.44, 0.61, 0.72, 0.9)])
        lab = VGroup(*[MathTex(s, font_size=30, color=c).next_to(strip.get_corner(DL) + RIGHT * sw * u, DOWN, buff=0.22) for s, u, c in ((r"0", 0, MUTED), (r"\tfrac12", 0.5, ORANGE_), (r"1", 1, MUTED))])
        empty = Rectangle(width=sw / 2, height=sh, stroke_width=0, fill_color=GREEN_, fill_opacity=0.22).move_to(strip.get_right(), aligned_edge=RIGHT)
        no = lines("no zero", "here", size=S_SMALL, color=GREEN_, align=ORIGIN, weight=SEMIBOLD).move_to(empty)
        arrow = Arrow(one.get_right(), strip.get_left(), color=ORANGE_, stroke_width=5, buff=0.25)
        self.do(212.8, GrowArrow(arrow), FadeIn(strip), Create(mid), FadeIn(lab), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(z, scale=3) for z in zs], lag_ratio=0.12), run_time=0.9)
        self.do(215.2, FadeIn(empty), FadeIn(no), run_time=0.8)
        f0 = MathTex(r"L(s,\chi)\neq 0\quad\text{for}\quad \operatorname{Re}s>\tfrac12", font_size=34, color=INK).next_to(lab, DOWN, buff=0.3).set_x(strip.get_x())
        self.play(Write(f0), run_time=1.0)

        # ---- 218.2  a weighted sum over the primes up to x, minus its main term
        xs, S, main = weighted_sum()
        self.at(218.0); self.play(FadeOut(one, one_t, arrow, strip, mid, zs, lab, empty, no, f0, title), run_time=0.5)
        title2 = head("The difference, with its real values"); self.play(FadeIn(title2), run_time=0.4)
        ax = Axes(x_range=[0, 1e6, 2.5e5], y_range=[0, 1.3e7, 6.5e6], x_length=7.2, y_length=3.6, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False))
        ax.move_to(np.array([L + 0.6, -0.95, 0]), aligned_edge=LEFT)
        cS = VMobject(color=BLUE_, stroke_width=5).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, S)])
        cM = DashedVMobject(VMobject(color=ORANGE_, stroke_width=3).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, main)]), num_dashes=60)
        xl = T("x up to one million", S_MIN, MUTED).next_to(ax, DOWN, buff=0.2).align_to(ax, RIGHT)
        self.play(Create(ax), FadeIn(xl), run_time=0.5); self.play(Create(cS), run_time=1.6, rate_func=linear)
        l1 = para(VGroup(T("the weighted sum over primes", S_SMALL, BLUE_), T(f"{S[-1]:,.0f}", 30, BLUE_, SEMIBOLD)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)).move_to(np.array([2.4, 0.95, 0]), aligned_edge=LEFT)
        l2 = para(VGroup(T("its main term", S_SMALL, ORANGE_), T(f"{main[-1]:,.0f}", 30, ORANGE_, SEMIBOLD)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)).next_to(l1, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(FadeIn(l1), run_time=0.4); self.do(221.4, Create(cM), FadeIn(l2), run_time=1.2)
        # ---- 223.6  this quantity is the difference, the one that was put under a ceiling
        G = S - main
        l3 = para(VGroup(T("the difference at one million", S_SMALL, INK), T(f"{G[-1]:,.0f}", 44, INK, SEMIBOLD)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)).next_to(l2, DOWN, buff=0.4, aligned_edge=LEFT)
        self.do(223.6, FadeIn(l3, shift=UP * 0.1), run_time=0.7)
        ax2 = Axes(x_range=[0, 1e6, 2.5e5], y_range=[0, 1100, 550], x_length=7.2, y_length=3.6, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False)).move_to(ax)
        cG = VMobject(color=INK, stroke_width=3).set_points_as_corners([ax2.c2p(x, max(y, 0)) for x, y in zip(xs, G)])
        ceil = ax2.plot(lambda x: np.sqrt(x), x_range=[0, 1e6, 2e3], color=ORANGE_, stroke_width=4)
        cl = T("the ceiling, about the square root of x", S_SMALL, ORANGE_).next_to(ax2, UP, buff=0.2).align_to(ax2, LEFT).shift(RIGHT * 0.25)
        dl = T("the difference", S_SMALL, INK).move_to(ax2.c2p(5.2e5, 0) + UP * 0.38)
        self.do(225.4, FadeOut(cS, cM), ReplacementTransform(ax, ax2), run_time=0.5)
        self.play(Create(cG), FadeIn(dl), run_time=0.9); self.play(Create(ceil), FadeIn(cl), run_time=1.1)

        # ---- 229.0  the proof needs the ceiling only on certain stretches of x
        self.at(228.8); self.play(FadeOut(ax2, cG, ceil, cl, dl, xl, l1, l2, l3, title2), run_time=0.5)
        title3 = head("A ceiling that is needed only on windows"); self.play(FadeIn(title3), run_time=0.4)
        # The texts stand between y = 0.9 and 1.8, and the drawing stays below y = 0.6.
        U = 0.62                                    # units of the frame for one power of ten
        x0, y0, z0 = L + 0.5, -2.55, -1.75          # where the power 0 stands at the start, the axis, and the level of zero
        def top(u):                                 # the ceiling over the power u, a gently rising line on this scale
            return z0 + 0.75 + 0.05 * u
        world = VGroup(); axis = Line(np.array([x0 - 2, y0, 0]), np.array([x0 + 30 * U, y0, 0]), color=AXIS, stroke_width=2.5); world.add(axis)
        zero = DashedLine(np.array([x0 - 2, z0, 0]), np.array([x0 + 30 * U, z0, 0]), color=FAINT, stroke_width=2, dash_length=0.12); world.add(zero)
        ticks = VGroup()
        for e in range(0, 30, 2):
            tk = Line(UP * 0.09, DOWN * 0.09, color=AXIS, stroke_width=2).move_to(np.array([x0 + e * U, y0, 0]))
            ticks.add(tk, T(pow10(e) if e else "1", S_MIN, MUTED).next_to(tk, DOWN, buff=0.2))
        world.add(ticks)
        wins = [(2, 3), (4, 6), (8, 12), (16, 24)]; W = []
        for a, b in wins:
            band = Rectangle(width=(b - a) * U, height=top(b) + 0.22 - y0, stroke_width=0, fill_color=ORANGE_, fill_opacity=0.09).move_to(np.array([x0 + a * U, y0, 0]), aligned_edge=DL)
            seg = Line(np.array([x0 + a * U, top(a), 0]), np.array([x0 + b * U, top(b), 0]), color=ORANGE_, stroke_width=6)
            W.append(VGroup(band, seg)); world.add(band, seg)
        # masks keep the drawing inside the safe area while it pans
        ml = Rectangle(width=3, height=4.2, stroke_width=0, fill_color=BG, fill_opacity=1).move_to(np.array([L - 0.05, -1.5, 0]), aligned_edge=RIGHT)
        mr = Rectangle(width=3, height=4.2, stroke_width=0, fill_color=BG, fill_opacity=1).move_to(np.array([R + 0.05, -1.5, 0]), aligned_edge=LEFT)
        ml.set_z_index(5); mr.set_z_index(5)
        self.free = [w[0] for w in W] + [ml, mr, zero]; self.wide = [world, ml, mr]
        self.add(ml, mr); self.play(Create(axis), FadeIn(zero), FadeIn(ticks), run_time=0.8)
        zl0 = T("zero", S_MIN, MUTED).move_to(np.array([R, z0 + 0.25, 0]), aligned_edge=RIGHT)
        self.play(FadeIn(zl0), run_time=0.3)
        # ---- 232.8  a stretch starts at a number Y and ends at Y to the power three halves, a window
        yl = MathTex(r"Y", font_size=34, color=ORANGE_).next_to(W[0][1].get_start(), UP, buff=0.25)
        yr = MathTex(r"Y^{3/2}", font_size=34, color=ORANGE_).next_to(W[0][1].get_end(), UP, buff=0.25).shift(RIGHT * 0.3)
        ex = T("for example from 100 to 1,000", S_SMALL, SOFT).move_to(np.array([L, 1.55, 0]), aligned_edge=LEFT)
        self.do(232.8, FadeIn(W[0][0]), Create(W[0][1]), FadeIn(yl), run_time=0.9); self.do(234.6, FadeIn(yr), FadeIn(ex), run_time=0.7)
        wl = T("a window", S_LABEL, ORANGE_, SEMIBOLD).next_to(ex, DOWN, buff=0.28, aligned_edge=LEFT)
        self.do(237.3, FadeIn(wl), Indicate(W[0][1], color=ORANGE_, scale_factor=1.15), run_time=0.9)
        # ---- 239.8  windows whose starting points Y pass every given size, and nothing between them
        self.do(239.8, FadeOut(yl, yr), FadeIn(W[1]), run_time=0.7)
        ex2 = T("then from 10,000 to a million, from a hundred million on, and so on", S_SMALL, SOFT).move_to(ex, aligned_edge=LEFT)
        self.play(ReplacementTransform(ex, ex2), FadeIn(W[2]), world.animate.shift(LEFT * 4 * U), run_time=1.6)
        self.play(FadeIn(W[3]), world.animate.shift(LEFT * 6 * U), run_time=1.6, rate_func=smooth)
        gap = T("nothing is asked here", S_MIN, MUTED).move_to(np.array([(W[2][0].get_right()[0] + W[3][0].get_left()[0]) / 2, z0 + 0.45, 0]))
        self.do(244.4, FadeIn(gap), run_time=0.6)
        # ---- 246.9  the ceiling is a bound from above only, so no floor, and the difference may sink as far as it likes
        wx0 = W[3][0].get_left()[0]; wx1 = min(W[3][0].get_right()[0], R); seg = W[3][1]
        depth = ValueTracker(0.12)
        def curve():
            u = np.linspace(0, 1, 120); xx = wx0 + u * (wx1 - wx0)
            yy = z0 + 0.12 * np.sin(u * 15) + depth.get_value() * np.sin(u * np.pi) ** 2
            return VMobject(color=INK, stroke_width=3.5).set_points_smoothly([np.array([x, y, 0]) for x, y in zip(xx, yy)])
        dcurve = always_redraw(curve)
        up_only = T("a bound from above only", S_LABEL, ORANGE_).move_to(ex2, aligned_edge=LEFT)
        self.do(246.9, FadeOut(gap, wl, ex2), FadeIn(up_only), run_time=0.5); self.add(dcurve)
        nofloor = T("no floor", S_LABEL, GREEN_, SEMIBOLD).next_to(up_only, DOWN, buff=0.28, aligned_edge=LEFT)
        self.do(249.5, FadeIn(nofloor), run_time=0.5)
        self.do(251.3, depth.animate.set_value(-0.55), run_time=1.6, rate_func=smooth)
        sk = T("The curve of the difference is a sketch.", S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT); self.play(FadeIn(sk), run_time=0.3)
        self.play(depth.animate.set_value(0.12), run_time=1.0)
        # ---- 255.3  the ceiling is x raised to an exponent a little above one half, one half plus a constant times ε
        self.at(255.2); self.play(FadeOut(up_only, nofloor), run_time=0.4)
        f1 = MathTex(r"\text{the difference}\ \leq\ x^{\,1/2\,+\,c\,\varepsilon}", font_size=40, color=INK).move_to(np.array([L, 1.45, 0]), aligned_edge=LEFT)
        self.play(Write(f1), run_time=1.3)
        eps = ValueTracker(0.3)
        el = always_redraw(lambda: MathTex(rf"\varepsilon = {eps.get_value():.2f}", font_size=36, color=ORANGE_).next_to(f1, RIGHT, buff=0.9))
        hs = seg.get_start() + DOWN * 0.5; he = seg.get_end() + DOWN * 0.5
        half_line = DashedLine(hs, np.array([wx1, hs[1] + (he[1] - hs[1]) * (wx1 - hs[0]) / (he[0] - hs[0]), 0]), color=SOFT, stroke_width=2.5)
        hl = MathTex(r"x^{1/2}", font_size=30, color=SOFT).next_to(half_line.get_start(), DOWN, buff=0.22).shift(RIGHT * 0.6)
        base = seg.get_center().copy()
        self.do(259.7, FadeIn(half_line), FadeIn(hl), run_time=0.6); self.add(el)
        self.play(eps.animate.set_value(0.05), seg.animate.shift(DOWN * 0.36), run_time=3.0, rate_func=smooth)
        evy = T("for every such ε", S_SMALL, SOFT).next_to(f1, DOWN, buff=0.28, aligned_edge=LEFT)
        self.do(264.4, FadeIn(evy), run_time=0.5)

        # ---- 266.6  according to the reader's map, windows are enough because of an argument of Landau's kind
        self.at(266.4); self.play(FadeOut(f1, el, evy, half_line, hl, title3), run_time=0.6)  # the ceiling stays where the small ε left it
        title4 = head("Why windows are enough"); rm = kicker("According to the reader's map").next_to(title4, UP, buff=0.24, aligned_edge=LEFT)
        self.play(FadeIn(title4), FadeIn(rm), run_time=0.5)
        lan = T("an argument of the kind that Edmund Landau used", S_SMALL, SOFT).move_to(np.array([R, 1.5, 0]), aligned_edge=RIGHT)
        self.do(270.0, FadeIn(lan), run_time=0.6)
        # ---- 272.9  a zero to the right of the line would leave a wave that grows faster than the ceiling
        ms = Rectangle(width=1.0, height=1.0, stroke_color=AXIS, stroke_width=2, fill_color=CARD, fill_opacity=1).move_to(np.array([L + 0.5, 1.25, 0]))
        mm = Line(ms.get_bottom(), ms.get_top(), color=ORANGE_, stroke_width=2.5); bad = Dot(ms.get_center() + RIGHT * 0.26 + UP * 0.12, radius=0.08, color=RED_)
        zl = lines("a zero to the right", "of the line", size=S_SMALL, color=RED_).next_to(ms, RIGHT, buff=0.3)
        self.do(272.9, FadeIn(ms), Create(mm), run_time=0.5); self.play(FadeIn(bad, scale=3), FadeIn(zl), run_time=0.6)
        grow = ValueTracker(0.0); show = ValueTracker(1.0)
        def shape(g, n=240):
            """The wave of the sketch, whose crests grow faster than the ceiling rises. Its troughs are drawn shallow, so they stay above the axis."""
            u = np.linspace(0, 1, n); xx = wx0 - 3.0 + u * (wx1 - wx0 + 3.0); sn = np.sin(u * 46)
            return xx, z0 + (0.06 + 2.2 * u ** 2.2) * g * np.where(sn > 0, sn, 0.35 * sn)
        def wave():
            xx, yy = shape(grow.get_value())
            return VMobject(color=RED_, stroke_width=3, stroke_opacity=show.get_value()).set_points_smoothly([np.array([x, y, 0]) for x, y in zip(xx, yy)])
        wv = always_redraw(wave); self.remove(dcurve); self.add(wv)
        self.do(275.0, grow.animate.set_value(0.5), run_time=1.8)
        # ---- 277.4  the proof measures the difference with a weight that is concentrated on one window
        spot = Rectangle(width=wx1 - wx0, height=3.1, stroke_color=INK, stroke_width=2.5, fill_color=INK, fill_opacity=0.05).move_to(np.array([(wx0 + wx1) / 2, -1.0, 0]))
        shade = Rectangle(width=wx0 - 0.05 - (L - 0.05), height=3.1, stroke_width=0, fill_color=BG, fill_opacity=0.8).move_to(np.array([wx0 - 0.05, -1.0, 0]), aligned_edge=RIGHT)
        self.free += [spot, shade]
        wt = T("the weight rests on one window", S_SMALL, INK, SEMIBOLD).move_to(np.array([R, 0.9, 0]), aligned_edge=RIGHT)
        self.do(277.4, FadeIn(spot), FadeIn(wt), FadeOut(lan), run_time=0.8)
        self.do(282.0, FadeIn(shade), run_time=0.8)
        # ---- 285.6  a wave that outgrows the ceiling would show there
        self.do(285.6, grow.animate.set_value(1.0), run_time=1.6)
        # the crests that stand above the ceiling of the window are marked
        xx, yy = shape(1.0, 2400); s0, s1 = seg.get_start(), seg.get_end()
        cy = s0[1] + (s1[1] - s0[1]) * (xx - s0[0]) / (s1[0] - s0[0])
        tops = [i for i in range(1, len(xx) - 1) if yy[i] > yy[i - 1] and yy[i] >= yy[i + 1] and xx[i] >= wx0 and yy[i] > cy[i] + 0.05]
        assert len(tops) >= 2, len(tops)
        over = VGroup(*[Dot(np.array([xx[i], yy[i], 0]), radius=0.09, color=RED_) for i in tops])
        ol = T("above the ceiling", S_SMALL, RED_, SEMIBOLD).move_to(np.array([wx0 + 0.25, 0.22, 0]), aligned_edge=LEFT)
        for d_ in over:
            d_._free = True
        self.play(LaggedStart(*[FadeIn(d_, scale=3) for d_ in over], lag_ratio=0.3), FadeIn(ol), Flash(over[0], color=RED_, flash_radius=0.4, line_length=0.2), run_time=0.8)
        # ---- 288.4  so a ceiling on the windows alone rules out such a zero
        cross = VGroup(Line(bad.get_center() + UL * 0.2, bad.get_center() + DR * 0.2, color=INK, stroke_width=5), Line(bad.get_center() + UR * 0.2, bad.get_center() + DL * 0.2, color=INK, stroke_width=5))
        out = lines("a ceiling on the windows", "rules out such a zero", size=S_SMALL, color=GREEN_, weight=SEMIBOLD).next_to(ms, RIGHT, buff=0.3)
        self.do(288.4, FadeOut(shade, zl, over, ol), show.animate.set_value(0.0), Create(cross), run_time=1.0); self.play(FadeIn(out), run_time=0.5)

        # ---- 291.8  the proof reaches the ceiling under conditions, and the rest of the route is about those conditions
        self.at(291.6)
        self.remove(wv); self.play(FadeOut(world, spot, wt, ms, mm, bad, cross, out, sk, title4, rm, zl0), run_time=0.6); self.remove(ml, mr)
        title5 = head("The ceiling holds under conditions")
        rmap = route_map(1, 1, 0.9).move_to(np.array([0, -0.7, 0])); rmap.scale_to_fit_width(12.4)
        self.play(FadeIn(title5), FadeIn(rmap), run_time=0.6)
        rest = T("the rest of the route is about those conditions", S_LABEL, SOFT).next_to(rmap, DOWN, buff=0.55)
        self.do(294.2, FadeIn(rest), LaggedStart(*[Indicate(set_alpha(rmap[0][i], 1.0), color=ORANGE_, scale_factor=1.2) for i in range(1, 6)], lag_ratio=0.25), run_time=2.4)
        self.at(297.39)
