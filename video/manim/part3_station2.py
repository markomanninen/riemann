"""Station 2 of Part 3, the auxiliary field, its two primes and its characters.

Narration 297.39 to 361.75 s. The two primes of the example are 11 and 263. They satisfy the three
conditions that the script shows on the screen, since 11 leaves 3 when divided by 8, 263 leaves 7
when divided by 16, and 264 is 24 times 11. The character of the example is a character modulo 5,
and the walks are the sums of quadratic characters of primes above one million at the first 200
primes.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403

N = 200
ELLS = primes_from(3, N)


def walk(p):
    return np.concatenate([[0], np.cumsum([legendre(l, p) for l in ELLS])])


class Station2(Timed):
    START = 297.39

    def construct(self):
        self.header(2); L = self.left; R = config.frame_width / 2 - 0.5
        self.name_station(3, 331.0); self.name_station(1, 346.2)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        # ---- 297.5  the card of the station
        big = pic_field(2.3).move_to(np.array([L + 1.9, -0.5, 0]))
        st = kicker("Station 2 of 6").move_to(np.array([L + 4.4, 0.0, 0]), aligned_edge=LEFT)
        name = H("An auxiliary field", 54).next_to(st, DOWN, buff=0.3, aligned_edge=LEFT)
        self.do(297.45, Create(big.parts["ring"]), FadeIn(big.parts["outer"]), FadeIn(st), FadeIn(name, shift=UP * 0.15), run_time=0.7)
        self.play(Create(big.parts["inner"]), FadeIn(big.parts["core"], scale=2.0), run_time=0.8)

        # ---- 299.1  the field comes with two very large primes q and d, and d plus one is divisible by q
        title = head("Two very large primes")
        self.at(300.6); self.play(FadeOut(big, st, name), FadeIn(title), run_time=0.5)
        q, d = 11, 263
        lo, hi = 250, 268; unit = 12.6 / (hi - lo); y = -1.2
        def X(n): return L + 0.3 + (n - lo) * unit
        nl = Line(np.array([X(lo) - 0.3, y, 0]), np.array([X(hi) + 0.3, y, 0]), color=AXIS, stroke_width=2.5)
        ticks = VGroup(*[Line(UP * 0.08, DOWN * 0.08, color=AXIS, stroke_width=2).move_to(np.array([X(n), y, 0])) for n in range(lo, hi + 1)])
        nums = VGroup(*[T(str(n), S_MIN, MUTED).move_to(np.array([X(n), y - 0.4, 0])) for n in range(lo, hi + 1, 2)])
        self.play(Create(nl), FadeIn(ticks), FadeIn(nums), run_time=0.8)
        qd = VGroup(MathTex(r"q = 11 \equiv 3\ (\mathrm{mod}\ 8)", font_size=38, color=BLUE_),
                    MathTex(r"d = 263 \equiv 7\ (\mathrm{mod}\ 16)", font_size=38, color=PURPLE_)).arrange(RIGHT, buff=1.0).move_to(np.array([L, 1.4, 0]), aligned_edge=LEFT)
        dd = Dot(np.array([X(d), y, 0]), radius=0.13, color=PURPLE_)
        dl = MathTex(r"d", font_size=36, color=PURPLE_).move_to(np.array([X(d) - 0.42, y + 0.55, 0]))
        self.do(302.6, FadeIn(qd[0]), run_time=0.5); self.do(303.8, FadeIn(qd[1]), FadeIn(dd, scale=2), FadeIn(dl), run_time=0.6)
        # ---- 304.9  d plus one is divisible by q
        mult = [n for n in range(lo, hi + 1) if n % q == 0]
        marks = VGroup(*[Line(np.array([X(n), y - 0.1, 0]), np.array([X(n), y + 0.55, 0]), color=BLUE_, stroke_width=4) for n in mult])
        ml = VGroup(*[T(f"{n // q} × 11", S_MIN, BLUE_).move_to(np.array([X(n), y - 0.88, 0])) for n in mult])
        self.do(304.9, FadeIn(marks), FadeIn(ml), run_time=0.6)
        hop = ArcBetweenPoints(np.array([X(d), y + 0.2, 0]), np.array([X(d + 1), y + 0.2, 0]), angle=-PI * 0.9, color=ORANGE_, stroke_width=4)
        d1 = Dot(np.array([X(d), y, 0]), radius=0.13, color=ORANGE_)
        d1l = MathTex(r"d + 1", font_size=36, color=ORANGE_).move_to(np.array([X(d + 1) + 0.75, y + 0.55, 0]))
        self.play(Create(hop), MoveAlongPath(d1, hop), run_time=0.8)
        self.play(d1.animate.move_to(np.array([X(d + 1), y, 0])), FadeIn(d1l), run_time=0.3)
        f1 = MathTex(r"d + 1 = 264 = 24\cdot 11", font_size=38, color=INK).move_to(np.array([L, 0.55, 0]), aligned_edge=LEFT)
        self.play(Write(f1), Flash(d1, color=BLUE_, flash_radius=0.4), Indicate(ml[-1], color=INK, scale_factor=1.15), run_time=1.0)
        ex = T("An example with small numbers. The primes of the proof are very large.", S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        self.play(FadeIn(ex), run_time=0.4)

        # ---- 309.2  each Dirichlet L-function is built from a rule that gives every whole number a value according to its class
        self.at(308.4); self.play(FadeOut(nl, ticks, nums, qd, dd, dl, marks, ml, hop, d1, d1l, f1, title, ex), run_time=0.5)
        title2 = head("A character"); self.play(FadeIn(title2), run_time=0.4)
        lf = MathTex(r"L(s,\chi)\ =\ \sum_{n\geq 1}\ ", r"\chi(n)", r"\,n^{-s}", font_size=40, color=INK).move_to(np.array([L, 1.2, 0]), aligned_edge=LEFT)
        cols = [MUTED, BLUE_, PURPLE_, TEAL_, ORANGE_]; vals = {0: None, 1: 1 + 0j, 2: 1j, 3: -1j, 4: -1 + 0j}
        n20 = VGroup(); dials = VGroup()
        for n in range(1, 21):
            sq = RoundedRectangle(width=0.58, height=0.58, corner_radius=0.08, stroke_width=0, fill_color=cols[n % 5], fill_opacity=0.9 if n % 5 else 0.35)
            n20.add(VGroup(sq, T(str(n), S_SMALL, BG if n % 5 else INK, SEMIBOLD).move_to(sq)))
        n20.arrange(RIGHT, buff=0.07).move_to(np.array([L, -0.3, 0]), aligned_edge=LEFT)
        for n in range(1, 21):
            dials.add(dial(vals[n % 5], 0.23, cols[n % 5] if n % 5 else MUTED).move_to(n20[n - 1].get_center() + DOWN * 0.9))
        cl = T("the whole numbers, coloured by their class when divided by 5", S_SMALL, SOFT).next_to(n20, UP, buff=0.25, aligned_edge=LEFT)
        self.do(309.2, Write(lf), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in n20], lag_ratio=0.04), FadeIn(cl), run_time=1.3)
        vl = T("each class gets one value, shown as the hand of a dial", S_SMALL, SOFT).next_to(dials, DOWN, buff=0.3, aligned_edge=LEFT)
        for k in (1, 2, 3, 4, 0):
            grp = [dials[n - 1] for n in range(1, 21) if n % 5 == k]
            self.play(*[FadeIn(g, scale=0.5) for g in grp], *[Indicate(n20[n - 1], color=INK, scale_factor=1.12) for n in range(1, 21) if n % 5 == k], run_time=0.5)
        self.play(FadeIn(vl), run_time=0.4)
        # ---- 314.9  such a rule is called a character
        ch = T("the rule χ is called a character", S_LABEL, ORANGE_, SEMIBOLD).next_to(lf, RIGHT, buff=0.8)
        ch2 = T("An example with the classes of 5.", S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        self.do(314.9, lf[1].animate.set_color(ORANGE_), FadeIn(ch, shift=LEFT * 0.15), FadeIn(ch2), run_time=0.6)
        self.play(Indicate(lf[1], color=ORANGE_, scale_factor=1.25), run_time=0.7)

        # ---- 317.1  the proof places the characters it wants among the characters of an auxiliary number field
        self.at(316.8); self.play(FadeOut(n20, cl, vl, ch, ch2, title2, lf), *[FadeOut(d_) for d_ in dials[4:]], run_time=0.5)
        title3 = head("The wanted characters, inside an auxiliary field"); self.play(FadeIn(title3), run_time=0.4)
        C = np.array([L + 3.2, -0.85, 0]); rng = np.random.default_rng(7)
        def scatter(count, inside, gap):
            """Points drawn at random that keep a distance from one another, so no two dials overlap."""
            out = []
            while len(out) < count:
                p = np.array([rng.uniform(-2.8, 2.8), rng.uniform(-2.4, 2.4), 0])
                if inside(p) and all(np.linalg.norm(p - o) >= gap for o in out):
                    out.append(p)
            return out
        def ell(p, a, b): return (p[0] / a) ** 2 + (p[1] / b) ** 2
        inner = scatter(7, lambda p: ell(p, 0.95, 0.8) <= 1, 0.56)
        outer = scatter(30, lambda p: ell(p, 1.75, 1.55) >= 1 and ell(p, 2.6, 2.15) <= 1, 0.5)
        hands = [np.exp(1j * a) for a in rng.random(60) * TAU]
        wanted = VGroup(*[dial(hands[i], 0.2, GREEN_).move_to(C + p) for i, p in enumerate(inner)])
        others = VGroup(*[dial(hands[10 + i], 0.17, SOFT).move_to(C + p) for i, p in enumerate(outer)])
        self.play(*[ReplacementTransform(dials[i], wanted[i]) for i in range(4)], *[FadeIn(w, scale=0.5) for w in wanted[4:]], run_time=1.0)
        core = Ellipse(width=2.6, height=2.3, color=GREEN_, stroke_width=3).move_to(C)
        wt = T("the characters that the proof wants", S_SMALL, GREEN_).move_to(np.array([L + 7.0, 1.2, 0]), aligned_edge=LEFT)
        self.play(Create(core), FadeIn(wt), run_time=0.7)
        # ---- 321.9  a number field is a system of numbers with the four operations of arithmetic
        ring = Ellipse(width=5.9, height=5.0, color=AXIS, stroke_width=2.5).move_to(C)
        nf = lines("an auxiliary number field,", "a system of numbers with", "the four operations of arithmetic", size=S_SMALL, color=SOFT).next_to(wt, DOWN, buff=0.45, aligned_edge=LEFT)
        ops = VGroup(*[MathTex(s, font_size=44, color=INK) for s in (r"+", r"-", r"\times", r"\div")]).arrange(RIGHT, buff=0.5).next_to(nf, DOWN, buff=0.35, aligned_edge=LEFT)
        self.do(321.9, Create(ring), FadeIn(nf), run_time=0.9); self.play(LaggedStart(*[FadeIn(o, scale=1.6) for o in ops], lag_ratio=0.3), run_time=1.2)
        # ---- 325.9  the auxiliary field has a collection of characters of its own
        own = T("with a collection of characters of its own", S_SMALL, SOFT).next_to(ops, DOWN, buff=0.35, aligned_edge=LEFT)
        self.do(325.9, LaggedStart(*[FadeIn(o, scale=0.5) for o in others], lag_ratio=0.03), FadeIn(own), run_time=1.6)
        # ---- 329.3  according to the reader's map, the reason for the field is the next station
        self.at(329.1); self.play(FadeOut(nf, ops, own, wt), run_time=0.4)
        rm = kicker("According to the reader's map").move_to(np.array([L + 7.0, 1.3, 0]), aligned_edge=LEFT)
        why = lines("The next station works with", "all characters of such a field at once.", size=S_SMALL, color=INK).next_to(rm, DOWN, buff=0.3, aligned_edge=LEFT)
        nxt = pic_classes(1.5).next_to(why, DOWN, buff=0.6, aligned_edge=LEFT).shift(RIGHT * 1.6)
        ar = Arrow(ring.get_right() + RIGHT * 0.2, nxt.get_left() + LEFT * 0.3, color=ORANGE_, stroke_width=5, buff=0)
        self.play(FadeIn(rm), FadeIn(why), run_time=0.6)
        self.do(331.2, GrowArrow(ar), FadeIn(nxt, shift=RIGHT * 0.2), run_time=0.9)
        self.do(333.3, *[Indicate(o, color=ORANGE_, scale_factor=1.3) for o in others[::3]], *[Indicate(w, color=ORANGE_, scale_factor=1.3) for w in wanted], run_time=1.0)
        # ---- 335.3  but there is a cost, the field also has characters that the proof does not want
        self.at(335.1); self.play(FadeOut(rm, why, nxt, ar), run_time=0.4)
        cost = T("the cost of the auxiliary field", S_LABEL, RED_, SEMIBOLD).move_to(np.array([L + 7.0, 1.2, 0]), aligned_edge=LEFT)
        uw = lines("It also has characters", "that the proof does not want.", size=S_SMALL, color=RED_).next_to(cost, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(FadeIn(cost), run_time=0.5)
        self.do(338.2, *[o[0].animate.set_stroke(RED_, 2.5) for o in others], *[o[1].animate.set_color(RED_) for o in others], FadeIn(uw), run_time=1.0)

        # ---- 340.9  the prime sum of a character is the weighted sum over primes that belongs to that one character
        self.at(340.6)
        field = VGroup(ring, core, wanted, others)
        self.play(FadeOut(cost, uw, title3), field.animate.scale(0.42).move_to(np.array([L + 1.35, 0.55, 0])), run_time=0.8)
        title4 = head("The prime sum of a character"); self.play(FadeIn(title4), run_time=0.4)
        ax = Axes(x_range=[0, N, 50], y_range=[-40, 40, 20], x_length=9.0, y_length=3.4, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False))
        ax.move_to(np.array([R - 0.15, -1.15, 0]), aligned_edge=RIGHT)
        ps = primes_from(1_000_003, 40)
        calm = [p for p in ps[4:] if all(abs(v) <= 2.2 * np.sqrt(n) + 0.5 for n, v in enumerate(walk(p)))][:5]  # walks that stay under the curve
        def path(w, c, width=2.6, op=1.0):
            return VMobject(color=c, stroke_width=width, stroke_opacity=op).set_points_as_corners([ax.c2p(x, y) for x, y in enumerate(w)])
        one = path(walk(ps[0]), GREEN_, 3.2)
        src = wanted[0].copy(); tgt = dial(1 + 0j, 0.3, GREEN_).move_to(ax.c2p(0, 0) + LEFT * 0.55)
        pl = T("one step for each prime", S_MIN, MUTED).move_to(np.array([ax.get_right()[0], -3.42, 0]), aligned_edge=RIGHT)
        self.play(Create(ax), ReplacementTransform(src, tgt), FadeIn(pl), run_time=0.7)
        head_dot = Dot(ax.c2p(0, 0), radius=0.09, color=GREEN_)
        step = ValueTracker(0)  # the number of primes that have added their step
        pn = Integer(ELLS[0], font_size=30, color=BLUE_).move_to(tgt.get_center() + DOWN * 0.75)
        pn.add_updater(lambda m: m.set_value(ELLS[min(N - 1, int(step.get_value()))]).move_to(tgt.get_center() + DOWN * 0.75))
        pw = T("prime", S_MIN, MUTED).move_to(tgt.get_center() + DOWN * 1.2)
        self.add(head_dot, pn); self.play(FadeIn(pw), run_time=0.2)
        self.play(Create(one), MoveAlongPath(head_dot, one), step.animate.set_value(N - 1), Rotate(tgt[1], angle=6 * TAU, about_point=tgt[0].get_center()), run_time=3.4, rate_func=linear)
        pn.clear_updaters()
        sl = T("the prime sum of one character", S_SMALL, GREEN_).next_to(ax, UP, buff=0.2).align_to(ax, RIGHT)
        self.play(FadeIn(sl), FadeOut(head_dot), run_time=0.4)
        # ---- 346.3  the weighted sum of the first station is made of the prime sums of the wanted characters
        more = [path(walk(p), GREEN_, 2.0, 0.7) for p in ps[1:4]]
        tot = np.sum([walk(p) for p in ps[:4]], axis=0)
        total = path(tot, INK, 4.0)
        self.do(346.3, LaggedStart(*[Create(m) for m in more], lag_ratio=0.2), run_time=1.5, rate_func=linear)
        sl2 = T("together, the weighted sum of the first station", S_SMALL, INK).move_to(sl, aligned_edge=RIGHT)
        self.play(ReplacementTransform(VGroup(one, *more).copy(), total), ReplacementTransform(sl, sl2), run_time=1.3)
        # ---- 351.2  one condition asks that each of a set of unwanted characters has a prime sum of at most x to the power one half plus ε
        self.at(351.0); self.play(FadeOut(one, *more, total, sl2, tgt, pn, pw), run_time=0.5)
        reds = [path(walk(p), RED_, 2.0, 0.85) for p in calm]
        e1 = ax.plot(lambda x: 2.2 * np.sqrt(x), x_range=[0, N, 1], color=ORANGE_, stroke_width=4); e2 = ax.plot(lambda x: -2.2 * np.sqrt(x), x_range=[0, N, 1], color=ORANGE_, stroke_width=4)
        rl = T("the prime sums of a set of unwanted characters", S_SMALL, RED_).next_to(ax, UP, buff=0.2).align_to(ax, RIGHT)
        self.play(LaggedStart(*[Create(r_, rate_func=linear) for r_ in reds], lag_ratio=0.15), FadeIn(rl), *[Indicate(o, color=ORANGE_, scale_factor=1.6) for o in others[::4]], run_time=2.2)
        f2 = MathTex(r"|G_\chi(x)|\ \leq\ x^{\,1/2+\varepsilon}", font_size=40, color=ORANGE_).move_to(np.array([L, -1.6, 0]), aligned_edge=LEFT)
        self.do(355.4, Create(e1), Create(e2), Write(f2), run_time=1.5)
        # ---- 359.0  this video calls that square-root size
        sq = T("square-root size", 30, ORANGE_, SEMIBOLD).next_to(f2, DOWN, buff=0.4, aligned_edge=LEFT)
        ex3 = T("An example. The walks are sums of real characters, without the weights.", S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        self.do(359.0, FadeIn(sq, shift=UP * 0.1), FadeIn(ex3), run_time=0.7)
        self.at(361.75)
