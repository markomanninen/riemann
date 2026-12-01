"""Station 4 of Part 3, first scene. The lattices, the list of real numbers and the four conditions.

Narration 550.68 to 654.3 s. The lattice is drawn in two dimensions, and its slope is computed
from the cell that the picture shows. The map of the example sends the point (i, j) of a further
lattice to the point (2i + j, j) of the first lattice. The levels of the four conditions are the
numbers of the drawing in part3_levels.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403
from part3_levels import LV, LIGHT_TEAL, Y, Levels, numchip  # noqa: E402

A0, B0 = np.array([1.0, 0.18, 0]), np.array([0.32, 0.92, 0])   # the two steps of the first lattice
DET = A0[0] * B0[1] - A0[1] * B0[0]


def slope_of(scale):
    """The slope of the lattice with the steps scale times A0 and scale times B0, in two dimensions."""
    return -np.log(scale * scale * DET) / 2


def grid(a, b, half, margin=0.08, reach=12):
    out = []
    for i in range(-reach, reach + 1):
        for j in range(-reach, reach + 1):
            p = i * a + j * b
            if abs(p[0]) <= half - margin and abs(p[1]) <= half - margin:
                out.append((abs(i) + abs(j), i, j, p))
    return sorted(out, key=lambda t: t[0])


class Station4(Timed):
    START = 550.68

    def construct(self):
        self.header(4); L = self.left; R = config.frame_width / 2 - 0.5; self.free = []
        def head(s):
            return H(s, 44).move_to(np.array([L, 2.35, 0]), aligned_edge=LEFT)
        def note(s):
            return T(s, S_MIN, MUTED).move_to(np.array([L, -3.42, 0]), aligned_edge=LEFT)
        rng = np.random.default_rng(11)
        # ---- 550.7  a bound on that excess follows from eleven conditions, together with four further statements
        t0 = head("Eleven conditions on a list of real numbers")
        tw = VGroup(*[Rectangle(width=0.9, height=h_, stroke_color=BG, stroke_width=1.5, fill_color=BLUE_, fill_opacity=0.95) for h_ in (0.43, 0.45, 0.4, 0.53)]).arrange(UP, buff=0).move_to(np.array([5.3, -0.6, 0]))
        cap = Line(tw.get_corner(UL) + LEFT * 0.25 + UP * 0.1, tw.get_corner(UR) + RIGHT * 0.25 + UP * 0.1, color=ORANGE_, stroke_width=5)
        rl = lines("a bound on", "that excess", size=S_SMALL, color=ORANGE_, align=ORIGIN).next_to(tw, DOWN, buff=0.35)
        self.free += list(tw)
        self.do(550.7, FadeIn(t0), FadeIn(tw, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(cap, shift=DOWN * 0.5), FadeIn(rl), run_time=0.6)
        def cond(color, x, y, w):
            box = RoundedRectangle(width=w, height=0.3, corner_radius=0.08, color=color, stroke_width=1.8, fill_color=CARD, fill_opacity=1)
            u, v_ = rng.uniform(0.5, 1.0), rng.uniform(0.4, 0.9)
            l1 = Line(np.array([-0.2 - u, 0, 0]), np.array([-0.2, 0, 0]), color=color, stroke_width=3)
            ch = VMobject(color=color, stroke_width=2.5).set_points_as_corners([np.array([0.07, 0.07, 0]), np.array([-0.07, 0, 0]), np.array([0.07, -0.07, 0])])
            l2 = Line(np.array([0.2, 0, 0]), np.array([0.2 + v_, 0, 0]), color=color, stroke_width=3)
            return VGroup(box, VGroup(l1, ch, l2)).move_to(np.array([x, y, 0]))
        eleven = VGroup(*[cond(TEAL_, L + 1.85, 1.5 - 0.4 * i, 3.3) for i in range(11)])
        el = T("eleven conditions", S_SMALL, TEAL_).move_to(np.array([L + 0.2, -2.95, 0]), aligned_edge=LEFT)
        arrow = Arrow(np.array([1.75, -0.6, 0]), np.array([4.3, -0.6, 0]), color=ORANGE_, stroke_width=5, buff=0, max_tip_length_to_length_ratio=0.12)
        self.do(552.0, LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in eleven], lag_ratio=0.08), FadeIn(el), GrowArrow(arrow), run_time=1.7)
        # ---- 554.7  together with four further statements that the step takes as given
        gbox = RoundedRectangle(width=3.6, height=2.6, corner_radius=0.18, color=PURPLE_, stroke_width=2.5).move_to(np.array([L + 6.0, 0.35, 0]))
        gt = T("taken as given", S_SMALL, PURPLE_).move_to(np.array([L + 6.0, 1.26, 0]))
        given = VGroup(*[cond(PURPLE_, L + 6.0, 0.75 - 0.4 * i, 2.8) for i in range(4)])
        gl = T("four further statements", S_SMALL, PURPLE_).move_to(np.array([L + 4.2, -1.4, 0]), aligned_edge=LEFT)
        self.do(554.7, Create(gbox), FadeIn(gt), LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in given], lag_ratio=0.15), FadeIn(gl), run_time=1.4)
        self.inside(gbox, gt, given, what="box of the statements taken as given")
        # ---- 559.3  of the eleven conditions, four carry the idea
        four = [1, 4, 6, 9]
        self.do(559.3, LaggedStart(*[Indicate(c, color=TEAL_, scale_factor=1.04) for c in eleven], lag_ratio=0.05), run_time=1.4)
        self.do(561.1, *[eleven[i][0].animate.set_fill(TEAL_, 0.9) for i in four], *[eleven[i][1].animate.set_color(BG) for i in four],
                *[light(eleven[i], 1.0, 0.3) for i in range(11) if i not in four], light(VGroup(gbox, gt, given, gl), 1.0, 0.3), run_time=0.9)
        # ---- 562.6  and this station tells those four
        chips = VGroup(*[numchip(n + 1).move_to(np.array([L + 3.95, eleven[i].get_y(), 0])) for n, i in enumerate(four)])
        fl = T("the four that this station tells", S_SMALL, TEAL_).move_to(np.array([L + 0.2, -2.95, 0]), aligned_edge=LEFT)
        self.do(562.6, LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in chips], lag_ratio=0.2), Transform(el, fl), run_time=1.2)
        # Each of the four gets a few words, and a line says what happens to the rest. The narration waits four seconds here, so the words can be read.
        words = ["a bound from above on one slope", "a bound from below on that slope", "a number below the further slopes", "a ceiling for the sums over primes"]
        names4 = VGroup(*[T(w_, S_MIN, INK).move_to(np.array([L + 4.4, eleven[i].get_y(), 0]), aligned_edge=LEFT) for w_, i in zip(words, four)])
        rest = note("this station tells four of the eleven conditions and leaves the other seven and the four further statements untold")
        self.do(563.9, FadeOut(gbox, gt, given, gl), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(n_, shift=RIGHT * 0.15) for n_ in names4], lag_ratio=0.25), FadeIn(rest), run_time=1.0)
        self.hold(564.6)

        # ---- 565.2  a lattice and its slope
        self.at(564.7); self.play(FadeOut(t0, tw, cap, rl, eleven, el, arrow, chips, names4, rest), run_time=0.4)
        t1 = head("A lattice and its slope")
        cw = np.array([L + 2.6, -0.6, 0]); half = 2.2; s0 = 0.62
        frame = RoundedRectangle(width=2 * half, height=2 * half, corner_radius=0.15, color=FAINT, stroke_width=2).move_to(cw)
        pts = grid(s0 * A0, s0 * B0, half)
        lat = VGroup(*[Dot(cw + p, radius=0.055, color=TEAL_) for _, _, _, p in pts])
        self.play(FadeIn(t1), Create(frame), FadeIn(lat[0], scale=3), run_time=0.5)
        # ---- 568.1  a lattice is a regular grid of points in many dimensions
        def step(a, b):
            return Arrow(a, b, color=ORANGE_, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=12)
        va, vb = step(cw, cw + s0 * A0), step(cw, cw + s0 * B0)
        ex = note("Drawn in two dimensions. The lattices of the proof have many dimensions.")
        self.do(568.1, GrowArrow(va), GrowArrow(vb), FadeIn(ex), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(d_, scale=2.5) for d_ in lat[1:]], lag_ratio=0.03), run_time=2.4)
        # ---- 571.9  its slope is minus the logarithm of the volume of one cell, divided by the dimension
        x1 = -0.9
        fS = MathTex(r"\text{slope}\ =\ -\,", r"\frac{\log(\text{volume of one cell})}{\text{dimension}}", font_size=34, color=INK).move_to(np.array([x1, 1.25, 0]), aligned_edge=LEFT)
        s = ValueTracker(s0)
        cell = always_redraw(lambda: Polygon(cw, cw + s.get_value() * A0, cw + s.get_value() * (A0 + B0), cw + s.get_value() * B0, stroke_width=0, fill_color=TEAL_, fill_opacity=0.5))
        vt = T("volume of one cell", S_SMALL, SOFT).move_to(np.array([x1, 0.1, 0]), aligned_edge=LEFT)
        vn = DecimalNumber(s0 * s0 * DET, num_decimal_places=2, font_size=34, color=TEAL_, edge_to_fix=LEFT)
        vn.add_updater(lambda m: m.set_value(s.get_value() ** 2 * DET).move_to(np.array([x1 + 2.9, 0.1, 0]), aligned_edge=LEFT)); vn.update()
        dt = T("dimension", S_SMALL, SOFT).move_to(np.array([x1, -0.5, 0]), aligned_edge=LEFT)
        dn = MathTex("2", font_size=34, color=INK).move_to(np.array([x1 + 2.9, -0.5, 0]), aligned_edge=LEFT)
        st = T("slope", S_LABEL, INK, SEMIBOLD).move_to(np.array([x1, -1.3, 0]), aligned_edge=LEFT)
        sn = DecimalNumber(slope_of(s0), num_decimal_places=2, font_size=44, color=TEAL_, edge_to_fix=LEFT)
        sn.add_updater(lambda m: m.set_value(slope_of(s.get_value())).move_to(np.array([x1 + 2.9, -1.3, 0]), aligned_edge=LEFT)); sn.update()
        self.do(571.9, Write(fS), FadeOut(va), FadeOut(vb), run_time=1.0)
        self.add(cell); self.play(FadeIn(cell), FadeIn(vt), FadeIn(vn), fS[1].animate.set_color(TEAL_), run_time=0.7)
        self.do(575.4, FadeIn(dt), FadeIn(dn), run_time=0.4)
        gx = 5.4; g0, g1 = -2.6, 0.5
        def gy(v): return g0 + v / 1.2 * (g1 - g0)
        gauge = VGroup(Line(np.array([gx, g0, 0]), np.array([gx, g1, 0]), color=AXIS, stroke_width=3),
                       *[Line(np.array([gx - 0.1, gy(v), 0]), np.array([gx + 0.1, gy(v), 0]), color=AXIS, stroke_width=2) for v in (0, 0.4, 0.8, 1.2)])
        gl2 = VGroup(*[T(f"{v:.1f}", S_MIN, MUTED).move_to(np.array([gx - 0.3, gy(v), 0]), aligned_edge=RIGHT) for v in (0, 0.4, 0.8, 1.2)])
        gbar = always_redraw(lambda: Line(np.array([gx, g0, 0]), np.array([gx, gy(slope_of(s.get_value())), 0]), color=TEAL_, stroke_width=10))
        gmark = always_redraw(lambda: Triangle(color=TEAL_, fill_color=TEAL_, fill_opacity=1, stroke_width=0).scale(0.12).rotate(PI / 2).move_to(np.array([gx + 0.3, gy(slope_of(s.get_value())), 0])))
        self.do(576.2, FadeIn(st), FadeIn(sn), Create(gauge), FadeIn(gl2), FadeIn(gbar), FadeIn(gmark), run_time=0.6)
        # ---- 577.0  a lattice with smaller cells has a larger slope
        dyn = always_redraw(lambda: VGroup(*[Dot(cw + p, radius=0.055, color=TEAL_) for _, _, _, p in grid(s.get_value() * A0, s.get_value() * B0, half)]))
        self.remove(lat); self.add(dyn)
        self.do(577.2, s.animate.set_value(0.38), run_time=1.8)
        self.do(579.3, s.animate.set_value(0.8), run_time=1.2)
        self.play(s.animate.set_value(s0), run_time=0.6)

        # ---- 581.4  one of the numbers of the list is the slope of a lattice, the first lattice
        vn.clear_updaters(); sn.clear_updaters()
        self.remove(dyn, cell, gbar, gmark)
        cell0 = Polygon(cw, cw + s0 * A0, cw + s0 * (A0 + B0), cw + s0 * B0, stroke_width=0, fill_color=TEAL_, fill_opacity=0.5)
        first = VGroup(frame, cell0, lat); self.add(first)
        gbar0 = Line(np.array([gx, g0, 0]), np.array([gx, gy(slope_of(s0)), 0]), color=TEAL_, stroke_width=10); self.add(gbar0)
        k = 1.0 / half; Fc = np.array([L + 1.5, 0.4, 0])
        self.at(581.1); self.play(FadeOut(fS, vt, vn, dt, dn, st, gauge, gl2, gbar0, t1, ex), first.animate.scale(k).move_to(Fc), run_time=0.7)
        t2 = head("The list of real numbers")
        tb = RoundedRectangle(width=6.1, height=4.0, corner_radius=0.2, color=AXIS, stroke_width=2, fill_color=CARD, fill_opacity=1).move_to(np.array([3.55, -0.25, 0]))
        tt = T("the list", S_SMALL, MUTED).move_to(np.array([0.85, 1.38, 0]), aligned_edge=LEFT)
        def trow(y, sym, text, color):
            return VGroup(MathTex(sym, font_size=36, color=color).move_to(np.array([1.2, y, 0])), T(text, S_SMALL, INK).move_to(np.array([1.85, y, 0]), aligned_edge=LEFT))
        r1, r2, r3 = trow(0.8, r"\mu_0", "the slope of the first lattice", TEAL_), trow(-0.25, r"\mu_u", "one slope for each further lattice u", LIGHT_TEAL), trow(-1.3, r"h_u", "one height bound for each map", INK)
        def slot(y, i): return np.array([1.85 + 0.95 * i, y - 0.42, 0])
        self.play(FadeIn(t2), FadeIn(tb), FadeIn(tt), FadeIn(r1), run_time=0.4)
        self.bring_to_front(sn)
        self.play(sn.animate.scale(26 / 44).move_to(slot(0.8, 0), aligned_edge=LEFT), run_time=0.7)
        self.inside(tb, tt, r1, r2, r3, what="box of the list")
        fl1 = T("the first lattice", S_SMALL, TEAL_).move_to(np.array([L + 0.5, 1.72, 0]), aligned_edge=LEFT)
        self.do(584.9, FadeIn(fl1), Indicate(first, color=TEAL_, scale_factor=1.06), run_time=0.8)
        # ---- 586.6  the list also holds one slope for each of a number of further lattices
        bases = [(np.array([0.19, 0.02, 0]), np.array([0.05, 0.18, 0])), (np.array([0.21, 0.0, 0]), np.array([0.08, 0.2, 0])),
                 (np.array([0.16, 0.03, 0]), np.array([0.03, 0.17, 0])), (np.array([0.2, 0.05, 0]), np.array([0.02, 0.19, 0]))]
        gc = [np.array([L + 0.75 + 1.25 * i, -1.9, 0]) for i in range(4)]
        further = VGroup()
        for c, (a, b) in zip(gc, bases):
            fr = RoundedRectangle(width=1.1, height=1.1, corner_radius=0.1, color=FAINT, stroke_width=2).move_to(c)
            further.add(VGroup(fr, VGroup(*[Dot(c + p, radius=0.03, color=LIGHT_TEAL) for _, _, _, p in grid(a, b, 0.55, 0.06)])))
        # the slope of a further lattice in the units of the first, whose drawing is k times its size
        mus = [-np.log((a[0] * b[1] - a[1] * b[0]) / (k * k)) / 2 for a, b in bases]
        gl3 = T("further lattices", S_SMALL, LIGHT_TEAL).move_to(np.array([L + 0.2, -2.85, 0]), aligned_edge=LEFT)
        self.do(586.6, LaggedStart(*[FadeIn(g, scale=0.6) for g in further], lag_ratio=0.25), FadeIn(gl3), FadeIn(r2), run_time=1.5)
        mun = VGroup(*[DecimalNumber(m_, num_decimal_places=2, font_size=26, color=LIGHT_TEAL).move_to(c) for m_, c in zip(mus, gc)])
        self.play(LaggedStart(*[m_.animate.move_to(slot(-0.25, i), aligned_edge=LEFT) for i, m_ in enumerate(mun)], lag_ratio=0.25), run_time=2.0)
        # ---- 591.4  each further lattice comes with a map that sends every point of it to a point of the first lattice
        maps = VGroup(*[Arrow(c + UP * 0.6, Fc + DOWN * 1.05 + RIGHT * (0.45 * (i - 1.5)), color=SOFT, stroke_width=3, buff=0.05, max_tip_length_to_length_ratio=0.12) for i, c in enumerate(gc)])
        ml = T("further lattices, each with a map into the first", S_SMALL, LIGHT_TEAL).move_to(np.array([L + 0.2, -2.85, 0]), aligned_edge=LEFT)
        self.do(591.4, LaggedStart(*[GrowArrow(m_) for m_ in maps], lag_ratio=0.2), FadeOut(gl3), FadeIn(ml), run_time=1.3)
        aF, bF = k * s0 * A0, k * s0 * B0; a2, b2 = bases[1]
        movers = VGroup(); goals = []
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                movers.add(Dot(gc[1] + i * a2 + j * b2, radius=0.045, color=INK)); goals.append(Fc + (2 * i + j) * aF + j * bF)
        self.do(593.3, FadeIn(movers), run_time=0.3)
        self.play(*[m_.animate.move_to(g) for m_, g in zip(movers, goals)], run_time=1.8)
        self.play(*[Flash(m_, color=INK, flash_radius=0.12, line_length=0.06, num_lines=6) for m_ in movers[::2]], run_time=0.6)
        # ---- 597.4  the height of a map measures, on a logarithmic scale, how much the map can stretch a length
        ru = Line(gc[1], gc[1] + a2, color=ORANGE_, stroke_width=6); ri = Line(Fc, Fc + 2 * aF, color=ORANGE_, stroke_width=6)
        stretch = np.linalg.norm(2 * aF) / np.linalg.norm(a2)
        self.do(597.4, FadeOut(movers), Create(ru), run_time=0.5)
        self.play(TransformFromCopy(ru, ri), run_time=0.9)
        xc = L + 2.9; z = 2.4
        c1 = T("a length", S_MIN, SOFT).move_to(np.array([xc, 1.22, 0]), aligned_edge=LEFT); c2 = T("its image", S_MIN, SOFT).move_to(np.array([xc, 0.8, 0]), aligned_edge=LEFT)
        b1 = Line(np.array([xc + 1.15, 1.22, 0]), np.array([xc + 1.15 + z * np.linalg.norm(a2), 1.22, 0]), color=ORANGE_, stroke_width=6)
        b2_ = Line(np.array([xc + 1.15, 0.8, 0]), np.array([xc + 1.15 + z * np.linalg.norm(2 * aF), 0.8, 0]), color=ORANGE_, stroke_width=6)
        sx = MathTex(rf"\times\,{stretch:.1f}", font_size=28, color=ORANGE_).next_to(b2_, RIGHT, buff=0.2)
        self.play(TransformFromCopy(ru, b1), TransformFromCopy(ri, b2_), FadeIn(c1), FadeIn(c2), run_time=0.8)
        self.do(600.3, FadeIn(sx), run_time=0.4)
        ht = T("height of the map", S_MIN, SOFT).move_to(np.array([xc, 0.3, 0]), aligned_edge=LEFT)
        hv = MathTex(rf"\log {stretch:.1f} \approx {np.log(stretch):.1f}", font_size=28, color=INK).next_to(ht, RIGHT, buff=0.25)
        self.play(FadeIn(ht), Write(hv), run_time=0.8)
        # ---- 602.5  the list also holds a bound for the height of its map, the height bound
        hb = [1.1, 1.2, 1.3, 1.0]; assert hb[1] >= np.log(stretch)
        hn = VGroup(*[DecimalNumber(h_, num_decimal_places=1, font_size=26, color=INK) for h_ in hb])
        hn[1].next_to(hv, DOWN, buff=0.22, aligned_edge=RIGHT)
        hbt = T("a bound for it", S_MIN, SOFT).move_to(np.array([xc, hn[1].get_y(), 0]), aligned_edge=LEFT)
        for i in (0, 2, 3):
            hn[i].move_to(slot(-1.3, i), aligned_edge=LEFT)
        self.do(602.5, FadeIn(r3), FadeIn(hbt), FadeIn(hn[1]), run_time=0.6)
        self.do(604.6, hn[1].animate.move_to(slot(-1.3, 1), aligned_edge=LEFT), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(hn[i], scale=1.5) for i in (0, 2, 3)], lag_ratio=0.25), run_time=0.8)
        self.do(606.8, Indicate(r3, color=ORANGE_, scale_factor=1.06), run_time=0.9)
        ex2 = note("The numbers belong to the drawing.")
        self.play(FadeIn(ex2), run_time=0.3)

        # ---- 609.5  the first condition bounds the slope of the first lattice from above, once for each further lattice
        self.at(608.9); self.play(FadeOut(t2, tb, tt, r1, r2, r3, sn, mun, hn, first, fl1, further, maps, ml, ru, ri, c1, c2, b1, b2_, sx, ht, hv, hbt, ex2), run_time=0.5)
        lv = Levels(L); v = LV; t3 = head("Four conditions"); P = lv.panel
        ex3 = note("A drawing of the conditions. The levels are chosen for the picture.")
        self.play(FadeIn(t3), GrowArrow(lv.axis), FadeIn(lv.axl), FadeIn(ex3), run_time=0.5)
        self.do(609.5, GrowFromCenter(lv.mu0), FadeIn(lv.mu0l), FadeIn(P[0][0]), FadeIn(P[0][1]), FadeIn(P[0][2]), run_time=0.7)
        ref = DashedLine(np.array([lv.X0 + 0.5, Y(v["mu0"]), 0]), np.array([lv.XU[3] + 0.42, Y(v["mu0"]), 0]), color=TEAL_, stroke_width=2, dash_length=0.08)
        def up(x, lo, hi, color=INK):
            return Arrow(np.array([x, Y(lo), 0]), np.array([x, Y(hi), 0]), color=color, stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.12)
        ups = VGroup(*[up(x, v["mu0"], v["mu0"] + h_) for x, h_ in zip(lv.XU, v["h"])])
        hl = VGroup(*[MathTex(rf"h_{i + 1}", font_size=28, color=INK).move_to(np.array([x + 0.3, Y(v["mu0"] + h_ / 2), 0])) for i, (x, h_) in enumerate(zip(lv.XU, v["h"]))])
        self.do(613.4, Create(ref), run_time=0.5)
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(a_), FadeIn(l_)) for a_, l_ in zip(ups, hl)], lag_ratio=0.3), run_time=2.4)
        ceil = Line(np.array([lv.X0 - 0.5, Y(v["C"]), 0]), np.array([lv.XU[3] + 0.42, Y(v["C"]), 0]), color=ORANGE_, stroke_width=5)
        cl = MathTex(r"m\cdot(\text{main term})+\text{errors}", font_size=28, color=ORANGE_).move_to(np.array([lv.X0 - 0.5, Y(v["C"]) + 0.34, 0]), aligned_edge=LEFT)
        self.do(617.8, FadeIn(ceil, shift=DOWN * 0.5), FadeIn(cl), Write(P[0][3]), run_time=1.0)
        self.play(*[Indicate(a_, color=ORANGE_, scale_factor=1.05) for a_ in ups], run_time=0.8)
        # ---- 621.1  the second condition bounds the same slope from below
        self.at(620.6); self.play(FadeOut(ups, hl, ref, ceil, cl), run_time=0.4)
        self.do(621.1, FadeIn(P[1][0]), FadeIn(P[1][1]), Indicate(VGroup(lv.mu0, lv.mu0l), color=TEAL_, scale_factor=1.25), run_time=0.9)
        self.do(623.0, LaggedStart(*[AnimationGroup(GrowFromCenter(m_), FadeIn(l_)) for m_, l_ in zip(lv.mu, lv.mul)], lag_ratio=0.2), run_time=1.3)
        downs = VGroup(*[up(x, m_, m_ - h_) for x, m_, h_ in zip(lv.XU, v["mu"], v["h"])])
        res = VGroup(*[lv.mark(x, m_ - h_, LIGHT_TEAL, 0.56, 4) for x, m_, h_ in zip(lv.XU, v["mu"], v["h"])])
        hl2 = VGroup(*[MathTex(rf"h_{i + 1}", font_size=28, color=INK).move_to(np.array([x + 0.3, Y(m_ - h_ / 2), 0])) for i, (x, m_, h_) in enumerate(zip(lv.XU, v["mu"], v["h"]))])
        self.do(625.5, LaggedStart(*[AnimationGroup(GrowArrow(a_), FadeIn(l_)) for a_, l_ in zip(downs, hl2)], lag_ratio=0.2), run_time=1.3)
        self.play(*[FadeIn(r_, shift=DOWN * 0.2) for r_ in res], run_time=0.5)
        mean = Line(np.array([lv.XU[0] - 0.42, Y(v["md"]), 0]), np.array([lv.XU[3] + 0.42, Y(v["md"]), 0]), color=LIGHT_TEAL, stroke_width=4)
        mnl = T("the average", S_MIN, LIGHT_TEAL).move_to(np.array([(lv.XU[1] + lv.XU[2]) / 2, Y(v["md"]) + 0.3, 0]))
        self.do(627.6, FadeOut(downs), FadeOut(hl2), *[r_.animate.move_to(np.array([r_.get_x(), Y(v["md"]), 0])) for r_ in res], run_time=0.8)
        self.play(FadeIn(mean), FadeOut(res), FadeIn(mnl), run_time=0.4)
        # ---- 629.5  that average, minus the logarithm of the number of further lattices and minus some corrections
        xd = lv.XU[3] + 0.6
        d1 = up(xd, v["md"], v["md"] - v["log"], LIGHT_TEAL); d2 = up(xd, v["md"] - v["log"], v["md"] - v["lc"], LIGHT_TEAL)
        l1 = MathTex(r"\log J", font_size=26, color=LIGHT_TEAL).move_to(np.array([xd + 0.25, Y(v["md"] - v["log"] / 2), 0]), aligned_edge=LEFT)
        l2 = T("corrections", S_MIN, LIGHT_TEAL).move_to(np.array([xd + 0.25, Y(v["md"] - v["log"] - v["corr"] / 2), 0]), aligned_edge=LEFT)
        low = DashedLine(np.array([lv.X0 - 0.5, Y(v["md"] - v["lc"]), 0]), np.array([xd, Y(v["md"] - v["lc"]), 0]), color=LIGHT_TEAL, stroke_width=3, dash_length=0.1)
        self.do(629.5, Write(P[1][3][0]), run_time=1.2)
        self.do(630.9, GrowArrow(d1), FadeIn(l1), run_time=0.7)
        self.do(632.4, GrowArrow(d2), FadeIn(l2), run_time=0.7)
        self.play(Create(low), run_time=0.6)
        # ---- 634.1  is at most the slope of the first lattice
        self.do(634.1, Write(P[1][3][1]), Indicate(lv.mu0, color=INK, scale_factor=1.15), low.animate.set_stroke(INK), run_time=1.0)
        # ---- 636.6  two more of the eleven conditions connect the lattices to the m weighted sums over primes
        self.at(636.1); self.play(FadeOut(mean, mnl, d1, d2, l1, l2, low), run_time=0.4)
        self.do(636.6, FadeIn(lv.sums, shift=LEFT * 0.4), FadeIn(lv.sumsl), run_time=0.8)
        self.play(Indicate(VGroup(lv.sums, lv.sumsl), color=BLUE_, scale_factor=1.12), run_time=0.8)
        # ---- 640.9  one says that a certain number lies below the slope of every further lattice, the bridge number
        rise = lv.beta.copy().move_to(np.array([lv.beta.get_x(), Y(2.0), 0]))  # it starts above the name of the first slope
        self.do(640.9, FadeIn(P[2][0]), FadeIn(P[2][1]), FadeIn(P[2][2]), FadeIn(rise), run_time=0.5)
        self.play(rise.animate.move_to(lv.beta.get_center()), run_time=1.6)
        self.remove(rise); self.add(lv.beta)
        self.play(FadeIn(lv.betal), Write(P[2][3]), *[Indicate(m_, color=INK, scale_factor=1.2) for m_ in lv.mu], run_time=0.9)
        self.do(645.6, FadeIn(lv.betan, shift=UP * 0.1), Indicate(lv.betal, color=PURPLE_, scale_factor=1.3), run_time=0.8)
        # ---- 648.1  the other says that the m weighted sums over primes together are at most the bridge number plus a loss
        self.do(648.1, FadeIn(P[3][0]), FadeIn(P[3][1]), Create(lv.carry), run_time=0.8)
        self.do(650.6, Create(lv.lossb), FadeIn(lv.lossl), run_time=0.7)
        self.play(Write(P[3][3]), Indicate(lv.sums, color=INK, scale_factor=1.2), run_time=1.0)
        self.at(654.3)
