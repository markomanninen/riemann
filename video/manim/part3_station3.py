"""Station 3 of Part 3, from the prime sums of characters to primes in classes.

Narration 457.95 to 544.68 s. The example uses the four classes of 5 and the primes up to 100,
each prime weighted by its logarithm. The four characters of those classes have the prime sums
that the table shows, and combined with their values at one class they give four times the sum
over the primes of that class, which the scene computes. The subgroup of the example is the pair
of classes 1 and 4. The picture of the m lifts is a drawing of the statement, with heights chosen
for the picture.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403

CL = {1: BLUE_, 2: PURPLE_, 3: TEAL_, 4: ORANGE_}
CHI = [{1: 1, 2: 1, 3: 1, 4: 1}, {1: 1, 2: 1j, 3: -1j, 4: -1}, {1: 1, 2: -1, 3: -1, 4: 1}, {1: 1, 2: -1j, 3: 1j, 4: -1}]
P = [p for p in primes_from(2, 25) if p != 5]  # the primes up to 100 without 5


def prime_sum(k, n=len(P), a=1):
    """The prime sum of character k over the first n primes, times its coefficient for the class a."""
    return np.conj(CHI[k][a]) * sum(CHI[k][p % 5] * np.log(p) for p in P[:n])


def class_sum(a):
    return sum(np.log(p) for p in P if p % 5 == a)


for a_ in (1, 2, 3, 4):  # the identity of the example, checked before anything is drawn
    assert abs(sum(prime_sum(k, a=a_) for k in range(4)) - 4 * class_sum(a_)) < 1e-9


class Station3(Timed):
    START = 457.95

    def construct(self):
        self.header(3); L = self.left; R = config.frame_width / 2 - 0.5; self.free = []
        self.name_station(2, 460.6)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        def note(s):
            return T(s, S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        # ---- 458.0  the card of the station
        big = pic_classes(2.3).move_to(np.array([L + 1.9, -0.5, 0]))
        st = kicker("Station 3 of 6").move_to(np.array([L + 4.4, 0.0, 0]), aligned_edge=LEFT)
        name = H("Primes in classes", 54).next_to(st, DOWN, buff=0.3, aligned_edge=LEFT)
        self.do(458.0, FadeIn(big[1]), FadeIn(st), FadeIn(name, shift=UP * 0.15), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(sq, shift=DOWN * 0.7) for col in big.parts["cols"] for sq in col], lag_ratio=0.08), run_time=1.2)

        # ---- 460.1  the station of the auxiliary field gave each character a prime sum
        self.at(459.8); self.play(FadeOut(big, st, name), run_time=0.4)
        title = head("From characters to primes in classes"); self.play(FadeIn(title), run_time=0.4)
        y0, dy = 0.35, 0.7; xd, dx = L + 1.25, 0.6; xr, xi = L + 4.55, L + 5.95
        heads = VGroup()
        for i, c in enumerate((1, 2, 3, 4)):
            sq = RoundedRectangle(width=0.46, height=0.46, corner_radius=0.08, stroke_width=0, fill_color=CL[c], fill_opacity=0.9)
            heads.add(VGroup(sq, T(str(c), S_MIN, BG, SEMIBOLD).move_to(sq)).move_to(np.array([xd + i * dx, y0 + 0.75, 0])))
        rows = VGroup()
        for k in range(4):
            lab = MathTex(rf"\chi_{k}", font_size=34, color=INK).move_to(np.array([L + 0.3, y0 - k * dy, 0]))
            ds = VGroup(*[dial(complex(CHI[k][c]), 0.19, CL[c]).move_to(np.array([xd + i * dx, y0 - k * dy, 0])) for i, c in enumerate((1, 2, 3, 4))])
            rows.add(VGroup(lab, ds))
        tl = T("four characters, with their values on the classes of 5", S_SMALL, SOFT).move_to(np.array([L, 1.7, 0]), aligned_edge=LEFT)
        self.do(460.3, FadeIn(tl), LaggedStart(*[FadeIn(h, shift=DOWN * 0.1) for h in heads], lag_ratio=0.1),
                LaggedStart(*[FadeIn(r_, shift=RIGHT * 0.15) for r_ in rows], lag_ratio=0.15), run_time=1.0)
        n = ValueTracker(0); blend = ValueTracker(0)  # the primes added so far, and the turn from class 1 to class 4
        def value(k):
            return (1 - blend.get_value()) * prime_sum(k, int(n.get_value()), 1) + blend.get_value() * prime_sum(k, int(n.get_value()), 4)
        vals = VGroup()
        for k in range(4):
            y = y0 - k * dy
            re = DecimalNumber(0, num_decimal_places=2, font_size=30, color=INK, edge_to_fix=RIGHT)
            re.add_updater(lambda m, k=k, y=y: m.set_value(value(k).real).move_to(np.array([xr, y, 0]), aligned_edge=RIGHT))
            g = VGroup(re)
            if k in (1, 3):
                im = DecimalNumber(0, num_decimal_places=2, include_sign=True, font_size=30, color=INK, edge_to_fix=RIGHT)
                im.add_updater(lambda m, k=k, y=y: m.set_value(value(k).imag).move_to(np.array([xi - 0.25, y, 0]), aligned_edge=RIGHT))
                g.add(im, MathTex("i", font_size=30, color=INK).move_to(np.array([xi, y, 0])))
            vals.add(g)
        for g in vals:
            for m in g:
                m.update()
        pw = T("prime", S_MIN, MUTED).move_to(np.array([L + 3.75, y0 + 0.75, 0]))
        pn = Integer(P[0], font_size=30, color=BLUE_, edge_to_fix=LEFT)
        pn.add_updater(lambda m: m.set_value(P[min(len(P) - 1, max(0, int(n.get_value()) - 1))]).move_to(np.array([L + 4.3, y0 + 0.75, 0]), aligned_edge=LEFT))
        pn.update()
        ex = note("An example. The classes of 5 and the primes up to 100, each prime weighted by its logarithm.")
        self.play(FadeIn(vals), FadeIn(pw), FadeIn(pn), FadeIn(ex), run_time=0.4)
        self.play(n.animate.set_value(len(P)), run_time=2.6, rate_func=linear)
        # ---- 464.8  these prime sums, combined over all characters
        band = RoundedRectangle(width=0.54, height=4 * dy - 0.04, corner_radius=0.12, color=CL[1], stroke_width=2.5).move_to(np.array([xd, y0 - 1.5 * dy, 0]))
        self.free.append(band)
        sumline = Line(np.array([L + 2.8, y0 - 3 * dy - 0.43, 0]), np.array([xi + 0.15, y0 - 3 * dy - 0.43, 0]), color=AXIS, stroke_width=2)
        def total(a, places):
            t = MathTex(f"{4 * class_sum(a):.{places}f}", r"\ =\ 4\times", f"{class_sum(a):.{places}f}", font_size=30, color=INK)
            t[2].set_color(CL[a]); return t.move_to(np.array([L + 2.8, y0 - 3 * dy - 0.85, 0]), aligned_edge=LEFT)
        def combined(a):
            return T(f"combined for class {a}", S_SMALL, CL[a]).move_to(np.array([L, y0 - 3 * dy - 0.85, 0]), aligned_edge=LEFT)
        tot = total(1, 2); lab = combined(1)
        self.do(464.8, FadeOut(pw), FadeOut(pn), Create(band), FadeIn(lab), run_time=0.6)
        self.play(Create(sumline), run_time=0.4)
        self.play(*[ReplacementTransform(g[0].copy().clear_updaters(), tot[0]) for g in vals], run_time=1.0)
        self.play(Write(tot[1]), Write(tot[2]), run_time=0.8)
        # ---- 469.3  equal one weighted sum over the primes of certain classes
        xc = {1: 1.62, 2: 2.92, 3: 4.22, 4: 5.52}; base = -2.45; count = {1: 0, 2: 0, 3: 0, 4: 0}
        chips = {1: VGroup(), 2: VGroup(), 3: VGroup(), 4: VGroup()}; order = []
        for p in P:
            c = p % 5
            sq = RoundedRectangle(width=0.86, height=0.46, corner_radius=0.08, stroke_width=0, fill_color=CL[c], fill_opacity=0.9)
            chip = VGroup(sq, T(str(p), S_MIN, BG, SEMIBOLD).move_to(sq)).move_to(np.array([xc[c], base + 0.23 + count[c] * 0.51, 0]))
            count[c] += 1; chips[c].add(chip); order.append(chip)
        feet = VGroup(*[T(f"class {c}", S_MIN, CL[c]).move_to(np.array([xc[c], base - 0.3, 0])) for c in (1, 2, 3, 4)])
        tr = T("the primes up to 100, by their class", S_SMALL, SOFT).move_to(np.array([xc[1] - 0.43, 1.7, 0]), aligned_edge=LEFT)
        def csum(a, places):
            return MathTex(f"{class_sum(a):.{places}f}", font_size=30, color=CL[a]).move_to(np.array([xc[a], chips[a].get_top()[1] + 0.32, 0]))
        self.do(469.3, FadeIn(tr), FadeIn(feet), LaggedStart(*[FadeIn(c, shift=DOWN * 0.9) for c in order], lag_ratio=0.07), run_time=2.2)
        s1 = csum(1, 2)
        self.play(*[light(chips[c], 1.0, 0.3) for c in (2, 3, 4)], *[light(feet[c - 1], 1.0, 0.45) for c in (2, 3, 4)], FadeIn(s1, shift=UP * 0.1), run_time=0.7)
        self.play(Indicate(tot[2], color=CL[1], scale_factor=1.25), Indicate(s1, color=CL[1], scale_factor=1.25), run_time=0.9)

        # ---- 474.3  each prime enters with a weight that never falls below zero
        for g in vals:
            for m in g:
                m.clear_updaters()
        example = VGroup(tl, heads, rows, vals, band, sumline, tot, lab, tr, feet, s1, *[chips[c] for c in (1, 2, 3, 4)])
        self.at(473.9); self.play(FadeOut(example), FadeOut(ex), FadeOut(title), run_time=0.4)
        title_b = head("A weight that never falls below zero")
        fA = MathTex(r"A\ =\ \sum_{p}\ 2\log p\ \sum_{i}\ ", r"\max\!\Big(\frac{a}{p^{\,i}} - w,\ 0\Big)", font_size=34, color=INK).move_to(np.array([L, 1.35, 0]), aligned_edge=LEFT)
        ax = Axes(x_range=[0, 50, 10], y_range=[0, 6, 1], x_length=8.6, y_length=3.0, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False))
        ax.move_to(np.array([L + 0.4, -1.12, 0]), aligned_edge=LEFT)
        def wt(p): return max(12 / p - 0.4, 0.0)
        curve = ax.plot(wt, x_range=[2, 50, 0.25], color=BLUE_, stroke_width=3, use_smoothing=False)
        small = primes_from(2, 15)
        stems = VGroup(*[Line(ax.c2p(p, 0), ax.c2p(p, wt(p)), color=BLUE_, stroke_width=3) for p in small if wt(p) > 0])
        dots = VGroup(*[Dot(ax.c2p(p, wt(p)), radius=0.07, color=BLUE_ if wt(p) > 0 else MUTED) for p in small])
        xl = VGroup(*[T(str(v), S_MIN, MUTED).move_to(ax.c2p(v, 0) + DOWN * 0.3) for v in (10, 20, 30, 40, 50)])
        xn = T("the primes p", S_MIN, MUTED).move_to(np.array([ax.get_right()[0] + 0.3, ax.c2p(0, 0)[1], 0]), aligned_edge=LEFT)
        self.play(FadeIn(title_b), run_time=0.3)
        self.do(474.3, Write(fA), Create(ax), FadeIn(xl), FadeIn(xn), run_time=0.8)
        self.play(Create(curve), fA[1].animate.set_color(BLUE_), run_time=0.9)
        self.play(LaggedStart(*[Create(s_) for s_ in stems], lag_ratio=0.1), LaggedStart(*[FadeIn(d_, scale=2.5) for d_ in dots], lag_ratio=0.08), run_time=1.2)
        zero = T("beyond p = a / w the weight is 0", S_SMALL, SOFT).move_to(ax.c2p(40, 1.9))
        self.play(FadeIn(zero), *[Indicate(d_, color=INK, scale_factor=1.8) for d_ in dots if d_.get_y() < ax.c2p(0, 0.01)[1]], run_time=0.7)
        # ---- 477.5  so the sum adds weights where a count would add ones
        one = DashedLine(ax.c2p(0, 1), ax.c2p(50, 1), color=MUTED, stroke_width=2, dash_length=0.1)
        ones = VGroup(*[Dot(ax.c2p(p, 1), radius=0.05, color=SOFT) for p in small])
        wl = lines("each prime adds", "its weight on the curve", size=S_SMALL, color=BLUE_).move_to(np.array([2.9, -0.5, 0]), aligned_edge=LEFT)
        ol = lines("a count would add", "1 for every prime", size=S_SMALL, color=SOFT).move_to(np.array([2.9, -1.75, 0]), aligned_edge=LEFT)
        self.do(477.5, FadeIn(wl), run_time=0.4)
        self.do(478.6, Create(one), LaggedStart(*[FadeIn(o) for o in ones], lag_ratio=0.06), FadeIn(ol), run_time=1.0)
        ex2 = note("An example with a = 12 and w = 0.4, for the first power of every prime.")
        self.play(FadeIn(ex2), run_time=0.3)

        # ---- 480.7  this is an exact identity with finitely many terms
        hinge = VGroup(fA, ax, curve, stems, dots, xl, xn, zero, one, ones, wl, ol)
        self.at(480.3); self.play(FadeOut(hinge), FadeOut(ex2), FadeOut(title_b), run_time=0.4)
        title_c = head("An exact identity with finitely many terms")
        self.play(FadeIn(example), FadeIn(title_c), FadeIn(ex), run_time=0.5)
        tot4 = total(1, 4); s14 = csum(1, 4)
        self.do(481.4, Transform(tot, tot4), Transform(s1, s14), run_time=0.8)
        self.play(Indicate(tot[2], color=CL[1], scale_factor=1.2), Indicate(s1, color=CL[1], scale_factor=1.2), run_time=0.8)
        # ---- 484.0  classes of primes on one side and characters on the other
        for k in range(4):
            y = y0 - k * dy
            vals[k][0].add_updater(lambda m, k=k, y=y: m.set_value(value(k).real).move_to(np.array([xr, y, 0]), aligned_edge=RIGHT))
            if k in (1, 3):
                vals[k][1].add_updater(lambda m, k=k, y=y: m.set_value(value(k).imag).move_to(np.array([xi - 0.25, y, 0]), aligned_edge=RIGHT))
        s4 = csum(4, 4)
        self.do(484.0, band.animate.move_to(np.array([xd + 3 * dx, y0 - 1.5 * dy, 0])).set_color(CL[4]), blend.animate.set_value(1), Transform(lab, combined(4)),
                Transform(tot, total(4, 4)), light(chips[1], 1.0, 0.3), light(feet[0], 1.0, 0.45), light(chips[4], 0.3, 1.0), light(feet[3], 0.45, 1.0),
                FadeOut(s1), FadeIn(s4, shift=UP * 0.1), run_time=1.2)
        self.play(Indicate(tot[2], color=CL[4], scale_factor=1.2), Indicate(s4, color=CL[4], scale_factor=1.2), run_time=0.8)
        for g in vals:
            for m in g:
                m.clear_updaters()

        # ---- 487.4  the proof then adds this up over a subgroup
        table = VGroup(heads, rows)
        self.at(486.7); self.play(FadeOut(tl, vals, band, sumline, tot, lab, tr, feet, s4, *[chips[c] for c in (1, 2, 3, 4)], ex, title_c), run_time=0.4)
        title_d = head("Adding up over a subgroup")
        self.play(table.animate.scale(1.3, about_point=np.array([L, heads.get_top()[1], 0])), FadeIn(title_d), run_time=0.6)
        xt = -1.3
        sg = T("a subgroup, the classes 1 and 4", S_LABEL, INK).move_to(np.array([xt, heads.get_y(), 0]), aligned_edge=LEFT)
        rings = VGroup(*[SurroundingRectangle(heads[i], color=INK, stroke_width=2.5, buff=0.09, corner_radius=0.1) for i in (0, 3)])
        dim = [heads[1], heads[2]] + [rows[k][1][i] for k in range(4) for i in (1, 2)]
        self.do(487.4, Create(rings), FadeIn(sg), *[light(m, 1.0, 0.25) for m in dim], run_time=0.8)
        # ---- 491.0  closed under combining its members
        def chipnum(c):
            sq = RoundedRectangle(width=0.46, height=0.46, corner_radius=0.08, stroke_width=0, fill_color=CL[c], fill_opacity=0.9)
            return VGroup(sq, T(str(c), S_MIN, BG, SEMIBOLD).move_to(sq))
        closure = VGroup()
        for j, (u, v, mid) in enumerate([(1, 1, r"=\ 1"), (1, 4, r"=\ 4"), (4, 4, r"=\ 16\ =\ 3\cdot 5 + 1")]):
            row = VGroup(chipnum(u), MathTex(r"\times", font_size=34, color=INK), chipnum(v), MathTex(mid, font_size=34, color=INK), MathTex(r"\rightarrow", font_size=34, color=SOFT), chipnum(u * v % 5)).arrange(RIGHT, buff=0.25)
            closure.add(row.move_to(np.array([xt, -0.35 - j * 0.8, 0]), aligned_edge=LEFT))
        cl2 = T("combining two members gives a member again", S_SMALL, SOFT).move_to(np.array([xt, -2.75, 0]), aligned_edge=LEFT)
        # The three products and the line under them come in one sweep while the narrator still names the subgroup, so the finished picture stands for four seconds.
        self.do(489.0, LaggedStart(*[FadeIn(r_, shift=RIGHT * 0.2) for r_ in closure], lag_ratio=0.12), FadeIn(cl2), run_time=0.8)
        self.do(491.0, Indicate(cl2, color=INK, scale_factor=1.03), run_time=0.9)
        # ---- 494.3  a character with more than one value on that part cancels, and a character with a single value stays
        self.at(493.9); self.play(FadeOut(closure), FadeOut(cl2), run_time=0.4)
        x0 = xt + 0.1; un = 0.95
        def tip(a, b, c):
            return Arrow(np.array(a), np.array(b), color=c, stroke_width=6, buff=0, max_tip_length_to_length_ratio=0.28, max_stroke_width_to_length_ratio=20)
        made = VGroup()
        for when, ks in ((494.3, (1, 3)), (498.0, (0, 2))):
            anims, after = [], []
            for k in ks:
                y = rows[k][1].get_y(); same = k in (0, 2)
                a1 = tip([x0, y + (0 if same else 0.1), 0], [x0 + un, y + (0 if same else 0.1), 0], CL[1])
                a2 = tip([x0 + un, y, 0], [x0 + 2 * un, y, 0], CL[4]) if same else tip([x0 + un, y - 0.1, 0], [x0, y - 0.1, 0], CL[4])
                res = MathTex(r"=\ 2" if same else r"=\ 0", font_size=36, color=INK if same else MUTED).move_to(np.array([x0 + 2 * un + 0.3, y, 0]), aligned_edge=LEFT)
                say = T("a single value, it stays" if same else "two values, it cancels", S_SMALL, INK if same else MUTED).move_to(np.array([x0 + 2 * un + 1.3, y, 0]), aligned_edge=LEFT)
                anims += [ReplacementTransform(rows[k][1][0][1].copy(), a1), ReplacementTransform(rows[k][1][3][1].copy(), a2)]
                after += [FadeIn(res), FadeIn(say)] + ([] if same else [light(rows[k][0], 1.0, 0.3), light(rows[k][1][0], 1.0, 0.3), light(rows[k][1][3], 1.0, 0.3), light(a1, 1.0, 0.35), light(a2, 1.0, 0.35)])
                made.add(a1, a2, res, say)
            self.do(when, *anims, run_time=1.2)
            self.play(*after, run_time=0.8)

        # ---- 502.9  some unwanted characters stay right there beside the wanted ones
        self.at(502.4); self.play(FadeOut(table, rings, sg, made, title_d), run_time=0.4)
        title_e = head("The side of the characters")
        box = RoundedRectangle(width=7.2, height=2.5, corner_radius=0.2, color=AXIS, stroke_width=2.5, fill_color=CARD, fill_opacity=1).move_to(np.array([L + 3.6, -0.55, 0]))
        rng = np.random.default_rng(5)
        ws = VGroup(*[dial(np.exp(1j * a), 0.3, GREEN_) for a in rng.random(4) * TAU]).arrange(RIGHT, buff=0.3)
        us = VGroup(*[dial(np.exp(1j * a), 0.3, RED_) for a in rng.random(3) * TAU]).arrange(RIGHT, buff=0.3)
        for u in us:
            u[0].set_stroke(RED_, 2.5)
        VGroup(ws, us).arrange(RIGHT, buff=0.7).move_to(box.get_center() + UP * 0.25)
        wlab = T("wanted", S_SMALL, GREEN_).next_to(ws, DOWN, buff=0.3); ulab = T("unwanted that stay", S_SMALL, RED_).next_to(us, DOWN, buff=0.3)
        self.play(FadeIn(title_e), Create(box), LaggedStart(*[FadeIn(w, scale=0.5) for w in ws], lag_ratio=0.1), FadeIn(wlab), run_time=0.7)
        self.inside(box, ws, us, wlab, ulab, what="box of the side of the characters")
        self.do(503.4, LaggedStart(*[FadeIn(u, scale=2.0) for u in us], lag_ratio=0.2), FadeIn(ulab), run_time=1.0)
        self.play(*[Rotate(u[1], angle=TAU, about_point=u[0].get_center()) for u in us], run_time=1.2)
        # ---- 505.8  and the station of the exponent deals with them
        six = self.route[0][5]
        tag = us.copy()
        self.do(505.8, tag.animate.scale(0.22).move_to(six.get_center() + DOWN * 0.62), light(six), run_time=1.4)
        tl6 = T("for station 6", S_MIN, RED_).next_to(tag, DOWN, buff=0.16).align_to(self.route, RIGHT)
        self.play(FadeIn(tl6), run_time=0.4)
        self.do(508.0, light(six, 1.0, 0.32), run_time=0.5)

        # ---- 509.1  from here on m is the number of lifts in the chain
        def token(w=0.8, h=0.2):
            g = VGroup(Rectangle(width=w * 0.62, height=h, stroke_width=0, fill_color=GREEN_, fill_opacity=0.95), Rectangle(width=w * 0.38, height=h, stroke_width=0, fill_color=RED_, fill_opacity=0.95)).arrange(RIGHT, buff=0)
            return g
        xs = [L + 1.3 + 1.4 * j for j in (0, 1, 2, 4)]; names = ["1", "2", "3", "m"]; yb = 0.95; floor = -2.2
        K0 = token(1.6, 0.4).move_to(np.array([L + 1.2, -0.3, 0])); Kl = MathTex("K", font_size=40, color=INK).next_to(K0, RIGHT, buff=0.3)
        Kt = T("the side of the characters", S_SMALL, SOFT).next_to(K0, DOWN, buff=0.3, aligned_edge=LEFT)
        self.at(508.6); self.play(FadeOut(title_e, wlab, ulab, tag, tl6), ReplacementTransform(VGroup(box, ws, us), K0), run_time=0.5)
        title_f = head("One weighted sum for each lift")
        self.play(FadeIn(title_f), FadeIn(Kl), FadeIn(Kt), run_time=0.4)
        boxes = VGroup(*[VGroup(Square(0.62, color=PURPLE_, stroke_width=3, fill_color=CARD, fill_opacity=1), T(nm, S_SMALL, INK, SEMIBOLD)).move_to(np.array([x, yb, 0])) for x, nm in zip(xs, names)])
        links = VGroup(*[Line(boxes[j].get_right(), boxes[j + 1].get_left(), color=ORANGE_, stroke_width=3) for j in range(2)])
        gapx = (xs[2] + xs[3]) / 2
        dots3 = VGroup(*[Dot(np.array([gapx + d_, yb, 0]), radius=0.04, color=ORANGE_) for d_ in (-0.2, 0, 0.2)])
        links.add(Line(boxes[2].get_right(), np.array([gapx - 0.36, yb, 0]), color=ORANGE_, stroke_width=3), Line(np.array([gapx + 0.36, yb, 0]), boxes[3].get_left(), color=ORANGE_, stroke_width=3))
        br = BraceBetweenPoints(boxes[0].get_corner(UL) + UP * 0.08, boxes[3].get_corner(UR) + UP * 0.08, direction=UP, color=PURPLE_)
        bl = T("m lifts in the chain", S_SMALL, PURPLE_).next_to(br, RIGHT, buff=0.3).shift(UP * 0.05)
        self.do(509.1, K0.animate.scale(0.5).move_to(np.array([xs[0], floor - 0.45, 0])), FadeOut(Kt), Kl.animate.scale(0.75).move_to(np.array([L + 0.25, floor - 0.45, 0])), run_time=0.7)
        self.play(LaggedStart(FadeIn(boxes[0], scale=0.6), Create(links[0]), FadeIn(boxes[1], scale=0.6), Create(links[1]), FadeIn(boxes[2], scale=0.6), Create(links[2]), FadeIn(dots3), Create(links[3]), FadeIn(boxes[3], scale=0.6), lag_ratio=0.5), run_time=2.2)
        self.play(GrowFromCenter(br), FadeIn(bl), run_time=0.6)
        # ---- 513.7  one weighted sum over primes for each of the m lifts, each with its own weights and its own main term
        hA = [1.75, 2.0, 1.55, 1.9]; hM = [1.48, 1.72, 1.3, 1.57]; bw = 0.8
        barsM = VGroup(*[Rectangle(width=bw, height=m_, stroke_width=0, fill_color="#1F5566", fill_opacity=1).move_to(np.array([x, floor + m_ / 2, 0])) for x, m_ in zip(xs, hM)])
        barsE = VGroup(*[Rectangle(width=bw, height=a_ - m_, stroke_width=0, fill_color=BLUE_, fill_opacity=0.95).move_to(np.array([x, floor + m_ + (a_ - m_) / 2, 0])) for x, a_, m_ in zip(xs, hA, hM)])
        barsA = VGroup(*[Rectangle(width=bw, height=a_, stroke_width=0, fill_color=BLUE_, fill_opacity=0.95).move_to(np.array([x, floor + a_ / 2, 0])) for x, a_ in zip(xs, hA)])
        labA = VGroup(*[MathTex(rf"A_{nm}", font_size=32, color=BLUE_).move_to(np.array([x, floor + a_ + 0.3, 0])) for x, a_, nm in zip(xs, hA, names)])
        ground = Line(np.array([xs[0] - 0.75, floor, 0]), np.array([xs[3] + 0.75, floor, 0]), color=AXIS, stroke_width=2)
        self.free += list(barsA) + list(barsM) + list(barsE) + [ground]
        self.do(513.7, Create(ground), LaggedStart(*[GrowFromEdge(b_, DOWN) for b_ in barsA], lag_ratio=0.25), run_time=1.8)
        self.play(LaggedStart(*[FadeIn(l_, shift=UP * 0.1) for l_ in labA], lag_ratio=0.2), run_time=0.8)
        labM = VGroup(*[MathTex(rf"M_{nm}", font_size=30, color=INK).move_to(b_) for b_, nm in zip(barsM, names)])
        self.do(517.8, LaggedStart(*[GrowFromEdge(b_, DOWN) for b_ in barsM], lag_ratio=0.25), run_time=1.6)
        self.remove(*barsA); self.add(barsE)  # from here on a bar is its main term with the excess on top
        self.play(LaggedStart(*[FadeIn(l_) for l_ in labM], lag_ratio=0.2), run_time=0.7)
        # ---- 521.1  while the side of the characters is the exact same for every lift
        toks = VGroup(K0, *[token(0.8, 0.2).move_to(np.array([x, floor - 0.45, 0])) for x in xs[1:]])
        self.do(521.1, LaggedStart(*[TransformFromCopy(K0, t_, path_arc=-0.6) for t_ in toks[1:]], lag_ratio=0.3), run_time=1.8)
        self.play(*[Indicate(t_, color=INK, scale_factor=1.25) for t_ in toks], run_time=0.7)

        # ---- 523.9  the m sums together, minus their m main terms, are at least m times the side of the characters
        sc = 1.6; xe, xk = 3.3, 5.5; tw = 0.9
        f3 = MathTex(r"m\cdot K\ \leq\ \sum_{j=1}^{m}\,(A_j - M_j)\ +\ \frac{2\,m\,b}{x}", font_size=32, color=INK).move_to(np.array([R, 0.8, 0]), aligned_edge=RIGHT)
        tg, yy = [], floor
        for a_, m_ in zip(hA, hM):
            hh = (a_ - m_) * sc; tg.append(Rectangle(width=tw, height=hh, stroke_color=BG, stroke_width=1.5, fill_color=BLUE_, fill_opacity=0.95).move_to(np.array([xe, yy + hh / 2, 0]))); yy += hh
        topE = yy
        ground2 = Line(np.array([xe - 0.75, floor, 0]), np.array([xk + 0.75, floor, 0]), color=AXIS, stroke_width=2)
        le = MathTex(r"\sum_j\,(A_j - M_j)", font_size=30, color=BLUE_).move_to(np.array([xe, floor - 0.5, 0]))
        self.free += tg + [ground2]
        self.do(523.9, Create(ground2), *[ReplacementTransform(b_, t_) for b_, t_ in zip(barsE, tg)], FadeOut(labA), run_time=1.4)
        self.play(*[light(m_, 1.0, 0.3) for m_ in list(barsM) + list(labM)], FadeIn(le), run_time=0.7)
        tk, yy = [], floor
        for _ in xs:
            t_ = token(tw, 0.2 * sc).move_to(np.array([xk, yy + 0.1 * sc, 0])); tk.append(t_); yy += 0.2 * sc
        topK = yy
        lk = MathTex(r"m\cdot K", font_size=30, color=INK).move_to(np.array([xk, floor - 0.5, 0]))
        ge = MathTex(r"\geq", font_size=48, color=INK).move_to(np.array([(xe + xk) / 2, floor + 0.7, 0]))
        self.free += [m_ for t_ in tk for m_ in t_]
        self.do(527.6, *[ReplacementTransform(t_.copy(), k_) for t_, k_ in zip(toks, tk)], FadeIn(lk), run_time=1.3)
        self.play(FadeIn(ge, scale=1.5), Write(f3), run_time=0.9)
        # ---- 529.9  up to a small term
        sm = Rectangle(width=tw, height=0.1, stroke_width=0, fill_color=SOFT, fill_opacity=0.9).move_to(np.array([xe, topE + 0.05, 0]))
        sml = T("a small term", S_MIN, SOFT).move_to(np.array([xe - tw / 2 - 0.25, topE + 0.05, 0]), aligned_edge=RIGHT)
        self.free.append(sm)
        self.do(529.9, FadeIn(sm, shift=DOWN * 0.2), FadeIn(sml), run_time=0.6)
        # ---- 531.4  a bound from above on the m sums is therefore a bound from above on m copies of the side of the characters
        cap = Line(np.array([xe - 0.7, topE + 0.1, 0]), np.array([xe + 0.7, topE + 0.1, 0]), color=ORANGE_, stroke_width=5)
        capl = T("a bound from above", S_SMALL, ORANGE_).move_to(np.array([xe + 0.85, topE + 0.36, 0]), aligned_edge=LEFT)
        self.do(531.6, FadeIn(cap, shift=DOWN * 0.7), FadeOut(sml), run_time=0.8)
        self.play(FadeIn(capl), run_time=0.4)
        cap2 = Line(np.array([xe - 0.7, topE + 0.1, 0]), np.array([xk + 0.7, topE + 0.1, 0]), color=ORANGE_, stroke_width=5)
        self.do(534.0, Transform(cap, cap2), run_time=0.9)
        self.play(*[Indicate(k_, color=INK, scale_factor=1.12) for k_ in tk], run_time=0.8)
        # ---- 537.4  how far can these weighted sums over primes exceed their main terms
        self.at(537.0); self.play(FadeOut(f3, ge, cap, capl, lk, *tk), run_time=0.5)
        qa = DoubleArrow(np.array([xe + tw / 2 + 0.35, floor, 0]), np.array([xe + tw / 2 + 0.35, topE + 0.1, 0]), color=ORANGE_, stroke_width=5, buff=0, max_tip_length_to_length_ratio=0.12)
        qm = H("?", 96, ORANGE_).move_to(np.array([xe + tw / 2 + 1.1, (floor + topE) / 2, 0]))
        qt = lines("How far can the m sums", "exceed their main terms?", size=S_LABEL, color=INK).move_to(np.array([xe - 0.45, 0.85, 0]), aligned_edge=LEFT)
        self.do(537.4, GrowFromCenter(qa), FadeIn(qt), run_time=0.9)
        self.play(FadeIn(qm, scale=1.6), run_time=0.6)
        self.play(*[Indicate(t_, color=INK, scale_factor=1.06) for t_ in tg], run_time=1.0)
        four = self.route[0][3]
        self.do(541.6, light(four), run_time=0.8)
        self.play(Indicate(four, color=ORANGE_, scale_factor=1.4), run_time=0.9)
        self.at(544.68)
