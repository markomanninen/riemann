"""The interlude of Part 3, six seconds without narration between stations 3 and 4.

Narration time 544.68 to 550.68 s. The route map grows from its corner to the middle of the frame,
the first three stations are ticked, and the fourth station plays its small animation. Behind the
texts, faint and without the names of its folders, the camera flies over the landscape of the
formal text to the file of the fourth station, Ch Top, which is then lit with the files it rests
on and the files built on it.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403


class Interlude(Timed):
    START = 544.68

    def construct(self):
        k, rm = self.header(3)
        set_alpha(rm[0][3], 1.0)  # station 3 ended with the fourth pictogram lit
        land = Footage(self, "b4", start=self.START, skip=0.5); self.bring_to_back(land)
        self.wait(0.2)
        self.play(FadeOut(k), rm.animate.scale(2.6).move_to(np.array([0, 1.35, 0])), land.lit(0.3), run_time=1.0)
        items, line, ticks = rm
        checks = VGroup()
        for i in range(3):
            c = VMobject(color=GREEN_, stroke_width=5).set_points_as_corners([np.array([-0.13, 0.02, 0]), np.array([-0.03, -0.1, 0]), np.array([0.15, 0.13, 0])])
            checks.add(c.move_to(np.array([items[i].get_x(), line.get_y() - 0.4, 0])))
        four = items[3]
        self.play(LaggedStart(*[Create(c) for c in checks], lag_ratio=0.3), ticks[2].animate.set_color(GREEN_), ticks[3].animate.set_color(ORANGE_).scale(1.4), run_time=0.9)
        top, bot = four.parts["top"], four.parts["bot"]
        st = kicker("The fourth station").move_to(np.array([0, -0.75, 0]))
        name = H("One slope between two bounds", 52).move_to(np.array([0, -1.4, 0]))
        q = T("How far can the m weighted sums over primes exceed their main terms?", S_LABEL, SOFT).move_to(np.array([0, -2.3, 0]))
        self.play(top.animate.shift(DOWN * 0.42), bot.animate.shift(UP * 0.42), FadeIn(st), FadeIn(name, shift=UP * 0.15), run_time=0.8)
        self.play(top.animate.shift(UP * 0.42), bot.animate.shift(DOWN * 0.42), FadeIn(q), run_time=0.8)
        self.play(Indicate(four, color=ORANGE_, scale_factor=1.15), run_time=0.9)
        self.at(550.68)
