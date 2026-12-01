"""The opening of Part 3, from the title card to the question of the video.

Narration 0 to 142.92 s. The first eight seconds are the title card of the part, in the form of
the title card of Part 2. It has the name of the series and the number of the part in one line of spaced
yellow capitals, the title in three lines of the serif, the day of the state that the
part describes, and the landscape of the formal text in the right third of the frame, drifting
slowly. The narrator says the opening sentences over it and then reads the title, whose first two
lines light up as he does.

The figures are those of the script. 175,187 files and about 17.4 million
lines on the day of publication, about 149,000 files and about 15 million lines now, about 1.06
million declarations then and 836,456 now, and 62,905 theorems that state what another theorem
states, and 800,344 declarations that the five theorems use. The formal text is still being changed
and its counts change with it, so the picture shows every figure as the narrator says it and a
stamp gives the day on which the figures stood, 24 November 2026. A model of another maker checked
44 rows of the list of claims and made 61 findings, of which 60 held in whole or in part.

Three camera runs over the landscape of the formal text lie behind the drawings. The title card
shows the whole landscape from the side. The count of the
files ends on the files themselves, every one a dot inside the rings of its folders. The example of
the file Lipschitz Weight And Minimum flies to that file from above and selects it, so the files it
rests on turn orange and the files built on it turn green, and then the landscape rises.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403



def blocks(rng, n, h=0.16, lo=0.25, hi=0.9, color=SOFT):
    """A line of the formal text, drawn as blocks in place of its words."""
    return VGroup(*[RoundedRectangle(width=w_, height=h, corner_radius=0.04, stroke_width=0, fill_color=color, fill_opacity=o_) for w_, o_ in zip(rng.uniform(lo, hi, n), rng.uniform(0.3, 0.75, n))]).arrange(RIGHT, buff=0.1)


# the nine steps of the route in the words of this video, the goal first
STEPS = [("a statement", "about zeros"), ("a ceiling", "on windows"), ("an auxiliary", "field"), ("classes and", "characters"), ("two bounds", "on one slope"),
         ("a chain", "of lifts"), ("a bound for", "one lift"), ("many maps,", "one lattice"), ("the exponent", "one half")]
# six statements of the route as cards of the map, with the statements that each of them uses
CARDS = [("lattices and", "their conditions"), ("an auxiliary", "field"), ("a slope between", "two bounds"), ("the exponent", "one half"), ("a sum over", "primes in classes"), ("the ceiling", "holds")]


def tick(color=GREEN_, s=1.0):
    return VMobject(color=color, stroke_width=4).set_points_as_corners([np.array([-0.1, 0.0, 0]), np.array([-0.02, -0.09, 0]), np.array([0.12, 0.1, 0])]).scale(s)


class Opening(Timed):
    START = 0.0

    def construct(self):
        k = kicker("Predicting Primes · Part 3", MUTED).to_corner(UL, buff=0.5); self.left = L = k.get_left()[0]; self.free = []  # the corner line comes in after the title card
        R = config.frame_width / 2 - 0.5; rng = np.random.default_rng(1)
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        def note(s):
            return T(s, S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        # ---- 0.0  the title card of the part, in the form of the title card of Part 2
        # The narrator says that for 167 years the hard part was finding a proof and that now the hard part may be reading one.
        field = VGroup()
        for i in range(13):
            for j in range(46):
                d = Dot(np.array([-6.9 + j * 0.31 + 0.1 * (i % 2), -3.3 + i * 0.5 + 0.22 * np.sin(j * 0.45 + i * 0.8), 0]), radius=0.022 + 0.008 * (12 - i) / 12, color=SOFT, fill_opacity=0.1 + 0.16 * (12 - i) / 12)
                d._free = True; field.add(d)
        def drift(m, dt):
            """Move the dots slowly to the left, and bring a dot that leaves the frame back in on the right."""
            for d in m:
                d.shift(LEFT * 0.05 * dt)
                if d.get_x() < -7.2:
                    d.shift(RIGHT * 46 * 0.31)
        field.add_updater(drift); field.set_opacity(0)
        X0 = -config.frame_width / 2 + 65 / 90  # the left edge of the title card of Part 2, 65 points of 1280 from the left
        land = Footage(self, "title", start=0.0, skip=0.3, veil=title_veil)
        mark = badge("Predicting Primes · Part 3"); mark.move_to(np.array([X0, 2.58, 0]), aligned_edge=LEFT)  # one line of spaced capitals, as on the title card of Part 2
        title = Text("A first reading\nof the whole route\nof the claimed proof", font="EB Garamond SemiBold", font_size=58, color=INK, line_spacing=0.344)
        title.shift(np.array([X0 - title.get_left()[0], 1.567 - title.submobjects[0].get_bottom()[1], 0]))
        day = T("Tuesday, 24 November 2026", 21, MUTED)
        day.shift(np.array([X0 - day.get_left()[0], -1.089 - day.submobjects[0].get_bottom()[1], 0]))
        self.add(field); self.bring_to_back(land); land.gain.set_value(1.0)
        self.do(0.3, FadeIn(mark), run_time=0.4)
        self.play(FadeIn(title), run_time=0.9)
        self.play(FadeIn(day), run_time=0.9)
        # ---- 6.2  a first reading of the whole route
        said = title[:len("Afirstreadingofthewholeroute")]  # the two lines that the narrator reads out here
        self.do(6.2, said.animate(rate_func=there_and_back).set_color(ORANGE_), run_time=1.7)
        t1 = head("A first reading of the whole route")
        xs = [-5.6 + 1.4 * i for i in range(9)]
        nodes = VGroup(*[Circle(radius=0.26, color=SOFT, stroke_width=3, fill_color=CARD, fill_opacity=1).move_to(np.array([x, -0.3, 0])) for x in xs])
        links = VGroup(*[Line(np.array([xs[i] + 0.26, -0.3, 0]), np.array([xs[i + 1] - 0.26, -0.3, 0]), color=SOFT, stroke_width=3) for i in range(8)])
        route = VGroup(links, nodes); set_alpha(route, 0.3)
        gl = T("the goal", S_SMALL, MUTED).next_to(nodes[0], UP, buff=0.3)
        rl = T("the route of the claimed proof, step by step", S_SMALL, MUTED).move_to(np.array([xs[0] - 0.26, -1.95, 0]), aligned_edge=LEFT)
        # the nine steps by name, under and over the line in turn so that neighbours have room
        names9 = VGroup(*[lines(*STEPS[i], size=S_MIN, color=MUTED, align=ORIGIN, buff=0.08).next_to(nodes[i], DOWN if i % 2 == 0 else UP, buff=0.26) for i in range(9)])
        self.do(8.1, FadeOut(mark), FadeOut(title), FadeOut(day), land.lit(0.0), field.animate.set_opacity(0.06), run_time=0.5)
        self.remove(land, land.gain)
        self.play(FadeIn(k), FadeIn(t1), run_time=0.4)
        self.play(FadeIn(route), FadeIn(gl), FadeIn(rl), FadeIn(names9), run_time=0.5)
        # ---- 8.5  the previous video quoted a reader's map for just one step of the claimed proof
        one = nodes[6]
        ol = T("Part 2 quoted the reader's map for one step", S_SMALL, ORANGE_).move_to(np.array([one.get_x(), 1.3, 0]))
        oa = Arrow(np.array([one.get_x(), 0.98, 0]), np.array([one.get_x(), 0.1, 0]), color=ORANGE_, stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.3)
        self.do(9.6, light(one, 0.3, 1.0), one.animate.set_stroke(ORANGE_, 4), names9[6].animate.set_color(INK), FadeIn(ol), GrowArrow(oa), run_time=0.9)
        # ---- 14.0  now this map gives a first reading of the entire route of the claimed proof
        nl = T("the map now reads the whole route", S_SMALL, ORANGE_).move_to(ol)
        self.do(13.3, FadeOut(ol), FadeOut(oa), FadeIn(nl.move_to(np.array([0, 1.3, 0]))), run_time=0.5)
        # The steps are read one by one. A step fills, swells and sends out a ring at the moment of its tick in the sound (14.0 + 0.36 i in episode3_mix.py).
        cores = VGroup()
        for i in range(9):
            core = Dot(nodes[i].get_center(), radius=0.15, color=ORANGE_); cores.add(core)
            ring = Circle(radius=0.26, color=ORANGE_, stroke_width=4).move_to(nodes[i]); ring._free = True
            step = [FadeIn(core, scale=0.3), ring.animate(rate_func=rush_from).scale(2.3).set_stroke(opacity=0, width=1),
                    nodes[i].animate(rate_func=there_and_back).scale(1.3), names9[i].animate.set_color(INK)] + ([nodes[i].animate.set_stroke(ORANGE_, 4), light(nodes[i], 0.3, 1.0)] if i != 6 else [])
            if i < 8:
                step += [light(links[i], 0.3, 1.0), links[i].animate.set_color(ORANGE_)]
            self.do(14.0 + 0.36 * i, *step, run_time=0.3); self.remove(ring)

        # ---- 18.7  the claimed proof exists as a formal text written for the proof checker Lean
        self.at(18.3); self.play(FadeOut(t1, route, cores, gl, rl, nl, names9), run_time=0.4)
        t2 = head("What the reader's map is")
        rows = VGroup(*[blocks(rng, int(rng.integers(3, 6))) for _ in range(15)])
        for i, r_ in enumerate(rows):
            r_.move_to(np.array([L + 0.1 + (0.35 if i % 5 not in (0,) else 0), 1.45 - 0.29 * i, 0]), aligned_edge=LEFT)
        fl = note("the formal text, written for the proof checker Lean, drawn as blocks in place of its words")
        self.play(FadeIn(t2), run_time=0.3)
        self.do(18.9, LaggedStart(*[FadeIn(r_, shift=RIGHT * 0.15) for r_ in rows], lag_ratio=0.08), FadeIn(fl), run_time=2.4)
        self.do(23.6, *[Indicate(r_, color=INK, scale_factor=1.02) for r_ in rows[::5]], run_time=1.0)
        # ---- 27.3  an AI model read that text statement by statement and wrote what each statement says and which statements it uses
        def card(c, words):
            b_ = RoundedRectangle(width=2.5, height=0.9, corner_radius=0.1, color=SOFT, stroke_width=2, fill_color=CARD, fill_opacity=1)
            w_ = lines(*words, size=S_MIN, color=INK, buff=0.08).move_to(b_.get_left() + RIGHT * 0.18, aligned_edge=LEFT)
            return VGroup(b_, w_).move_to(np.array(c))
        spots = [[4.6, -2.6, 0], [1.3, -2.6, 0], [5.3, -1.3, 0], [2.6, -1.3, 0], [-0.1, -1.3, 0], [2.6, -0.05, 0]]
        uses = {2: [0], 3: [1], 4: [1], 5: [2, 3, 4]}  # the ceiling uses the three stations of the second step, and each of those uses a supply
        cards = [card(c, w_) for c, w_ in zip(spots, CARDS)]
        ml = kicker("The reader's map").move_to(np.array([-1.0, 1.6, 0]), aligned_edge=LEFT)
        ms = T("in ordinary mathematical language", S_SMALL, SOFT).next_to(ml, RIGHT, buff=0.3)
        def stop(i):
            r0 = rows[2 * i + 1]; r1 = rows[2 * i + 2] if i % 2 == 0 else rows[2 * i + 1]
            return SurroundingRectangle(VGroup(r0, r1), color=BLUE_, stroke_width=3, buff=0.07, corner_radius=0.06)
        cur = stop(0)
        self.do(27.3, Create(cur), FadeIn(ml), FadeIn(ms), run_time=0.7)
        arrows = VGroup()
        for i in range(6):
            new = [Arrow(cards[i].get_bottom(), cards[j].get_top(), color=BLUE_, stroke_width=3, buff=0.17, max_tip_length_to_length_ratio=0.12) for j in uses.get(i, [])]
            arrows.add(*new)
            self.play(Transform(cur, stop(i)), run_time=0.35)
            self.play(TransformFromCopy(cur, cards[i][0]), FadeIn(cards[i][1]), *[GrowArrow(a_) for a_ in new], run_time=0.85)
        says = lines("a card says what one statement says,", "an arrow shows a statement that it uses", size=S_MIN, color=BLUE_).move_to(np.array([-1.0, 1.0, 0]), aligned_edge=LEFT)
        self.play(FadeIn(says), run_time=0.4)
        # ---- 37.2  then a second AI model checked the claims of the map against the formal text
        chk = SurroundingRectangle(cards[0], color=PURPLE_, stroke_width=3, buff=0.08, corner_radius=0.12)
        ck = kicker("Checked by a second AI model", PURPLE_).move_to(np.array([-1.0, 1.6, 0]), aligned_edge=LEFT)
        cn = Integer(0, font_size=32, color=PURPLE_, edge_to_fix=RIGHT).move_to(np.array([-0.55, 1.18, 0]), aligned_edge=RIGHT)
        cnl = T("rows of the list of claims, compared with the formal text", S_SMALL, PURPLE_).move_to(np.array([-0.35, 1.18, 0]), aligned_edge=LEFT)
        ticks = VGroup(*[tick().move_to(c_[0].get_corner(UR) + LEFT * 0.22 + DOWN * 0.2) for c_ in cards])
        self.do(37.2, FadeOut(cur), FadeOut(ml), FadeOut(ms), FadeOut(says), Create(chk), FadeIn(ck), FadeIn(cn), FadeIn(cnl), run_time=0.6)
        amber = (2, 4)
        for i in range(6):
            # the frame of the check leaves one card and comes in on the next, so it never lies across two cards
            new = SurroundingRectangle(cards[i], color=PURPLE_, stroke_width=3, buff=0.08, corner_radius=0.12)
            self.play(FadeOut(chk), FadeIn(new), cn.animate.set_value(round(44 * (i + 1) / 6)), run_time=0.45); chk = new
            if i in amber:
                self.play(cards[i][0].animate.set_stroke(ORANGE_, 3), Indicate(cards[i][1], color=ORANGE_, scale_factor=1.1), run_time=0.45)
                self.play(cards[i][0].animate.set_stroke(SOFT, 2), Create(ticks[i]), run_time=0.3)
            else:
                self.play(Create(ticks[i]), run_time=0.3)
        fd = T("60 of its 61 findings held, in whole or in part", S_SMALL, PURPLE_).move_to(np.array([-1.0, 0.71, 0]), aligned_edge=LEFT)
        self.do(42.6, FadeOut(chk), FadeIn(fd), run_time=0.6)

        # ---- 45.3  the state of the formal text has changed, and on the day it was published it had 175,187 files
        self.at(44.9); self.play(FadeOut(t2, rows, fl, ck, arrows, *cards, ticks, cn, cnl, fd), run_time=0.4)
        t3 = head("The formal text in numbers")
        pitch = 0.3; gx, gy = L + 0.05, 1.35
        files = VGroup(*[Square(0.24, stroke_width=0, fill_color=SOFT, fill_opacity=0.85).move_to(np.array([gx + pitch * (j + 0.5), gy - pitch * (i + 0.5), 0])) for i in range(7) for j in range(25)])
        for f_ in files:
            f_._free = True
        fq = T("a square for a thousand files", S_MIN, MUTED).move_to(np.array([L, gy - 7 * pitch - 0.3, 0]), aligned_edge=LEFT)
        nx = 1.6
        fn = Integer(0, font_size=64, color=INK, group_with_commas=True, edge_to_fix=LEFT).move_to(np.array([nx, 0.85, 0]), aligned_edge=LEFT)
        fa = T("about", S_SMALL, SOFT).move_to(np.array([nx, 1.5, 0]), aligned_edge=LEFT)
        fnl = T("files on the day it was published", S_SMALL, SOFT).move_to(np.array([nx, 0.2, 0]), aligned_edge=LEFT)
        self.play(FadeIn(t3), run_time=0.4)
        self.do(45.9, LaggedStart(*[FadeIn(f_, scale=0.5) for f_ in files], lag_ratio=0.01), FadeIn(fq), run_time=5.6)  # the grid fills while the narrator leads up to the count
        self.do(52.4, FadeIn(fn), FadeIn(fnl), run_time=0.3)
        self.play(ChangeDecimalToValue(fn, 175187), run_time=1.6)
        la = T("about", S_SMALL, SOFT).move_to(np.array([nx, -0.6, 0]), aligned_edge=LEFT)
        ln = DecimalNumber(17.4, num_decimal_places=1, font_size=40, color=SOFT, edge_to_fix=LEFT).next_to(la, RIGHT, buff=0.22)
        lnl = T("million lines", S_SMALL, SOFT).next_to(ln, RIGHT, buff=0.22).align_to(la, DOWN)
        self.play(FadeIn(la), FadeIn(ln), FadeIn(lnl), run_time=0.5)
        # ---- 56.8  since then the people who check it have deleted files and shortened proofs, so the text now has about 149,000 files
        gone = list(files[149:])
        fnl2 = T("files on 24 November 2026", S_SMALL, SOFT).move_to(fnl, aligned_edge=LEFT)
        self.do(56.8, LaggedStart(*[f_.animate.set_opacity(0.12) for f_ in gone], lag_ratio=0.05), run_time=2.2)
        day = stamp().move_to(np.array([R, -3.3, 0]), aligned_edge=RIGHT)
        self.do(60.6, ChangeDecimalToValue(fn, 149000), ChangeDecimalToValue(ln, 15.0), FadeIn(fa), FadeOut(fnl), FadeIn(fnl2), FadeIn(day), run_time=1.0)
        # ---- 61.6  the grid stays, with the squares of the deleted files faint, and a line under it counts them
        dq0 = T("26 squares are faint, for about 26,000 files deleted since that day", S_MIN, MUTED).move_to(np.array([L, gy - 7 * pitch - 0.74, 0]), aligned_edge=LEFT)
        self.play(FadeIn(dq0), *[f_.animate(rate_func=there_and_back).set_fill(ORANGE_, 0.5) for f_ in gone], run_time=1.2)
        # ---- 65.9  theorems and definitions together are called declarations
        p2 = 0.14; cols = 53
        decl = VGroup(*[Square(0.105, stroke_width=0, fill_color=SOFT, fill_opacity=0.85).move_to(np.array([gx + p2 * (j + 0.5), gy - p2 * (i + 0.5), 0])) for i in range(21) for j in range(cols) if i * cols + j < 1061])
        for d_ in decl:
            d_._free = True
        dq = lines("a square for a thousand declarations,", "which are the theorems and the definitions", size=S_MIN, color=MUTED).move_to(np.array([L, gy - 21 * p2 - 0.24, 0]), aligned_edge=UL)
        dn = Integer(0, font_size=64, color=INK, group_with_commas=True, edge_to_fix=LEFT).move_to(np.array([nx + 0.35, 0.85, 0]), aligned_edge=LEFT)
        dnl = T("declarations on the first day", S_SMALL, SOFT).move_to(np.array([nx + 0.35, 0.2, 0]), aligned_edge=LEFT)
        da = T("about", S_SMALL, SOFT).move_to(np.array([nx + 0.35, 1.5, 0]), aligned_edge=LEFT)
        self.at(65.5); self.play(FadeOut(dq0, fn, fa, fnl2, la, ln, lnl, files, fq), run_time=0.4)
        self.do(68.4, LaggedStart(*[FadeIn(d_) for d_ in decl], lag_ratio=0.001), FadeIn(dq), run_time=2.2)
        self.do(71.6, FadeIn(dn), FadeIn(da), FadeIn(dnl), run_time=0.3)
        self.play(ChangeDecimalToValue(dn, 1060000), run_time=1.5)
        # ---- 75.9  and there are exactly 836,456 now
        dnl2 = T("declarations on 24 November 2026", S_SMALL, SOFT).move_to(dnl, aligned_edge=LEFT)
        self.do(75.9, LaggedStart(*[d_.animate.set_opacity(0.1) for d_ in decl[836:]], lag_ratio=0.004), ChangeDecimalToValue(dn, 836456), FadeOut(da), FadeOut(dnl), FadeIn(dnl2), run_time=2.0)
        # ---- 79.9  how much of that text the claimed proof actually uses
        t4 = head("How much of the text the claimed proof uses")
        self.do(79.9, FadeOut(t3), FadeIn(t4), run_time=0.6)
        # ---- 85.2  the five theorems of the claimed proof use 800,344 of the 836,456 declarations, which is about 96 percent
        un = Integer(0, font_size=64, color=GREEN_, group_with_commas=True, edge_to_fix=LEFT).move_to(np.array([nx + 0.35, 0.85, 0]), aligned_edge=LEFT)
        ul = T("used by the five theorems", S_SMALL, GREEN_).move_to(dnl, aligned_edge=LEFT)
        of = MathTex(r"\text{of }836{,}456", font_size=36, color=SOFT).move_to(np.array([nx + 0.35, -0.8, 0]), aligned_edge=LEFT)
        pc = MathTex(r"95.7\,\%", font_size=56, color=GREEN_).move_to(np.array([nx + 0.35, -1.55, 0]), aligned_edge=LEFT)
        self.do(85.2, FadeOut(dn), FadeOut(dnl2), FadeIn(un), FadeIn(ul), run_time=0.4)
        self.play(LaggedStart(*[d_.animate.set_fill(GREEN_, 0.9) for d_ in decl[:800]], lag_ratio=0.002), ChangeDecimalToValue(un, 800344), run_time=2.6)
        self.play(pulse(day[0], 5), run_time=0.6)
        self.do(90.2, FadeIn(of), run_time=0.5)
        self.do(93.4, FadeIn(pc, scale=1.3), run_time=0.6)
        self.do(95.8, *[d_.animate(rate_func=there_and_back).set_fill(INK, 1) for d_ in decl[800:836]], run_time=1.0)  # the squares of today's declarations that the five theorems leave unused light up once
        # ---- 97.4  a comparison made by Lean itself found 62,905 theorems that state exactly what another theorem already states
        twins = decl[120:183]; assert len(twins) == 63
        rn = MathTex(r"62{,}905", font_size=44, color=ORANGE_).move_to(np.array([nx + 0.35, -2.5, 0]), aligned_edge=LEFT)
        rnl = lines("theorems state what", "another theorem states", size=S_MIN, color=ORANGE_).next_to(rn, RIGHT, buff=0.3)
        self.do(99.0, LaggedStart(*[t_.animate.set_fill(ORANGE_, 0.95) for t_ in twins], lag_ratio=0.02), run_time=1.6)
        self.do(101.3, FadeIn(rn), FadeIn(rnl), run_time=0.5)
        self.play(*[Indicate(t_, color=INK, scale_factor=1.5) for t_ in twins[::2]], run_time=0.8)
        self.play(*[Indicate(t_, color=INK, scale_factor=1.5) for t_ in twins[1::2]], run_time=0.8)

        # ---- 106.6  the map follows which statement uses which, and one example shows why
        self.at(106.1); self.play(FadeOut(t4, decl, dq, un, ul, day, of, pc, rn, rnl), run_time=0.4)
        t5 = head("Which statement uses which")
        fp = np.array([3.3, 0.0, 0])  # the place of the file in the frame, which is the middle of the camera run
        def veil(u, v):
            """Keep the column of text clear, and the heading above it, which is wider than the column."""
            top = 1 - np.clip((v - 0.2125) / 0.05, 0, 1); a_ = 0.1836 + 0.1195 * top * top * (3 - 2 * top)
            w_ = np.clip((u - a_) / 0.1547, 0, 1); return 0.3 + 0.7 * w_ * w_ * (3 - 2 * w_)  # the landscape runs on faintly behind the column of text
        run = Footage(self, "file", start=106.6, veil=veil).move_to(fp)
        c0 = T("the formal text, with a dot for every file", S_SMALL, SOFT).move_to(np.array([L, 1.5, 0]), aligned_edge=LEFT)
        self.bring_to_back(run)
        self.play(FadeIn(t5), run.lit(0.7), FadeIn(c0), run_time=0.5)
        # the camera flies to one file, a ring finds it, and the click selects it
        ring = Circle(radius=0.75, color=INK, stroke_width=3).move_to(fp); ring._free = True
        chip = RoundedRectangle(width=1.5, height=0.52, corner_radius=0.1, stroke_width=0, fill_color=BG, fill_opacity=0.8)
        tag = VGroup(chip, T("one file", S_MIN, INK).move_to(chip)).move_to(fp + np.array([1.25, 0.55, 0])); chip._free = True
        self.do(110.0, FadeIn(ring, scale=1.6), run_time=0.5)
        self.do(110.7, ring.animate.scale(0.36), run_time=0.25)
        self.play(Flash(fp, color=INK, flash_radius=0.42, line_length=0.22, num_lines=10), FadeIn(tag), run_time=0.5)
        # ---- 111.0  the step that produces the exponent one half sits in a file named Lipschitz Weight And Minimum
        def key(color, text, y):
            return VGroup(Dot(np.array([L + 0.12, y, 0]), radius=0.1, color=color), T(text, S_SMALL, INK).move_to(np.array([L + 0.45, y, 0]), aligned_edge=LEFT))
        k1 = key("#E8662F", "the files that it rests on", 0.85); k2 = key("#27B583", "the files that are built on it", 0.4)
        self.do(111.4, LaggedStart(FadeIn(k1, shift=RIGHT * 0.15), FadeIn(k2, shift=RIGHT * 0.15), lag_ratio=0.4), run_time=0.9)
        fx = lines("the step that gives the exponent", "one half of the ceiling sits in this file", size=S_SMALL, color=SOFT).move_to(np.array([L, -0.55, 0]), aligned_edge=LEFT)
        hx = MathTex(r"x^{\,1/2}", font_size=56, color=ORANGE_).move_to(np.array([L, -1.4, 0]), aligned_edge=LEFT)
        self.do(112.6, FadeIn(fx), FadeIn(hx, scale=1.3), run_time=0.7)
        fk = kicker("The name of the file").move_to(np.array([L, -2.25, 0]), aligned_edge=LEFT)
        fnm = H("Lipschitz Weight And Minimum", 30).next_to(fk, DOWN, buff=0.25, aligned_edge=LEFT)
        assert fnm.get_right()[0] < -0.95 and c0.get_right()[0] < -0.95, (fnm.get_right()[0], c0.get_right()[0])
        # the tag at the file now says where the file lies
        chip2 = RoundedRectangle(width=4.5, height=0.52, corner_radius=0.1, stroke_width=0, fill_color=BG, fill_opacity=0.8); chip2._free = True
        tag2 = VGroup(chip2, T("in the folder Chain Slope Windows", S_MIN, INK).move_to(chip2)).move_to(fp + np.array([0, -0.75, 0]))
        self.do(114.8, FadeIn(fk), Write(fnm), FadeOut(tag), FadeIn(tag2), run_time=1.4)
        # ---- 118.8  and that name says nothing about an exponent
        self.do(118.8, Indicate(fnm, color=ORANGE_, scale_factor=1.04), Indicate(hx, color=INK, scale_factor=1.15), run_time=1.0)

        # ---- 121.0  the state of the machine checks in one sentence
        self.at(120.6); self.play(FadeOut(t5, c0, ring, tag2, k1, k2, fk, fnm, fx, hx), run.lit(0.0), run_time=0.4)
        self.remove(run, run.gain)
        t6 = head("The state of the machine checks")
        dk = kicker("On 24 November 2026").move_to(np.array([L, 1.35, 0]), aligned_edge=LEFT)
        d1 = H("The end-to-end run with the tool Comparator", 36).move_to(np.array([L, 0.75, 0]), aligned_edge=LEFT)
        # The run is a track from its start to its result. The drawn part ends at an open point that keeps turning, and the rest is dashed.
        ty = -0.35; xa, xe = L + 0.25, R - 0.3; xf = xa + 0.55 * (xe - xa)
        a0 = Dot(np.array([xa, ty, 0]), radius=0.11, color=SOFT)
        done = Line(np.array([xa, ty, 0]), np.array([xf - 0.3, ty, 0]), color=SOFT, stroke_width=6)
        todo = DashedLine(np.array([xf + 0.3, ty, 0]), np.array([xe - 0.24, ty, 0]), color=AXIS, stroke_width=4, dash_length=0.14)
        end = Circle(radius=0.2, color=AXIS, stroke_width=3).move_to(np.array([xe, ty, 0]))
        spin = Arc(radius=0.2, start_angle=0, angle=TAU * 0.75, color=ORANGE_, stroke_width=6).move_arc_center_to(np.array([xf, ty, 0]))
        pivot = np.array([xf, ty, 0]); spin.add_updater(lambda m, dt: m.rotate(-3.0 * dt, about_point=pivot))
        sl = T("the start of the run", S_MIN, MUTED).move_to(np.array([xa - 0.11, ty + 0.5, 0]), aligned_edge=LEFT)
        d2 = H("has not finished", 40, ORANGE_).move_to(np.array([xf, ty - 0.85, 0]))
        d3 = lines("its result will be added", "when the run has finished", size=S_SMALL, color=SOFT, align=RIGHT).move_to(np.array([xe + 0.2, ty - 0.8, 0]), aligned_edge=RIGHT)
        ds = note("from the notes of the people who check the formal text")
        self.play(FadeIn(t6), run_time=0.3)
        self.do(121.5, FadeIn(a0, scale=2), FadeIn(sl), run_time=0.5)
        self.do(124.0, FadeIn(dk), FadeIn(ds), run_time=0.5)
        self.do(127.4, Write(d1), run_time=1.2)
        self.play(Create(done), run_time=1.5, rate_func=rush_from)
        self.do(130.4, FadeIn(spin), Write(d2), run_time=0.8)
        self.do(132.0, Create(todo), FadeIn(end), FadeIn(d3), run_time=0.9)

        # ---- 134.1  the single central question of this video
        spin.clear_updaters()
        self.at(133.8); self.play(FadeOut(t6, dk, d1, d2, spin, d3, ds, a0, done, todo, end, sl), run_time=0.4)
        q = para(VGroup(H("How does the claimed proof get from the zeros", 44), H("to the exponent one half?", 44)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)).move_to(np.array([L, 2.0, 0]), aligned_edge=LEFT)
        sx0, sx1, sy0, sy1 = L + 0.6, L + 3.4, -2.7, 0.6; mid = (sx0 + sx1) / 2
        strip = Rectangle(width=sx1 - sx0, height=sy1 - sy0, stroke_color=AXIS, stroke_width=2.5, fill_color=CARD, fill_opacity=1).move_to(np.array([mid, (sy0 + sy1) / 2, 0]))
        line = Line(np.array([mid, sy0, 0]), np.array([mid, sy1, 0]), color=ORANGE_, stroke_width=4)
        zeros = VGroup(*[Dot(np.array([mid, sy0 + u * (sy1 - sy0), 0]), radius=0.07, color=INK) for u in (0.12, 0.27, 0.4, 0.55, 0.68, 0.84)])
        zl = MathTex(r"\text{the zeros of }\zeta(s)", font_size=34, color=SOFT).move_to(np.array([sx1 + 0.3, sy1 - 0.2, 0]), aligned_edge=LEFT)
        # the real part of s under the strip, with the line at one half
        axis = VGroup(*[MathTex(s_, font_size=32, color=c_).move_to(np.array([x_, sy0 - 0.34, 0])) for s_, x_, c_ in ((r"0", sx0, SOFT), (r"\tfrac12", mid, ORANGE_), (r"1", sx1, SOFT))])
        axl = T("the real part of s", S_MIN, MUTED).move_to(np.array([sx1 + 0.3, sy0 - 0.34, 0]), aligned_edge=LEFT)
        # what a zero on the line gives, which is where the exponent comes from
        why = MathTex(r"\text{a zero }\rho\text{ on the line gives }\ |x^{\rho}| = x^{1/2}", font_size=34, color=INK).move_to(np.array([sx1 + 0.3, -0.35, 0]), aligned_edge=LEFT)
        half = MathTex(r"x^{\,1/2}", font_size=110, color=ORANGE_).move_to(np.array([4.9, -1.2, 0]))
        path = DashedLine(np.array([sx1 + 0.4, -1.2, 0]), np.array([3.6, -1.2, 0]), color=SOFT, stroke_width=4, dash_length=0.16)
        stops = VGroup(*[Circle(radius=0.16, color=SOFT, stroke_width=3, fill_color=BG, fill_opacity=1).move_to(np.array([sx1 + 0.4 + (3.6 - sx1 - 0.4) * (i + 0.5) / 6, -1.2, 0])) for i in range(6)])
        self.free += [strip, line]
        self.do(134.3, FadeIn(strip), Create(line), LaggedStart(*[FadeIn(z, scale=2.5) for z in zeros], lag_ratio=0.1), FadeIn(zl), FadeIn(axis), FadeIn(axl), run_time=1.4)
        self.do(136.2, FadeIn(why, shift=UP * 0.1), Indicate(axis[1], color=INK, scale_factor=1.3), run_time=0.8)
        self.do(138.1, Write(q[0]), run_time=1.3)
        self.play(Write(q[1]), FadeIn(half, scale=1.2), run_time=1.2)
        self.play(Create(path), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(s_, scale=0.4) for s_ in stops], lag_ratio=0.15), run_time=1.0)
        field.clear_updaters()
        self.at(142.45); self.play(FadeOut(q, strip, line, zeros, zl, half, path, stops, axis, axl, why), FadeOut(field), run_time=0.4)
        self.at(142.92)
