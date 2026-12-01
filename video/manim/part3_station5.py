"""Station 5 of Part 3, first scene. The chain of lifts, its spaces and the main term of a lift.

Narration 750.77 to 836.6 s. The ranks are written as the proof gives them, with the example k = 2
and t = 1 below them. The piece of a top place is computed for the number 8 and the constant 0.4,
which are an example.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403
from part3_levels import LIGHT_TEAL  # noqa: E402
from part3_lifts import BLOCK, DOTS, OFFS, chain_row, frame_parts  # noqa: E402


def piece(a, w=0.4):
    return a * np.log(a) - a - a * w


class Station5(Timed):
    START = 750.77

    def construct(self):
        self.header(5); L = self.left; R = config.frame_width / 2 - 0.5; self.free = []
        self.name_station(4, 810.3); self.name_station(4, 834.4)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        def note(s):
            return T(s, S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        def caption(s, color=SOFT):
            return T(s, S_SMALL, color).move_to(np.array([L, -2.45, 0]), aligned_edge=LEFT)
        rng = np.random.default_rng(4)
        # ---- 750.8  the card of the station
        big = pic_lifts(2.3).move_to(np.array([L + 2.3, -0.5, 0]))
        st = kicker("Station 5 of 6").move_to(np.array([L + 5.0, 0.0, 0]), aligned_edge=LEFT)
        name = H("A chain of lifts", 54).next_to(st, DOWN, buff=0.3, aligned_edge=LEFT)
        bx = big.parts["boxes"]
        self.do(750.8, FadeIn(st), FadeIn(name, shift=UP * 0.15), FadeIn(bx[0], scale=0.5), run_time=0.5)
        self.play(LaggedStart(*[AnimationGroup(Create(big[0][i]), FadeIn(bx[i + 1], scale=0.5)) for i in range(3)], lag_ratio=0.5), run_time=1.6)

        # ---- 754.4  each further lattice comes with a chain of m links
        self.at(754.0); self.play(FadeOut(big, st, name), run_time=0.4)
        t1 = head("Each further lattice comes with a chain")
        ys = [1.2, 0.3, -0.6, -1.5]; icons = VGroup(); chains = []
        for y in ys:
            c = np.array([L + 0.55, y, 0]); a = 0.13 * np.array([1, rng.uniform(-0.2, 0.2), 0]); b = 0.13 * np.array([rng.uniform(-0.2, 0.3), 1, 0])
            fr = RoundedRectangle(width=0.7, height=0.7, corner_radius=0.08, color=FAINT, stroke_width=2).move_to(c)
            pts = [c + i * a + j * b for i in range(-3, 4) for j in range(-3, 4) if abs((i * a + j * b)[0]) < 0.29 and abs((i * a + j * b)[1]) < 0.29]
            icons.add(VGroup(fr, VGroup(*[Dot(p, radius=0.022, color=LIGHT_TEAL) for p in pts])))
            ch = chain_row(L + 1.75, y, 1.5, 0.26); ch.tie = Line(np.array([L + 0.9, y, 0]), ch.nodes[0].get_left(), color=AXIS, stroke_width=2); chains.append(ch)
        self.play(FadeIn(t1), LaggedStart(*[FadeIn(i_, scale=0.6) for i_ in icons], lag_ratio=0.15), run_time=0.6)
        def grow(ch):
            return LaggedStart(Create(ch.tie), FadeIn(ch.nodes[0], scale=0.5), Create(ch.lifts[0]), FadeIn(ch.nodes[1], scale=0.5), Create(ch.lifts[1]), FadeIn(ch.nodes[2], scale=0.5),
                               FadeIn(ch.rest), FadeIn(ch.nodes[3], scale=0.5), Create(ch.lifts[2]), FadeIn(ch.nodes[4], scale=0.5), lag_ratio=0.6)
        self.do(755.7, *[grow(ch) for ch in chains], run_time=2.8)
        # ---- 758.8  and every such chain has the same number m of links
        g0, g1 = chains[0].xs[0], chains[0].xs[4]
        guides = VGroup(*[DashedLine(np.array([x, ys[0] + 0.3, 0]), np.array([x, ys[3] - 0.3, 0]), color=MUTED, stroke_width=2, dash_length=0.08) for x in (g0, g1)])
        br = BraceBetweenPoints(np.array([g0, ys[3] - 0.4, 0]), np.array([g1, ys[3] - 0.4, 0]), direction=DOWN, color=ORANGE_)
        bl = T("m links in every chain", S_SMALL, ORANGE_).next_to(br, DOWN, buff=0.15)
        self.do(758.8, Create(guides), GrowFromCenter(br), FadeIn(bl), run_time=0.9)
        self.play(*[Indicate(ch.lifts, color=ORANGE_, scale_factor=1.03) for ch in chains], run_time=0.9)

        # ---- 762.5  the chain passes through a row of spaces
        t2 = head("The chain passes through a row of spaces")
        top = chains[0]; yp = 0.75; rad = 0.55
        slot = [L + 1.1 + 2.2 * k for k in (0, 1, 2, 4, 5)]; xdots = L + 1.1 + 2.2 * 3
        marks = [2, 4, 6, 12, 13]  # a space carries as many marks as its rank in the example, and many marks stand for the ranks 2m and 2m + 1
        def space(n, x):
            ring = Circle(radius=rad, color=PURPLE_, stroke_width=3, fill_color=CARD, fill_opacity=1)
            return VGroup(ring, *[Dot(0.62 * rad * np.array([np.cos(TAU * j / n + 0.4), np.sin(TAU * j / n + 0.4), 0]), radius=0.055, color=PURPLE_) for j in range(n)]).shift(np.array([x, yp, 0]))
        polys = VGroup(*[space(n, x) for n, x in zip(marks, slot)])
        def blink(a, b, color=ORANGE_):
            return Line(np.array([a, yp, 0]), np.array([b, yp, 0]), color=color, stroke_width=4)
        blinks = VGroup(blink(slot[0] + rad, slot[1] - rad), blink(slot[1] + rad, slot[2] - rad), blink(slot[3] + rad, slot[4] - rad))
        brest = VGroup(blink(slot[2] + rad, xdots - 0.35), blink(xdots + 0.35, slot[3] - rad), *[Dot(np.array([xdots + d, yp, 0]), radius=0.05, color=ORANGE_) for d in (-0.18, 0, 0.18)])
        self.at(762.2)
        self.play(FadeOut(t1, icons, guides, br, bl, *[VGroup(ch, ch.tie) for ch in chains[1:]], top.tie), run_time=0.4)
        self.play(FadeIn(t2), *[ReplacementTransform(a_, b_) for a_, b_ in zip(top.nodes, polys)], *[ReplacementTransform(a_, b_) for a_, b_ in zip(top.lifts, blinks)],
                  ReplacementTransform(top.rest, brest), run_time=1.0)
        # ---- 765.1  each space has a group of symmetries called a unitary group, and the rank gives the size of that group
        for i, p_ in enumerate(polys):
            p_.add_updater(lambda m, dt, i=i: m.rotate(dt * (0.9 - 0.08 * i), about_point=np.array([slot[i], yp, 0])))
        names = ["space 0", "space 1", "space 2", "space m − 1", "the last space"]
        sl = VGroup(*[T(nm, S_MIN, MUTED).move_to(np.array([x, -0.1, 0])) for nm, x in zip(names, slot)])
        cap1 = caption("each space turns under its group of symmetries, a unitary group")
        self.do(765.1, FadeIn(sl), FadeIn(cap1), run_time=0.6)
        ranks = [r"k", r"k+(t+1)", r"k+2(t+1)", r"k+(m-1)(t+1)", r"k+m(t+1)-1"]
        rl = VGroup(*[MathTex(r_, font_size=24, color=INK).move_to(np.array([x, -0.75, 0])) for r_, x in zip(ranks, slot)])
        exs = ["2", "4", "6", "2m", "2m+1"]
        el = VGroup(*[MathTex(e_, font_size=36, color=PURPLE_).move_to(np.array([x, -1.45, 0])) for e_, x in zip(exs, slot)])
        cap2 = caption("the rank gives the size of that group")
        ex = note("The numbers in purple are an example with k = 2 and t = 1, and a space carries as many marks as its rank.")
        self.do(769.4, FadeOut(cap1), FadeIn(cap2), LaggedStart(*[FadeIn(r_, shift=UP * 0.1) for r_ in rl], lag_ratio=0.15), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(e_, scale=1.4) for e_ in el], lag_ratio=0.15), FadeIn(ex), run_time=0.9)
        # ---- 771.9  the rank grows by the same amount from one space to the next, except at the last space
        mids = [(slot[0] + slot[1]) / 2, (slot[1] + slot[2]) / 2, (slot[3] + slot[4]) / 2]
        steps = VGroup(MathTex(r"+(t+1)", font_size=26, color=ORANGE_).move_to(np.array([mids[0], 1.52, 0])), MathTex(r"+(t+1)", font_size=26, color=ORANGE_).move_to(np.array([mids[1], 1.52, 0])),
                       MathTex(r"+(t+1)-1", font_size=26, color=RED_).move_to(np.array([mids[2], 1.52, 0])))
        cap3 = caption("the rank grows by the same amount from one space to the next")
        self.do(771.9, FadeOut(cap2), FadeIn(cap3), FadeIn(steps[0], shift=UP * 0.1), FadeIn(steps[1], shift=UP * 0.1), run_time=0.8)
        cap4 = caption("the rank of the last space is one below the pattern", RED_)
        self.do(775.4, FadeOut(cap3), FadeIn(cap4), FadeIn(steps[2], shift=UP * 0.1), blinks[2].animate.set_color(RED_), run_time=0.7)
        self.play(Indicate(el[4], color=RED_, scale_factor=1.3), Indicate(rl[4], color=RED_, scale_factor=1.1), run_time=1.0)

        # ---- 778.7  according to the reader's map these links are the theta lifts of the author's note
        rm = kicker("According to the reader's map").move_to(np.array([L, -2.2, 0]), aligned_edge=LEFT)
        cap5 = T("these links are the theta lifts of the author's note", S_SMALL, INK).next_to(rm, DOWN, buff=0.22, aligned_edge=LEFT)
        th = VGroup(*[MathTex(r"\theta", font_size=40, color=PURPLE_).move_to(np.array([x, 1.5, 0])) for x in mids])
        self.do(778.7, FadeOut(cap4), FadeOut(steps), FadeIn(rm), FadeIn(cap5), blinks[2].animate.set_color(ORANGE_), LaggedStart(*[FadeIn(t_, shift=DOWN * 0.15) for t_ in th], lag_ratio=0.25), run_time=1.2)
        # ---- 782.4  from here on this video calls a link a lift
        ln = VGroup(*[T(nm, S_MIN, ORANGE_).move_to(np.array([x, yp - 0.3, 0])) for nm, x in zip(["lift 1", "lift 2", "lift m"], mids)])
        cap6 = T("this video calls a link a lift", S_SMALL, INK).move_to(cap5, aligned_edge=LEFT)
        self.do(783.9, FadeOut(rm), FadeOut(cap5), FadeIn(cap6), LaggedStart(*[FadeIn(l_, shift=UP * 0.1) for l_ in ln], lag_ratio=0.25), run_time=1.0)
        # ---- 786.7  and the number m of the earlier stations counts the lifts of one chain
        cap7 = T("m counts the lifts of one chain", S_SMALL, INK).move_to(cap5, aligned_edge=LEFT)
        self.do(786.7, FadeOut(cap6), FadeIn(cap7), *[Indicate(l_, color=ORANGE_, scale_factor=1.25) for l_ in ln], run_time=1.0)
        self.play(*[Indicate(b_, color=ORANGE_, scale_factor=1.06) for b_ in blinks], run_time=0.9)

        # ---- 791.9  according to the author, the chain of lifts wins multiplicity m
        for p_ in polys:
            p_.clear_updaters()
        row = chain_row(L + 0.5, 1.35)
        self.at(791.3); self.play(FadeOut(polys, blinks, brest, sl, rl, el, th, ln, cap7, ex, t2), FadeIn(row), run_time=0.5)
        t3 = head("What the chain of lifts wins")
        au = kicker("According to the author").move_to(np.array([L, 0.35, 0]), aligned_edge=LEFT)
        qt = H("“wins multiplicity m”", 46).move_to(np.array([L, -0.3, 0]), aligned_edge=LEFT)
        self.play(FadeIn(t3), run_time=0.3)
        self.do(791.9, FadeIn(au), run_time=0.4)
        self.do(793.2, Write(qt), run_time=1.4)
        # ---- 796.5  multiplicity is the number of times that a function vanishes at a point
        md = lines("multiplicity is the number of times", "that a function vanishes at a point", size=S_SMALL, color=SOFT).move_to(np.array([L, -1.3, 0]), aligned_edge=LEFT)
        ax = Axes(x_range=[-1, 1, 1], y_range=[-1, 1, 1], x_length=4.6, y_length=2.8, tips=False, axis_config=dict(color=AXIS, stroke_width=2, include_ticks=False)).move_to(np.array([3.9, -1.3, 0]))
        def curve(n):
            return ax.plot(lambda x: x ** n, x_range=[-1, 1, 0.02], color=BLUE_, stroke_width=4)
        cv = curve(1); zero = Dot(ax.c2p(0, 0), radius=0.08, color=ORANGE_)
        ml = T("multiplicity", S_SMALL, PURPLE_).move_to(np.array([1.7, 0.75, 0]), aligned_edge=LEFT)
        mn = Integer(1, font_size=40, color=PURPLE_).next_to(ml, RIGHT, buff=0.3)
        sk = T("a sketch, the function x to the power of the multiplicity", S_MIN, MUTED).next_to(ax, DOWN, buff=0.16).align_to(ax, RIGHT)
        self.do(796.5, FadeIn(md), Create(ax), FadeIn(sk), run_time=0.6)
        self.play(Create(cv), FadeIn(zero, scale=2), FadeIn(ml), FadeIn(mn), row.lifts[0].animate.set_stroke(INK, 6), run_time=0.8)
        for when, n in ((798.2, 2), (799.2, 3), (800.2, 4), (801.2, 5)):
            extra = [row.lifts[1].animate.set_stroke(INK, 6)] if n == 2 else ([row.rest.animate.set_color(INK)] if n == 3 else [])
            self.do(when, Transform(cv, curve(n)), mn.animate.set_value(n), *extra, run_time=0.7)
        mm = MathTex("m", font_size=44, color=PURPLE_).move_to(mn, aligned_edge=LEFT)
        self.do(802.2, Transform(cv, curve(9)), FadeOut(mn), FadeIn(mm), row.lifts[2].animate.set_stroke(INK, 6), run_time=0.8)
        stp = note("The previous video told the method of Stepanov, which needs a function that vanishes many times over at each point.")
        self.play(FadeIn(stp), Flash(zero, color=ORANGE_, flash_radius=0.3), run_time=0.7)

        # ---- 805.6  each lift adds one main term to the right side of the first condition
        F = frame_parts(); frame, flabel, blocks = F["frame"], F["label"], F["blocks"]
        self.at(805.0); self.play(FadeOut(t3, au, qt, md, ax, cv, zero, ml, mm, stp, sk), row.lifts.animate.set_stroke(ORANGE_, 3), row.rest.animate.set_color(ORANGE_), run_time=0.5)
        t4 = head("Each lift adds one main term")
        c1 = MathTex(r"\text{slope}\ +\ \text{height bound}\ \ \leq", font_size=28, color=SOFT).next_to(flabel, LEFT, buff=0.3)
        c1k = T("the first condition of station 4", S_MIN, MUTED).next_to(c1, UP, buff=0.22, aligned_edge=LEFT)
        self.play(FadeIn(t4), Create(frame), FadeIn(flabel), FadeIn(c1), FadeIn(c1k), run_time=0.6)
        self.inside(frame, blocks, what="frame of the first condition")
        drop = blocks[0][0].copy().scale(0.3).move_to(row.lifts[0].get_center())
        self.do(806.3, Indicate(row.lifts[0], color=INK, scale_factor=1.3), FadeIn(drop), run_time=0.5)
        self.play(ReplacementTransform(drop, blocks[0][0], path_arc=-0.5), run_time=1.1)
        self.play(FadeIn(blocks[0][1]), run_time=0.3)
        # ---- 809.4  that main term has one piece for each member of a finite set, the top places
        fP = MathTex(r"\text{the piece of a top place}\ =\ ", r"a\log a", r"\ -\ a", r"\ -\ a\,", r"\omega", font_size=32, color=INK).move_to(np.array([L, 1.55, 0]), aligned_edge=LEFT)
        nums = [6, 8, 11, 15]; yb = -2.45
        px = [L + 0.9 + 1.25 * k for k in range(4)]
        pegs = VGroup(*[VGroup(Line(np.array([x, yb, 0]), np.array([x, yb + 0.9, 0]), color=SOFT, stroke_width=4), Circle(radius=0.2, color=SOFT, stroke_width=3, fill_color=CARD, fill_opacity=1).move_to(np.array([x, yb + 1.1, 0]))) for x in px])
        ground = Line(np.array([L + 0.3, yb, 0]), np.array([px[3] + 0.6, yb, 0]), color=AXIS, stroke_width=2)
        pl = T("top places, each with a number a", S_SMALL, SOFT).move_to(np.array([L + 0.3, yb - 0.4, 0]), aligned_edge=LEFT)
        an = VGroup(*[MathTex(str(a), font_size=34, color=INK).move_to(np.array([x, yb + 1.75, 0])) for a, x in zip(nums, px)])
        self.do(809.4, FadeOut(row), FadeOut(c1), FadeOut(c1k), Create(ground), LaggedStart(*[FadeIn(p_, shift=UP * 0.3) for p_ in pegs], lag_ratio=0.25), run_time=1.6)
        self.do(815.3, FadeIn(pl), run_time=0.5)
        ex2 = note("An example with four top places and the constant 0.4. The constant of the proof belongs to the auxiliary field.")
        self.do(817.6, LaggedStart(*[FadeIn(n_, shift=DOWN * 0.15) for n_ in an], lag_ratio=0.2), FadeIn(ex2), run_time=1.2)
        # ---- 821.7  the piece of a top place is that number times its logarithm, minus the number, minus the number times a constant
        a = 8; w = 0.4; u = 0.115
        vals = [a * np.log(a), -a, -a * w]; tot = sum(vals); assert abs(tot - piece(a, w)) < 1e-9
        fE = MathTex(rf"{a}\log {a}", rf"\ -\ {a}", rf"\ -\ {a}\cdot {w}", rf"\ =\ {vals[0]:.2f} - {a} - {a * w:.1f}\ =\ {tot:.2f}", font_size=30, color=INK).move_to(np.array([L, 0.85, 0]), aligned_edge=LEFT)
        bxs = [L + 6.3, L + 7.15, L + 8.0, L + 9.0]; lev = [0, vals[0], vals[0] + vals[1], tot]
        def bar(x, lo, hi, color):
            return Rectangle(width=0.55, height=abs(hi - lo) * u, stroke_width=0, fill_color=color, fill_opacity=0.95).move_to(np.array([x, yb + (lo + hi) / 2 * u, 0]))
        bars = VGroup(bar(bxs[0], 0, lev[1], SOFT), bar(bxs[1], lev[2], lev[1], MUTED), bar(bxs[2], lev[3], lev[2], MUTED), bar(bxs[3], 0, lev[3], "#2F86A3"))
        ties = VGroup(*[DashedLine(np.array([bxs[i] + 0.275, yb + lev[i + 1] * u, 0]), np.array([bxs[i + 1] - 0.275, yb + lev[i + 1] * u, 0]), color=MUTED, stroke_width=2, dash_length=0.06) for i in range(3)])
        bn = VGroup(MathTex(r"a\log a", font_size=24, color=SOFT), MathTex(r"-a", font_size=24, color=SOFT), MathTex(r"-a\,\omega", font_size=24, color=SOFT), T("the piece", S_MIN, "#5FB6D3"))
        for b_, x in zip(bn, bxs):
            b_.move_to(np.array([x, yb - 0.35, 0]))
        g2 = Line(np.array([bxs[0] - 0.5, yb, 0]), np.array([bxs[3] + 0.5, yb, 0]), color=AXIS, stroke_width=2)
        self.free += list(bars)
        self.do(821.4, Write(fP), Indicate(VGroup(pegs[1], an[1]), color=ORANGE_, scale_factor=1.2), run_time=1.0)
        self.do(822.6, FadeIn(fE[0]), Create(g2), GrowFromEdge(bars[0], DOWN), FadeIn(bn[0]), run_time=0.9)
        self.do(824.3, FadeIn(fE[1]), Create(ties[0]), GrowFromEdge(bars[1], UP), FadeIn(bn[1]), run_time=0.8)
        self.do(825.7, FadeIn(fE[2]), Create(ties[1]), GrowFromEdge(bars[2], UP), FadeIn(bn[2]), fP[4].animate.set_color(ORANGE_), run_time=0.8)
        self.play(FadeIn(fE[3]), Create(ties[2]), GrowFromEdge(bars[3], DOWN), FadeIn(bn[3]), run_time=0.8)
        self.play(ReplacementTransform(bars[3].copy(), blocks[0][0].copy().set_opacity(0)), Indicate(blocks[0], color=INK, scale_factor=1.08), run_time=0.8)
        # ---- 830.0  a chain of m lifts adds that main term m times
        self.at(829.3); self.play(FadeOut(fP, fE, pegs, ground, pl, an, bars, ties, bn, g2, ex2), FadeIn(row), run_time=0.5)
        for when, i in ((830.0, 1), (831.4, 2)):
            d_ = blocks[i][0].copy().scale(0.3).move_to(row.lifts[i].get_center())
            self.do(when, Indicate(row.lifts[i], color=INK, scale_factor=1.3), FadeIn(d_), run_time=0.4)
            self.play(ReplacementTransform(d_, blocks[i][0], path_arc=-0.5), *([FadeIn(F["vdots"])] if i == 2 else []), run_time=0.7)
            self.play(FadeIn(blocks[i][1]), run_time=0.25)
        # ---- 832.9  and that is the m times a main term of the station of the slope
        self.do(832.9, GrowFromCenter(F["brace"]), Write(F["mlabel"]), run_time=1.0)
        self.play(Indicate(F["mlabel"], color=ORANGE_, scale_factor=1.1), run_time=0.9)
        self.at(836.6)
