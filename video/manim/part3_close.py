"""The close of Part 3, the two closing sentences and the credits.

Narration 1228.05 to 1237.81 s, and sixteen seconds of credits after it, to 1253.81 s. Behind both
lies the landscape of the formal text. A line runs from the summit through the files of the
stations, to the right of the sentences. For the credits the landscape moves to the middle, grows
until it fills the frame and turns slowly, at a seventh of its brightness.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403


def reader(s=1.0, color=INK):
    """A small figure of a person who reads."""
    head = Circle(radius=0.11, color=color, stroke_width=3)
    body = ArcBetweenPoints(np.array([-0.2, -0.42, 0]), np.array([0.2, -0.42, 0]), angle=-PI * 0.95, color=color, stroke_width=3)
    return VGroup(head, body).scale(s)


class Close(Timed):
    START = 1228.05

    def construct(self):
        k = kicker("Predicting Primes · Part 3", MUTED).to_corner(UL, buff=0.5); L = k.get_left()[0]
        rm = route_map(0, 6).to_corner(UR, buff=0.5); self.add(k, rm)
        # ---- 1228.5  the reading has begun, and its first reader was a machine
        a = para(VGroup(H("The reading has begun,", 40), H("and its first reader was a machine.", 40)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)).move_to(np.array([L, 1.95, 0]), aligned_edge=LEFT)
        b = para(VGroup(H("What the claimed proof needs next", 40, ORANGE_), H("is people who check that reading,", 40, ORANGE_), H("one station at a time.", 40, ORANGE_)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)).move_to(np.array([L, 0.15, 0]), aligned_edge=LEFT)
        row = VGroup(*[f(0.7) for f in PICS]).arrange(RIGHT, buff=1.1).move_to(np.array([0, -1.95, 0]))
        for r_ in row:
            set_alpha(r_, 0.3)
        def veil(u, v):
            """Let the drawing fade out towards the left edge of the run, which lies inside the frame while the run stands to the right."""
            w_ = np.clip(u / 0.14, 0, 1); return w_ * w_ * (3 - 2 * w_)
        land = Footage(self, "close", start=1228.05, veil=veil); side = ValueTracker(3.2)
        land.add_updater(lambda m, dt: m.move_to(np.array([side.get_value(), 0, 0]))); land.move_to(np.array([3.2, 0, 0]))
        self.bring_to_back(land)
        self.do(1228.5, Write(a), FadeIn(row), land.lit(0.4), run_time=1.8)
        self.do(1232.3, Write(b[0]), run_time=1.3)
        self.play(Write(b[1]), run_time=1.3)
        people = VGroup(*[reader(0.9).move_to(np.array([r_.get_x(), -3.05, 0])) for r_ in row])
        self.do(1235.4, Write(b[2]), LaggedStart(*[AnimationGroup(light(r_, 0.3, 1.0), FadeIn(p_, shift=UP * 0.15)) for r_, p_ in zip(row, people)], lag_ratio=0.35), run_time=2.2)
        # ---- 1237.8  the credits
        self.at(1238.2); self.play(FadeOut(a, b, row, people), land.lit(0.14), side.animate.set_value(0.0), run_time=1.2)
        title = H("Predicting Primes · Part 3", 44).move_to(np.array([L, 2.3, 0]), aligned_edge=LEFT)
        def block(x, y, head, rows):
            g = VGroup(kicker(head).move_to(np.array([x, y, 0]), aligned_edge=LEFT))
            body = para(VGroup(*[T(s_, S_MIN, INK if i == 0 else SOFT, SEMIBOLD if i == 0 else NORMAL) for i, s_ in enumerate(rows)]).arrange(DOWN, buff=0.11, aligned_edge=LEFT))
            g.add(body.next_to(g[0], DOWN, buff=0.22, aligned_edge=LEFT)); return g
        x2 = 0.4
        blocks = [block(L, 1.61, "The claimed proof", ["Levent Alpöge, “remark”, and the Lean code", "published on 20 November 2026", "Figures of the code come from counts of its files", "and from the notes of the people who check it."]),
                  block(x2, 1.61, "The reader's map", ["Written by an AI model from the formal text,", "checked against it by further runs of the model", "and by a model of another maker.", "No mathematician has checked it yet."]),
                  block(L, -0.26, "Pictures", ["Drawn with Manim, with camera runs over the formal", "text from the proof explorer of this project.", "Each example uses small computed numbers and is marked."]),
                  block(x2, -0.26, "Narration", ["AI-generated voice (NotebookLM),", "from an original script"]),
                  block(L, -1.82, "Figures", ["Counts of files and declarations", "as of 24 November 2026, the day this part describes.", "On 25 November a condensed edition replaced that text."]),
                  block(x2, -1.82, "Status", ["A claimed proof. On 24 November 2026", "the end-to-end run of the machine checks", "had not finished."])]
        cr = T("© 2026 Marko T. Manninen", S_SMALL, INK, SEMIBOLD).move_to(np.array([L, -3.4, 0]), aligned_edge=LEFT)
        # a panel under the credits, slightly transparent, so no line of the landscape crosses a row of text
        panel = RoundedRectangle(width=config.frame_width - 0.5, height=4.95, corner_radius=0.14, stroke_color=FAINT, stroke_width=2, fill_color=BG, fill_opacity=0.82).move_to(np.array([0, -0.525, 0])); panel._free = True
        self.play(FadeIn(title), FadeIn(panel), run_time=0.7)
        for when, blk in zip((1239.8, 1241.0, 1242.2, 1243.4, 1244.6, 1245.6), blocks):
            self.do(when, FadeIn(blk, shift=UP * 0.1), run_time=0.7)
        self.do(1246.8, FadeIn(cr), run_time=0.7)
        self.at(1253.81)
