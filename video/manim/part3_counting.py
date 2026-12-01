"""Station 2 of Part 3, the count that finds the two primes, the coin and what the station hands on.

Narration 361.75 to 457.95 s. The demonstration uses real numbers. The candidates are primes, the
character built from a prime p is its quadratic character, and the truncated sum of a candidate
adds the values of that character at the first 200 primes. The proof works with far larger numbers
and with weights, and the picture says that it shows an example.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403

N = 200                                   # the fixed length at which a sum is cut off
ELLS = primes_from(3, N)                  # the primes at which a character is evaluated
BAND = 2.0 * np.sqrt(N)                   # a sum beyond this counts as too large in the example
FIRST = 1_000_003                         # the candidates are the primes from here on
_W = {}


def walk(p):
    if p not in _W:
        _W[p] = np.concatenate([[0], np.cumsum([legendre(l, p) for l in ELLS])])
    return _W[p]


def works(p):
    return abs(walk(p)[-1]) <= BAND


def chip(text, w):
    r = RoundedRectangle(width=w, height=0.5, corner_radius=0.09, stroke_color=AXIS, stroke_width=1.5, fill_color=CARD, fill_opacity=1)
    return VGroup(r, T(text, S_MIN, SOFT).move_to(r))


def path(ax, ys, color, width=2.6, opacity=1.0):
    return VMobject(color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners([ax.c2p(x, y) for x, y in enumerate(ys)])


class Counting(Timed):
    START = 361.75

    def construct(self):
        self.header(2); L = self.left
        rng = np.random.default_rng(2)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        title = head("Finding the two primes by counting")
        note = T("An example. The proof uses far larger primes and weighted sums.", S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        self.do(361.9, FadeIn(title, shift=UP * 0.15), FadeIn(note), run_time=0.8)

        # ---- 363.3  the candidates, a grid of real primes
        cands = primes_from(FIRST, 30)
        chips = VGroup(*[chip(f"{p:,}", 1.42) for p in cands]).arrange_in_grid(rows=6, cols=5, buff=(0.09, 0.09))
        chips.move_to(np.array([L, -0.95, 0]), aligned_edge=LEFT)
        cap = T("candidates for q", S_SMALL, MUTED).next_to(chips, UP, buff=0.2, aligned_edge=LEFT)
        self.do(363.3, LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in chips], lag_ratio=0.03), FadeIn(cap), run_time=1.8)

        # ---- 365.8  the gate with its two tests
        gate = RoundedRectangle(width=5.0, height=2.5, corner_radius=0.15, stroke_color=AXIS, stroke_width=2, fill_color=CARD, fill_opacity=1)
        gate.move_to(np.array([config.frame_width / 2 - 0.5, 0.15, 0]), aligned_edge=RIGHT)
        def test(s):
            return VGroup(Circle(radius=0.2, color=AXIS, stroke_width=2, fill_color=FAINT, fill_opacity=1), T(s, S_SMALL, SOFT)).arrange(RIGHT, buff=0.22)
        lamp, gauge = test("a zero close to the line at one"), test("a truncated sum that is too large")
        gt = T("A candidate works when it avoids", S_SMALL, INK, SEMIBOLD)
        tests = VGroup(gt, lamp, gauge).arrange(DOWN, buff=0.34, aligned_edge=LEFT).move_to(gate)
        self.do(365.8, FadeIn(gate), FadeIn(gt), run_time=0.6)
        self.play(FadeIn(lamp, shift=RIGHT * 0.2), run_time=0.5); self.play(FadeIn(gauge, shift=RIGHT * 0.2), run_time=0.5)

        # ---- 368.6  at least half of the candidates for q work
        ok = [works(p) for p in cands]
        bar_bg = RoundedRectangle(width=5.0, height=0.3, corner_radius=0.1, stroke_width=0, fill_color=FAINT, fill_opacity=1).next_to(gate, DOWN, buff=0.75)
        half = Line(UP * 0.28, DOWN * 0.28, color=ORANGE_, stroke_width=2.5).move_to(bar_bg)
        half_l = T("half", S_MIN, ORANGE_).next_to(half, UP, buff=0.18)
        count = ValueTracker(0); total = [len(cands)]
        fill = always_redraw(lambda: RoundedRectangle(width=max(0.02, 5.0 * count.get_value() / total[0]), height=0.3, corner_radius=0.1, stroke_width=0,
                                                      fill_color=GREEN_, fill_opacity=1).align_to(bar_bg, LEFT).align_to(bar_bg, DOWN))
        num = always_redraw(lambda: T(f"{int(round(count.get_value()))} of {total[0]} work", S_LABEL, GREEN_).next_to(bar_bg, DOWN, buff=0.3, aligned_edge=LEFT))
        self.at(368.6); self.add(bar_bg, fill, half, half_l, num)
        def mark(group, flags):
            return [group[i][0].animate.set_stroke(GREEN_ if f else ORANGE_, 2.4).set_fill(GREEN_ if f else ORANGE_, 0.28) for i, f in enumerate(flags)]
        self.play(LaggedStart(*mark(chips, ok), lag_ratio=0.04), count.animate.set_value(sum(ok)), run_time=1.8, rate_func=linear)

        # ---- 370.6  one of them is q, and every candidate for d has d + 1 divisible by q
        qi = ok.index(True); q = cands[qi]
        dcands, k = [], 2
        while len(dcands) < 16:
            k += 2
            if all((k * q - 1) % f for f in range(2, int((k * q - 1) ** 0.5) + 1)):
                dcands.append(k * q - 1)
        okd = [works(d) for d in dcands]
        qbox = VGroup(T("q =", S_LABEL, INK), T(f"{q:,}", 26, GREEN_, SEMIBOLD)).arrange(RIGHT, buff=0.15).move_to(np.array([L, 1.45, 0]), aligned_edge=LEFT)
        qchip = chips[qi].copy()
        self.at(370.6)
        self.play(FadeOut(VGroup(*[c for i, c in enumerate(chips) if i != qi]), cap, chips[qi]), Transform(qchip, qbox), run_time=0.6)
        dchips = VGroup(*[chip(f"{d:,}", 1.72) for d in dcands]).arrange_in_grid(rows=4, cols=4, buff=(0.09, 0.09)).move_to(np.array([L, -1.5, 0]), aligned_edge=LEFT)
        dcap = T("candidates for d, each with d + 1 divisible by q", S_SMALL, MUTED).next_to(dchips, UP, buff=0.2, aligned_edge=LEFT)
        total[0] = len(dcands)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in dchips], lag_ratio=0.03), FadeIn(dcap), count.animate.set_value(0), run_time=0.7)
        self.play(LaggedStart(*mark(dchips, okd), lag_ratio=0.05), count.animate.set_value(sum(okd)), run_time=0.9, rate_func=linear)

        # ---- 373.1  the proof takes one such pair
        di = okd.index(True); d = dcands[di]
        dbox = VGroup(T("d =", S_LABEL, INK), T(f"{d:,}", 26, GREEN_, SEMIBOLD)).arrange(RIGHT, buff=0.15).next_to(qbox, RIGHT, buff=0.7)
        why = T(f"d + 1 = {(d + 1) // q} × q", S_SMALL, MUTED).next_to(dbox, RIGHT, buff=0.6)
        dchip = dchips[di].copy()
        self.at(373.1)
        self.play(FadeOut(VGroup(*[c for i, c in enumerate(dchips) if i != di]), dcap, dchips[di], gate, tests, bar_bg, fill, half, half_l, num),
                  Transform(dchip, dbox), FadeIn(why), run_time=0.9)

        # ---- 375.2  for such a pair the characters built from q and d have prime sums of square-root size
        ax = Axes(x_range=[0, N, 50], y_range=[-36, 36, 12], x_length=12.0, y_length=3.5, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False))
        ax.move_to(np.array([L, -1.25, 0]), aligned_edge=LEFT)
        env_u = ax.plot(lambda x: 2 * np.sqrt(x), x_range=[0, N, 1], color=ORANGE_, stroke_width=2.5); env_d = ax.plot(lambda x: -2 * np.sqrt(x), x_range=[0, N, 1], color=ORANGE_, stroke_width=2.5)
        wqd = np.concatenate([[0], np.cumsum([legendre(l, q) * legendre(l, d) for l in ELLS])])
        cq, cd, cqd = path(ax, walk(q), BLUE_), path(ax, walk(d), PURPLE_), path(ax, wqd, TEAL_)
        lab = VGroup(T("the character of q", S_SMALL, BLUE_), T("the character of d", S_SMALL, PURPLE_), T("their product", S_SMALL, TEAL_)).arrange(RIGHT, buff=0.6)
        lab.next_to(ax, UP, buff=0.25, aligned_edge=LEFT)
        xl = T("one step for each prime", S_MIN, MUTED).move_to(ax.c2p(N, -36) + DOWN * 0.25, aligned_edge=RIGHT)
        self.do(375.2, Create(ax), FadeIn(xl), run_time=0.6)
        self.play(Create(cq), Create(cd), Create(cqd), FadeIn(lab), run_time=2.6, rate_func=linear)
        sq = T("square-root size", S_SMALL, ORANGE_).move_to(ax.c2p(N, 2 * np.sqrt(N)) + UP * 0.3, aligned_edge=RIGHT)
        self.play(Create(env_u), Create(env_d), FadeIn(sq), run_time=1.0)

        # ---- 380.1  under a further condition a step carries that bound to the unwanted characters of the auxiliary field
        self.at(380.1)
        graph = VGroup(ax, cq, cd, cqd, env_u, env_d)
        self.play(FadeOut(lab, xl, sq), graph.animate.scale(0.45).move_to(np.array([L, -1.45, 0]), aligned_edge=LEFT), run_time=0.8)
        field = pic_field(2.15).move_to(np.array([4.1, -1.45, 0]))
        fl = T("the unwanted characters of the auxiliary field", S_SMALL, RED_).next_to(field, UP, buff=0.55)
        fl.shift(LEFT * max(0.0, fl.get_right()[0] - (config.frame_width / 2 - 0.5)))
        self.play(FadeIn(field, scale=0.8), FadeIn(fl), run_time=0.7)
        arrow = Arrow(np.array([graph.get_right()[0] + 0.3, field.get_y(), 0]), field.get_left() + LEFT * 0.6, color=ORANGE_, stroke_width=5, buff=0)
        cond = T("under a further condition", S_MIN, MUTED).next_to(arrow, UP, buff=0.3)
        band = Circle(radius=1.66, color=ORANGE_, stroke_width=6).move_to(field)
        self.play(GrowArrow(arrow), FadeIn(cond), run_time=0.9)
        self.play(Create(band), field.parts["outer"].animate.set_color(ORANGE_), run_time=1.1)
        self.play(field.parts["outer"].animate.set_color(RED_), run_time=0.6)

        # ---- 385.9  the candidates that fail are a share as small as one asks for, once the numbers are large
        self.at(385.7)
        self.play(FadeOut(graph, field, fl, band, cond, arrow, qchip, dchip, why, title), run_time=0.5)
        share_t = head("The share of candidates that fail")
        track = RoundedRectangle(width=12.0, height=0.55, corner_radius=0.12, stroke_width=0, fill_color=FAINT, fill_opacity=1).move_to(np.array([L, 0.4, 0]), aligned_edge=LEFT)
        eta = ValueTracker(0.42); size = ValueTracker(3.0)
        failbar = always_redraw(lambda: RoundedRectangle(width=max(0.03, 12.0 * eta.get_value()), height=0.55, corner_radius=0.12, stroke_width=0, fill_color=RED_, fill_opacity=0.9)
                                .align_to(track, LEFT).align_to(track, DOWN))
        halfm = Line(UP * 0.5, DOWN * 0.5, color=ORANGE_, stroke_width=3).move_to(track); halfl = T("half", S_SMALL, ORANGE_).next_to(halfm, UP, buff=0.18)
        pct = always_redraw(lambda: T(f"at most {eta.get_value() * 100:.0f} % fail", S_LABEL, RED_).next_to(track, DOWN, buff=0.25, aligned_edge=LEFT))
        sz = always_redraw(lambda: T(f"candidates up to {pow10(size.get_value())}", S_LABEL, SOFT).next_to(track, DOWN, buff=0.25, aligned_edge=RIGHT))
        self.play(FadeIn(share_t), FadeIn(track), FadeIn(halfm), FadeIn(halfl), run_time=0.5); self.add(failbar, pct, sz)
        self.play(eta.animate.set_value(0.05), size.animate.set_value(12.0), run_time=3.6, rate_func=smooth)
        # ---- 390.6  so fewer than half of them fail
        self.at(390.6); self.play(Indicate(halfm, color=ORANGE_, scale_factor=1.4), Indicate(halfl, color=ORANGE_), run_time=1.0)
        sk = T("A sketch. The statement holds for every share, once the numbers are large enough.", S_MIN, MUTED).next_to(track, DOWN, buff=1.0, aligned_edge=LEFT)
        self.play(FadeIn(sk), run_time=0.5)

        # ---- 392.7  a candidate fails in one of two ways
        self.at(392.5)
        self.play(FadeOut(share_t, track, failbar, halfm, halfl, pct, sz, sk), run_time=0.5)
        two = head("A candidate fails in one of two ways")
        left = RoundedRectangle(width=6.25, height=4.5, corner_radius=0.15, stroke_color=RED_, stroke_width=2, fill_color=CARD, fill_opacity=1).move_to(np.array([L, -0.85, 0]), aligned_edge=LEFT)
        right = RoundedRectangle(width=6.25, height=4.5, corner_radius=0.15, stroke_color=ORANGE_, stroke_width=2, fill_color=CARD, fill_opacity=1).next_to(left, RIGHT, buff=0.35)
        self.play(FadeIn(two), Create(left), Create(right), run_time=0.9)
        # ---- 395.3  first, an L-function has a zero close to the line at one
        t1 = T("First failure", S_LABEL, RED_, SEMIBOLD).next_to(left.get_corner(UL), DR, buff=0.3)
        strip = Rectangle(width=2.3, height=2.5, stroke_color=AXIS, stroke_width=2, fill_color=BG, fill_opacity=1).move_to(left.get_left() + RIGHT * 1.75 + DOWN * 0.2)
        l12 = DashedLine(strip.get_bottom(), strip.get_top(), color=AXIS, stroke_width=2); l1 = Line(strip.get_corner(DR), strip.get_corner(UR), color=INK, stroke_width=3)
        bx = Rectangle(width=0.28, height=1.3, stroke_width=0, fill_color=RED_, fill_opacity=0.35).move_to(strip.get_right() + LEFT * 0.14)
        zero = Dot(bx.get_center() + UP * 0.2, radius=0.08, color=RED_)
        la1 = T("one half", S_MIN, MUTED).next_to(l12, DOWN, buff=0.2); la2 = T("one", S_MIN, INK).next_to(l1, DOWN, buff=0.2)
        bl = lines("a zero in this thin box,", "close to the line at one", size=S_SMALL, color=SOFT).next_to(strip, RIGHT, buff=0.4)
        self.do(395.3, FadeIn(t1), Create(strip), Create(l12), Create(l1), FadeIn(la1), FadeIn(la2), run_time=0.9)
        self.play(FadeIn(bx), run_time=0.5); self.play(FadeIn(zero, scale=2.5), FadeIn(bl), run_time=0.7); self.play(Flash(zero, color=RED_, flash_radius=0.3), run_time=0.7)
        # ---- 399.6  second, a truncated prime sum, cut off at a fixed length, is too large
        t2 = T("Second failure", S_LABEL, ORANGE_, SEMIBOLD).next_to(right.get_corner(UL), DR, buff=0.3)
        bad = max(primes_from(FIRST, 300), key=lambda p: abs(walk(p)[-1])); wb = walk(bad)
        ax2 = Axes(x_range=[0, N, 50], y_range=[-60, 60, 30], x_length=5.0, y_length=2.6, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False))
        ax2.move_to(right.get_center() + DOWN * 0.05 + LEFT * 0.15)
        e1 = ax2.plot(lambda x: 2 * np.sqrt(x), x_range=[0, N, 1], color=ORANGE_, stroke_width=2); e2 = ax2.plot(lambda x: -2 * np.sqrt(x), x_range=[0, N, 1], color=ORANGE_, stroke_width=2)
        cb = path(ax2, wb, INK)
        cut = DashedLine(ax2.c2p(N, -60), ax2.c2p(N, 60), color=SOFT, stroke_width=2)
        cl = T("cut off at a fixed length", S_MIN, SOFT).next_to(right.get_corner(UR), DL, buff=0.3)
        bl2 = T(f"the truncated sum of the prime {bad:,}", S_MIN, SOFT).next_to(right.get_bottom(), UP, buff=0.25)
        self.do(399.6, FadeIn(t2), Create(ax2), Create(e1), Create(e2), run_time=0.8)
        self.play(Create(cb), FadeIn(bl2), run_time=2.4, rate_func=linear)
        self.play(Create(cut), FadeIn(cl), run_time=0.5)
        self.play(Flash(Dot(ax2.c2p(N, wb[-1]), radius=0.01), color=ORANGE_, flash_radius=0.35), cb.animate.set_color(ORANGE_), run_time=0.7)

        # ---- 405.0  the first failure is rare, because few characters can have such a zero and the candidates are many
        self.at(404.8)
        self.play(FadeOut(right, t2, ax2, e1, e2, cb, cut, cl, bl2, left, t1, strip, l12, l1, bx, zero, la1, la2, bl, two), run_time=0.7)
        rare1 = head("The first failure is rare")
        # a chart on a logarithmic scale, so both bars can be read at every size of the range
        x0, y0, hh = L + 1.6, -2.45, 3.9; unit = hh / 12.0
        grid = VGroup(Line(np.array([x0, y0, 0]), np.array([x0, y0 + hh, 0]), color=AXIS, stroke_width=2), Line(np.array([x0, y0, 0]), np.array([x0 + 5.6, y0, 0]), color=AXIS, stroke_width=2)); glab = VGroup()
        for e in (0, 3, 6, 9, 12):
            y = y0 + e * unit
            grid.add(Line(np.array([x0, y, 0]), np.array([x0 + 0.18, y, 0]), color=AXIS, stroke_width=2))
            glab.add(T("1" if e == 0 else pow10(e), S_MIN, MUTED).move_to(np.array([x0 - 0.25, y, 0]), aligned_edge=RIGHT))
        U = ValueTracker(3.0)
        def bars():
            u = U.get_value(); few, many = u / 4, 0.9 * u
            b1 = Rectangle(width=1.6, height=max(0.03, few * unit), stroke_width=0, fill_color=RED_, fill_opacity=1).move_to(np.array([x0 + 1.5, y0, 0]), aligned_edge=DOWN)
            b2 = Rectangle(width=1.6, height=max(0.03, many * unit), stroke_width=0, fill_color=GREEN_, fill_opacity=1).move_to(np.array([x0 + 4.2, y0, 0]), aligned_edge=DOWN)
            n1 = T(f"{10 ** few:,.0f}", S_LABEL, RED_, SEMIBOLD).next_to(b1, UP, buff=0.2); n2 = T(f"{10 ** many:,.0f}", S_LABEL, GREEN_, SEMIBOLD).next_to(b2, UP, buff=0.2)
            return VGroup(b1, b2, n1, n2)
        bb = always_redraw(bars)
        few_t = lines("characters with", "such a zero, at most about", size=S_MIN, color=RED_, align=ORIGIN).move_to(np.array([x0 + 1.5, y0 - 0.5, 0]))
        many_t = lines("candidates,", "at least", size=S_MIN, color=GREEN_, align=ORIGIN).move_to(np.array([x0 + 4.2, y0 - 0.5, 0]))
        side = lines("The range of the candidates grows.", "The fourth root of the range", "stands against its power nine tenths.", size=S_SMALL, color=SOFT).move_to(np.array([x0 + 6.4, 0.9, 0]), aligned_edge=LEFT)
        rg = always_redraw(lambda: T(f"range up to {pow10(U.get_value())}", S_LABEL, INK, SEMIBOLD).next_to(side, DOWN, buff=0.4, aligned_edge=LEFT))
        self.small_ok = [note]
        self.play(FadeIn(rare1), FadeIn(grid), FadeIn(glab), FadeIn(few_t), FadeIn(many_t), FadeIn(side), FadeOut(note), run_time=0.6); self.add(bb, rg)
        self.play(U.animate.set_value(12.0), run_time=4.4, rate_func=smooth)

        # ---- 410.8  the second is rare, because the squares of the truncated sums, averaged over all candidates, are about the length
        self.at(410.6)
        self.play(FadeOut(rare1, grid, glab, few_t, many_t, bb, rg, side), FadeIn(note), run_time=0.5)
        pool = primes_from(FIRST, 1200); ends = np.array([walk(p)[-1] for p in pool]); ms = float(np.mean(ends ** 2))
        rare2 = head("The second failure is rare")
        hx = Axes(x_range=[-56, 56, 14], y_range=[0, 150, 50], x_length=7.6, y_length=3.5, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False))
        hx.move_to(np.array([L, -0.85, 0]), aligned_edge=LEFT)
        edges = np.arange(-56, 57, 4); hist, _ = np.histogram(ends, bins=edges)
        hb = VGroup(*[Rectangle(width=hx.x_axis.unit_size * 4 * 0.9, height=max(0.01, hx.y_axis.unit_size * h), stroke_width=0,
                                fill_color=BLUE_ if abs(edges[i] + 2) <= BAND else ORANGE_, fill_opacity=0.9).move_to(hx.c2p(edges[i] + 2, 0), aligned_edge=DOWN) for i, h in enumerate(hist)])
        hl = T(f"the truncated sums of {len(pool):,} candidate primes", S_MIN, SOFT).next_to(hx, DOWN, buff=0.15)
        self.play(FadeIn(rare2), Create(hx), run_time=0.6)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in hb], lag_ratio=0.05), FadeIn(hl), run_time=1.8)
        cx = L + 10.3
        m1 = para(VGroup(T("average of the squares", S_SMALL, SOFT), T(f"{ms:.0f}", 40, BLUE_, SEMIBOLD)).arrange(DOWN, buff=0.12)).move_to(np.array([cx, 1.35, 0]))
        m2 = para(VGroup(T("length of the sum", S_SMALL, SOFT), T(f"{N}", 40, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)).next_to(m1, DOWN, buff=0.5)
        self.do(413.0, FadeIn(m1, shift=UP * 0.1), run_time=0.6); self.do(415.6, FadeIn(m2, shift=UP * 0.1), run_time=0.6)
        # ---- 417.2  a typical sum is about the square root of its length, and only a small share lies far above an average
        r = np.sqrt(N); bl_ = Line(hx.c2p(-r, 0), hx.c2p(-r, 150), color=GREEN_, stroke_width=2.5); br_ = Line(hx.c2p(r, 0), hx.c2p(r, 150), color=GREEN_, stroke_width=2.5)
        rl = lines("square root of the length", f"about {r:.0f}", size=S_SMALL, color=GREEN_, align=ORIGIN).next_to(m2, DOWN, buff=0.5)
        self.do(417.2, Create(bl_), Create(br_), FadeIn(rl), run_time=0.9)
        far = float(np.mean(np.abs(ends) > BAND)) * 100
        fl2 = lines(f"{far:.0f} % lie beyond", "twice that", size=S_SMALL, color=ORANGE_, align=ORIGIN).next_to(rl, DOWN, buff=0.5)
        self.do(419.6, FadeIn(fl2), *[Indicate(b, color=ORANGE_, scale_factor=1.25) for i, b in enumerate(hb) if abs(edges[i] + 2) > BAND and hist[i] > 0], run_time=1.2)

        # ---- 423.8  according to the reader's map, the picture behind the second count is a coin
        self.at(423.4)
        self.play(FadeOut(rare2, hx, hb, hl, m1, m2, bl_, br_, rl, fl2), run_time=0.5)
        ct = head("The picture is a coin"); rm = kicker("According to the reader's map").next_to(ct, UP, buff=0.24, aligned_edge=LEFT)
        self.play(FadeIn(rm), FadeIn(ct), run_time=0.6)
        def face(f):
            return VGroup(Circle(radius=0.8, color=ORANGE_, stroke_width=5, fill_color=CARD, fill_opacity=1), T(f, 40, GREEN_ if f == "+1" else RED_, SEMIBOLD))
        coin = face("+1").move_to(np.array([L + 1.0, 0.55, 0])); self.play(FadeIn(coin, scale=0.6), run_time=0.4)
        steps = VGroup()
        for i, f in enumerate(["−1", "+1", "+1", "−1", "+1"]):
            self.play(coin.animate.stretch_to_fit_width(0.06), run_time=0.13)
            new = face(f).move_to(coin); self.remove(coin); coin = new.copy().stretch_to_fit_width(0.06); self.add(coin)
            self.play(coin.animate.stretch_to_fit_width(1.6), run_time=0.13)
            s_ = T(f, 34, GREEN_ if f == "+1" else RED_, SEMIBOLD).move_to(np.array([L + 2.8 + 1.0 * i, 0.55, 0]))
            self.play(FadeIn(s_, shift=RIGHT * 0.2), run_time=0.18); steps.add(s_)
        # ---- 428.2  the characters built from a prime take the values plus one and minus one
        vals = [legendre(l, FIRST) for l in ELLS[:20]]
        rowp = VGroup(*[para(VGroup(T(str(l), S_MIN, SOFT), T("+1" if v > 0 else "−1", S_LABEL, GREEN_ if v > 0 else RED_, SEMIBOLD)).arrange(DOWN, buff=0.14)) for l, v in zip(ELLS[:20], vals)])
        rowp.arrange(RIGHT, buff=0.26).move_to(np.array([L, -1.6, 0]), aligned_edge=LEFT)
        rl2 = T(f"the character of the prime {FIRST:,}, at the primes 3, 5, 7 and so on", S_SMALL, MUTED).next_to(rowp, UP, buff=0.25, aligned_edge=LEFT)
        self.do(428.2, FadeIn(rl2), LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in rowp], lag_ratio=0.07), run_time=2.6)
        # ---- 432.6  for a prime drawn from a large set those values act like independent signs, as separate tosses of a coin do
        ax3 = Axes(x_range=[0, N, 50], y_range=[-56, 56, 28], x_length=12.0, y_length=2.7, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False))
        ax3.move_to(np.array([L, -1.6, 0]), aligned_edge=LEFT)
        self.at(432.4)
        self.play(FadeOut(coin, steps), VGroup(rl2, rowp).animate.move_to(np.array([L, 1.25, 0]), aligned_edge=LEFT), run_time=0.7)
        self.play(Create(ax3), run_time=0.4)
        real = [path(ax3, walk(p), BLUE_, 1.8, 0.85) for p in primes_from(FIRST, 14)]
        coins = [path(ax3, np.concatenate([[0], np.cumsum(rng.choice([-1, 1], N))]), ORANGE_, 1.8, 0.85) for _ in range(14)]
        k1 = T("the characters of 14 primes", S_SMALL, BLUE_).next_to(ax3, UP, buff=0.24, aligned_edge=LEFT).shift(RIGHT * 0.2); k2 = T("14 runs of coin tosses", S_SMALL, ORANGE_).next_to(k1, RIGHT, buff=0.7)
        self.play(LaggedStart(*[Create(c) for c in real], lag_ratio=0.08), FadeIn(k1), run_time=2.4, rate_func=linear)
        self.do(436.4, LaggedStart(*[Create(c) for c in coins], lag_ratio=0.08), FadeIn(k2), run_time=2.4, rate_func=linear)
        # ---- 439.0  a sum of n tosses has a size of about the square root of n
        f1 = ax3.plot(lambda x: 2 * np.sqrt(x), x_range=[0, N, 1], color=INK, stroke_width=3.5); f2 = ax3.plot(lambda x: -2 * np.sqrt(x), x_range=[0, N, 1], color=INK, stroke_width=3.5)
        sl = T("about the square root of n", S_SMALL, INK, SEMIBOLD).next_to(ax3, UP, buff=0.24, aligned_edge=RIGHT)
        self.do(439.0, Create(f1), Create(f2), FadeIn(sl), run_time=1.6)

        # ---- 442.9  what this station hands on
        self.at(442.6)
        self.play(FadeOut(ax3, *real, *coins, k1, k2, f1, f2, sl, rowp, rl2, rm, ct, note), run_time=0.6)
        hand = head("What this station hands on")
        fld = pic_field(2.7).move_to(np.array([L + 2.6, -0.55, 0])); fld.parts["outer"].set_color(AXIS)
        wl = lines("The wanted characters sit among", "the characters of the auxiliary field.", size=S_SMALL, color=GREEN_).move_to(np.array([L + 6.2, 0.9, 0]), aligned_edge=LEFT)
        self.play(FadeIn(hand), FadeIn(fld.parts["ring"]), FadeIn(fld.parts["outer"]), run_time=0.6)
        self.play(Create(fld.parts["inner"]), FadeIn(fld.parts["core"], scale=1.5), FadeIn(wl), run_time=1.0)
        # ---- 447.2  under the conditions of this station, the unwanted characters of a certain set have prime sums of square-root size
        self.at(447.2)
        some = VGroup(*fld.parts["outer"][::2]); tok = Circle(radius=2.1, color=ORANGE_, stroke_width=7).move_to(fld)
        ul = lines("Square-root size for the prime sums", "of the unwanted characters of a certain set,", "under the conditions of this station.", size=S_SMALL, color=ORANGE_).next_to(wl, DOWN, buff=0.45, aligned_edge=LEFT)
        # the three kinds of dots of the field get their names
        def kd(color, words):
            d_ = Dot(radius=0.07, color=color); d_._free = True
            return VGroup(d_, T(words, S_MIN, MUTED)).arrange(RIGHT, buff=0.14)
        key = VGroup(kd(GREEN_, "wanted"), kd(RED_, "unwanted, of the certain set"), kd(AXIS, "other unwanted")).arrange(RIGHT, buff=0.4).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        self.play(some.animate.set_color(RED_), FadeIn(key), run_time=0.7); self.play(Create(tok), FadeIn(ul), run_time=1.3)
        # ---- 453.6  the station of the exponent uses that bound at its last step
        self.at(453.4)
        big = route_map(2, 1, 0.55).next_to(ul, DOWN, buff=0.6, aligned_edge=LEFT)
        big.shift(LEFT * max(0.0, big.get_right()[0] - (config.frame_width / 2 - 0.55)))
        self.play(FadeIn(big), run_time=0.6)
        token = Line(LEFT * 0.35, RIGHT * 0.35, color=ORANGE_, stroke_width=8).move_to(big[0][1].get_top() + UP * 0.2)
        self.play(ReplacementTransform(tok.copy(), token), run_time=0.7)
        self.play(token.animate.move_to(big[0][5].get_top() + UP * 0.2), run_time=1.6, rate_func=smooth)
        set_alpha(big[0][5], 1.0); self.play(Indicate(big[0][5], color=ORANGE_, scale_factor=1.25), run_time=0.8)
        self.at(457.95)
