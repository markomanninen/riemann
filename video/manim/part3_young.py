"""Station 5 of Part 3, second scene. The error of a lift, interlacing and the fact about Young diagrams.

Narration 836.6 to 899.99 s. The Young diagram of the example has rows of 7, 5, 5, 3 and 2 boxes.
Its hook lengths, their product and the product of the factorials of its row lengths are computed
here, and the inequality between the two products is checked for the example.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403
from part3_levels import LIGHT_TEAL  # noqa: E402
from part3_lifts import chain_row, frame_parts  # noqa: E402

ROWS = [7, 5, 5, 3, 2]
COLS = [sum(1 for r in ROWS if r > j) for j in range(ROWS[0])]
HOOK = [[ROWS[i] - j + COLS[j] - i - 1 for j in range(ROWS[i])] for i in range(len(ROWS))]
HOOKS = math.prod(h for row in HOOK for h in row)
FACTS = math.prod(math.factorial(r) for r in ROWS)
assert FACTS <= HOOKS and all(a >= b for a, b in zip(ROWS, ROWS[1:]))
XS, YS = [9, 7, 4, 2], [8, 5, 3]                      # two rows of numbers that interlace
assert all(XS[i] >= YS[i] >= XS[i + 1] for i in range(3))


def commas(n):
    return f"{n:,}".replace(",", "{,}")


class Young(Timed):
    START = 836.6

    def construct(self):
        self.header(5); L = self.left; R = config.frame_width / 2 - 0.5; self.free = []
        self.name_station(4, 890.4); self.name_station(6, 896.0, pulse=False)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        def note(s):
            return T(s, S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        F = frame_parts(); frame, flabel, blocks, vdots, brace, mlabel = F["frame"], F["label"], F["blocks"], F["vdots"], F["brace"], F["mlabel"]
        t4 = head("Each lift adds one main term"); row = chain_row(L + 0.5, 1.35)
        self.add(t4, row, frame, flabel, blocks, vdots, brace, mlabel)
        # ---- 836.8  a second statement of the proof bounds the rest of what a lift adds by an error term
        t5 = head("The rest of what a lift adds")
        strips = VGroup(*[Rectangle(width=1.8, height=0.1, stroke_width=0, fill_color=ORANGE_, fill_opacity=0.95).move_to(np.array([F["fx"], y + 0.3 + 0.075, 0])) for y in F["ys"]])
        el = MathTex(r"+\ \text{an error for each lift}", font_size=30, color=ORANGE_).next_to(mlabel, DOWN, buff=0.25, aligned_edge=RIGHT)
        self.do(836.8, FadeOut(t4), FadeIn(t5), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(s_, shift=DOWN * 0.3) for s_ in strips], lag_ratio=0.3), run_time=1.2)
        self.play(Write(el), run_time=0.8)
        # ---- 840.0  that bound holds under size conditions, and one says that two rows of numbers alternate in size
        yl = -0.9
        def X(v): return L + 0.9 + (v - 1) * 0.75
        nl = Line(np.array([X(1) - 0.3, yl, 0]), np.array([X(10) + 0.2, yl, 0]), color=AXIS, stroke_width=2.5)
        xd = VGroup(*[Dot(np.array([X(v), yl, 0]), radius=0.11, color=PURPLE_) for v in XS]); yd = VGroup(*[Dot(np.array([X(v), yl, 0]), radius=0.11, color=LIGHT_TEAL) for v in YS])
        xn = VGroup(*[MathTex(str(v), font_size=32, color=PURPLE_).move_to(np.array([X(v), yl + 0.45, 0])) for v in XS])
        yn = VGroup(*[MathTex(str(v), font_size=32, color=LIGHT_TEAL).move_to(np.array([X(v), yl - 0.45, 0])) for v in YS])
        xl = T("one row of numbers of the lift", S_MIN, PURPLE_).move_to(np.array([L + 0.5, yl + 1.3, 0]), aligned_edge=LEFT)
        ylb = T("a second row", S_MIN, LIGHT_TEAL).move_to(np.array([L + 0.5, yl - 1.0, 0]), aligned_edge=LEFT)
        ex = note("An example with rows of four and of three numbers.")
        self.do(840.0, Create(nl), FadeIn(ex), run_time=0.6)
        self.do(843.2, LaggedStart(*[FadeIn(d_, scale=2) for d_ in xd], lag_ratio=0.15), FadeIn(xn), FadeIn(xl), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(d_, scale=2) for d_ in yd], lag_ratio=0.15), FadeIn(yn), FadeIn(ylb), run_time=0.8)
        order = sorted([(v, d_) for v, d_ in zip(XS, xd)] + [(v, d_) for v, d_ in zip(YS, yd)], key=lambda t: -t[0])
        cur = Triangle(color=INK, fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.11).rotate(PI).move_to(np.array([X(order[0][0]), yl + 0.85, 0]))
        self.do(845.2, FadeIn(cur), run_time=0.2)
        for v, d_ in order:
            self.play(cur.animate.set_x(X(v)), run_time=0.14)
            self.play(Flash(d_, color=d_.get_color(), flash_radius=0.22, line_length=0.08, num_lines=8), run_time=0.2)
        # ---- 847.5  which is called interlacing
        seq = [str(v) for v, _ in order]; parts = []
        for i, sv in enumerate(seq):
            parts += [sv] + ([r"\ \geq\ "] if i < len(seq) - 1 else [])
        fi = MathTex(*parts, font_size=34, color=INK).move_to(np.array([L + 0.5, yl - 1.75, 0]), aligned_edge=LEFT)
        for i in range(len(seq)):
            fi[2 * i].set_color(PURPLE_ if i % 2 == 0 else LIGHT_TEAL)
        il = T("interlacing", 30, ORANGE_, SEMIBOLD).next_to(fi, RIGHT, buff=0.6)
        self.do(847.3, FadeOut(cur), Write(fi), run_time=0.9)
        self.play(FadeIn(il, shift=LEFT * 0.15), run_time=0.5)

        # ---- 849.4  the proof of that bound sets rows of numbers of a lift beside the rows of a Young diagram
        self.at(849.0); self.play(FadeOut(nl, xd, yd, xn, yn, xl, ylb, fi, il, ex, row, t5, mlabel, el, brace), run_time=0.4)
        t6 = head("Rows of a lift beside a Young diagram")
        rm = kicker("According to the reader's map").move_to(np.array([L, 1.75, 0]), aligned_edge=LEFT)
        rng = np.random.default_rng(8); ty = [1.05, 0.4, -0.15, -0.7, -1.25, -1.8]; tx0, tx1 = L + 0.4, L + 3.4
        tracks = VGroup(); tdots = VGroup()
        for i, y in enumerate(ty):
            tracks.add(Line(np.array([tx0, y, 0]), np.array([tx1, y, 0]), color=AXIS, stroke_width=2))
            count = 6 - i if i else 6; free = (tx1 - tx0 - 0.3) - 0.32 * (count - 1)   # the numbers of a row keep a distance of 0.32
            xs_ = tx0 + 0.15 + np.sort(rng.uniform(0, free, count)) + 0.32 * np.arange(count)
            tdots.add(VGroup(*[Dot(np.array([x, y, 0]), radius=0.065, color=PURPLE_) for x in xs_]))
        tl = T("rows of numbers of one lift", S_SMALL, PURPLE_).move_to(np.array([tx0, -2.3, 0]), aligned_edge=LEFT)
        self.play(FadeIn(t6), FadeIn(rm), run_time=0.4)
        self.do(849.8, LaggedStart(*[AnimationGroup(Create(t_), FadeIn(d_)) for t_, d_ in zip(tracks, tdots)], lag_ratio=0.15), FadeIn(tl), run_time=1.6)
        bs = 0.56; x0 = L + 5.0; y0 = 1.25
        def box(i, j):
            return Square(bs, color=SOFT, stroke_width=2, fill_color=CARD, fill_opacity=1).move_to(np.array([x0 + bs * (j + 0.5), y0 - bs * (i + 0.5), 0]))
        cells = [[box(i, j) for j in range(ROWS[i])] for i in range(len(ROWS))]
        yt = T("a Young diagram", S_SMALL, INK).move_to(np.array([x0, 1.7, 0]), aligned_edge=LEFT)
        exd = note("An example. The diagram has rows of 7, 5, 5, 3 and 2 boxes, and the rows of the lift are a sketch.")
        self.do(853.2, FadeIn(yt), FadeIn(exd), LaggedStart(*[LaggedStart(*[FadeIn(c, scale=0.6) for c in r_], lag_ratio=0.1) for r_ in cells], lag_ratio=0.3), run_time=2.6)
        # ---- 859.4  a stack of rows of boxes in which no row is longer than the row above it
        lens = VGroup(*[MathTex(str(r_), font_size=28, color=SOFT).move_to(np.array([x0 + bs * r_ + 0.35, y0 - bs * (i + 0.5), 0])) for i, r_ in enumerate(ROWS)])
        self.do(859.4, LaggedStart(*[AnimationGroup(FadeIn(l_), *[Indicate(c, color=INK, scale_factor=1.08) for c in r_]) for l_, r_ in zip(lens, cells)], lag_ratio=0.35), run_time=3.0)
        # ---- 864.2  the hook of a box is the box itself with the boxes to its right and the boxes below it
        def hook(i, j):
            return [cells[i][jj] for jj in range(j, ROWS[i])] + [cells[ii][j] for ii in range(i + 1, len(ROWS)) if ROWS[ii] > j]
        def number(i, j):
            return T(str(HOOK[i][j]), S_MIN, INK, SEMIBOLD).move_to(cells[i][j])
        nums = {(i, j): number(i, j) for i in range(len(ROWS)) for j in range(ROWS[i])}
        self.do(864.2, FadeOut(lens), *[c.animate.set_fill(ORANGE_, 0.55) for c in hook(1, 1)], run_time=0.6)
        self.play(FadeIn(nums[(1, 1)], scale=1.5), run_time=0.4)
        self.do(866.0, *[c.animate.set_fill(CARD, 1) for c in hook(1, 1) if c not in hook(0, 0)], *[c.animate.set_fill(ORANGE_, 0.55) for c in hook(0, 0)], run_time=0.6)
        self.play(FadeIn(nums[(0, 0)], scale=1.5), run_time=0.4)
        # ---- 867.4  and the hook product multiplies the sizes of all hooks
        rest = [nums[k] for k in nums if k not in ((1, 1), (0, 0))]
        fB = MathTex(r"\leq\ \ ", commas(HOOKS), r"\ =\ \text{the hook product}", font_size=28, color=INK).move_to(np.array([x0, -2.75, 0]), aligned_edge=LEFT)
        self.do(867.4, *[c.animate.set_fill(CARD, 1) for c in hook(0, 0)], LaggedStart(*[FadeIn(n_) for n_ in rest], lag_ratio=0.04), run_time=1.6)
        self.play(*[ReplacementTransform(n_.copy(), fB[1]) for n_ in list(nums.values())[::3]], FadeIn(fB[2]), run_time=1.3)
        # ---- 872.2  the product of the factorials of the row lengths is at most the hook product
        fA = MathTex(r"7!\cdot 5!\cdot 5!\cdot 3!\cdot 2!", r"\ =\ " + commas(FACTS), font_size=28, color=INK).move_to(np.array([x0, -2.15, 0]), aligned_edge=LEFT)
        self.do(872.2, FadeIn(lens), run_time=0.4)
        self.play(*[ReplacementTransform(l_.copy(), fA[0]) for l_ in lens], run_time=1.0)
        self.play(FadeIn(fA[1]), run_time=0.5)
        self.do(875.8, FadeIn(fB[0], scale=1.6), Indicate(fA[1], color=ORANGE_, scale_factor=1.08), Indicate(fB[1], color=ORANGE_, scale_factor=1.08), run_time=1.0)
        # ---- 877.4  the proof of the bound matches rows
        joins = VGroup(*[Line(np.array([tx1 + 0.15, ty[i + 1], 0]), np.array([x0 - 0.12, y0 - bs * (i + 0.5), 0]), color=ORANGE_, stroke_width=3) for i in range(5)])
        self.do(877.4, FadeOut(lens), *[Indicate(d_, color=INK, scale_factor=1.15) for d_ in tdots[1:]], run_time=0.9)
        # a middle row of the lift and its row of the diagram light up together, pair by pair
        self.at(880.8)
        for i in range(5):
            self.play(Create(joins[i]), Indicate(tdots[i + 1], color=ORANGE_, scale_factor=1.25), *[c.animate(rate_func=there_and_back).set_fill(ORANGE_, 0.55) for c in cells[i]], run_time=0.52)
        # ---- 883.9  the top row of the lift is handled apart and gives the main term
        topg = VGroup(tracks[0], tdots[0])
        ring = SurroundingRectangle(topg, color=INK, stroke_width=2.5, buff=0.18, corner_radius=0.12)
        self.do(883.9, Create(ring), run_time=0.6)
        fly = tdots[0].copy()
        self.do(886.0, fly.animate.scale(0.5).move_to(blocks[2].get_center()).set_opacity(0), *[Indicate(b_, color=INK, scale_factor=1.08) for b_ in blocks], run_time=1.6)
        self.remove(fly)

        # ---- 888.4  what this station hands on
        self.at(888.0); self.play(FadeOut(t6, rm, tracks, tdots, tl, yt, *[c for r_ in cells for c in r_], *nums.values(), fA, fB, joins, ring, exd), run_time=0.5)
        t7 = head("What this station hands on")
        hand = MathTex(r"m\cdot(\text{main term})", r"\ +\ ", r"\text{an error for each lift}", font_size=40, color=INK).move_to(np.array([L, 0.5, 0]), aligned_edge=LEFT)
        hand[2].set_color(ORANGE_)
        hl = T("the right side of the first condition of station 4", S_SMALL, SOFT).next_to(hand, DOWN, buff=0.35, aligned_edge=LEFT)
        self.play(FadeIn(t7), run_time=0.3)
        self.do(891.8, Write(hand[0]), *[Indicate(b_, color=INK, scale_factor=1.06) for b_ in blocks], FadeIn(hl), run_time=1.1)
        self.do(895.0, Write(hand[1]), Write(hand[2]), *[Indicate(s_, color=INK, scale_factor=1.15) for s_ in strips], run_time=1.0)
        four, six = self.route[0][3], self.route[0][5]
        pack = VGroup(*[b_[0].copy() for b_ in blocks], *[s_.copy() for s_ in strips])
        self.do(896.3, pack.animate.scale(0.16).move_to(four.get_center() + DOWN * 0.72), run_time=1.0)
        err = VGroup(*[s_.copy() for s_ in strips])
        self.do(897.6, err.animate.scale(0.3).arrange(DOWN, buff=0.05).move_to(six.get_center() + DOWN * 0.72), light(six), run_time=1.1)
        self.play(Indicate(six, color=ORANGE_, scale_factor=1.3), run_time=0.8)
        self.at(899.99)
