"""The breaths of Part 3, six and a half seconds without narration before a station and before the last scene.

A breath looks at the map of the formal text. The camera flies over the landscape of the proof
explorer, with the names of its folders, from the file of the station that ended to the file of
the station that comes. On arrival the file is lit, the files it rests on turn orange and the
files built on it turn green, rings spread from the file, and the camera moves closer. The route map in the corner moves on
by one station, and a caption names the folder and the file and says what the file holds.
The landscape writes the names of its large folders only, so the caption gives the folders that
the folder of the file lies in, and a tag at the file gives the name of its own folder.

A breath has its own clock, which starts at zero, because no narration runs under it. Its last
frame shows the corner line and the route map of the scene that follows, so the two join without
a jump. The files of the stations are those of the table at the end of docs/episode3/video_script.md.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part3_common import *  # noqa: E402,F401,F403

RESTS, BUILT = "#E8662F", "#27B583"  # the colours of the landscape for the files a file rests on and the files built on it
LENGTH = 6.5   # seconds of a breath
SKIP = 0.5     # the second of the camera run at which a breath begins
GAIN = 0.5     # the brightness of the landscape behind a breath, half of the brightness of the recording
CLICK = 3.2    # the second of the camera run at which the file is lit

# station -> (the folders that the file lies in, outermost first, the file, what the file holds, in lines that follow the words about the folder and the file)
# The folders are those of the paths of the files under src/ in the formal text.
PLACES = {
    1: (["Development", "Automorphic Arithmetic", "Dedekind L Functions", "Landau Theorems"], "Zero Free Of Rpow Window", ["holds the step from a ceiling on windows", "to the statement about zeros."]),
    2: (["Development", "Automorphic Arithmetic", "Mean Square Bounds"], "Pair Share", ["holds the count that finds the two primes."]),
    3: (["Development", "Automorphic Arithmetic", "Dedekind L Functions", "Landau Theorems"], "Ch Balance", ["holds the identity between classes and characters."]),
    5: (["Formalism", "Local To Global", "Divisibility"], "Numbers Link", ["holds the bound for one lift."]),
    6: (["Formalism", "Size Window Brackets", "Chain Slope Windows"], "Lipschitz Weight And Minimum", ["holds the step from the total error to the exponent."]),
    7: (["Development", "Automorphic Arithmetic", "Character Boxes"], "Main Conclusion", ["holds the statement that carries the five theorems."]),
}


def breath_veil(u, v):
    """Keep the top line of the frame nearly clear of the landscape, for the corner line and the route map."""
    w = np.clip((0.36 - v) / 0.16, 0, 1)
    return 1 - 0.97 * w * w * (3 - 2 * w)


class Breath(Timed):
    N = 1        # the station that comes, and 7 for the last scene
    START = 0.0

    def construct(self):
        n = self.N; trail, file, holds = PLACES[n]; folder = trail[-1]
        head = "How the stations fit together" if n == 7 else f"Station {n} · {STATIONS[n - 1]}"
        k = kicker(head, MUTED).to_corner(UL, buff=0.5); L = k.get_left()[0]
        c0, d0, c1, d1 = (n - 1, max(n - 2, 0), n, n - 1) if n < 7 else (6, 5, 0, 6)
        end = route_map(c1, d1).to_corner(UR, buff=0.5); rm = route_map(c0, d0); rm.shift(end[0].get_center() - rm[0].get_center())
        # ---- the caption in the lower left corner
        mark = badge("The goal of the route in the formal text" if n == 7 else f"Station {n} in the formal text")
        name = H(folder, 40)
        where = T("inside " + " › ".join(trail[:-1]), S_MIN, MUTED)
        text = lines(f"In this folder, the file {file}", *holds, size=S_SMALL, color=SOFT)
        cap = VGroup(mark, name, where, text).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        key = VGroup()
        for color, words in ((RESTS, "the files it rests on"), (BUILT, "the files built on it"))[:1 if n == 7 else 2]:  # nothing is built on the summit
            d = Dot(radius=0.07, color=color); d._free = True
            key.add(VGroup(d, T(words, S_MIN, MUTED)).arrange(RIGHT, buff=0.14))
        key.arrange(RIGHT, buff=0.5)
        block = VGroup(cap, key).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        # a panel that lets a little of the landscape through, so the names of the folders pass behind it with a clean edge
        panel = RoundedRectangle(width=max(block.width + 0.64, 6.1), height=block.height + 0.64, corner_radius=0.14, stroke_color=FAINT, stroke_width=2, fill_color=CARD, fill_opacity=1)
        panel.move_to(np.array([L, -3.56, 0]), aligned_edge=DL); block.move_to(panel.get_left() + RIGHT * 0.32, aligned_edge=LEFT)
        self.inside(panel, cap, key, what="panel of the caption")
        # The landscape fades out towards the panel, so a folder name ends softly before the edge of the panel.
        W, Hh = config.frame_width, config.frame_height
        pu = (panel.get_right()[0] + W / 2) / W; pv = (Hh / 2 - panel.get_top()[1]) / Hh
        def veil(u, v):
            near = np.clip((pu + 0.14 - u) / 0.14, 0, 1) * np.clip((v - pv + 0.1) / 0.1, 0, 1)
            return breath_veil(u, v) * (1 - near * near * (3 - 2 * near))
        land = Footage(self, f"b{n}", start=0.0, skip=SKIP, veil=veil)
        self.add(k, rm); self.bring_to_back(land)
        # ---- the camera sets off, the caption comes in, and the route map moves on by one station
        step = []
        for i in range(6):
            a0 = 1.0 if (i + 1 == c0 or i + 1 <= d0) else 0.32; a1 = 1.0 if (i + 1 == c1 or i + 1 <= d1) else 0.32
            if a0 != a1:
                step.append(light(rm[0][i], a0, a1))
            step.append(Transform(rm[2][i], end[2][i]))
        self.play(land.lit(GAIN), FadeIn(panel), FadeIn(block), run_time=0.5)
        self.play(*step, run_time=0.8)
        # ---- the camera arrives, and the file is lit with the files it rests on and the files built on it
        # The file sits in the middle of the frame. Rings spread from it and fade, so no mark stays on the folder names that the landscape writes beside a file.
        core = Dot(ORIGIN, radius=0.05, color=INK); core._free = True
        def ping():
            r = Circle(radius=0.07, color=INK, stroke_width=4); r._free = True
            return r.animate(rate_func=rush_from).scale(9).set_stroke(opacity=0, width=1)
        # the name of the folder of the file, at the file, on a small plate with a leader
        tt = T(folder, S_MIN, INK, SEMIBOLD); plate = RoundedRectangle(width=tt.width + 0.36, height=tt.height + 0.3, corner_radius=0.08, stroke_color=AXIS, stroke_width=1.5, fill_color=BG, fill_opacity=0.88)
        tag = VGroup(plate, tt).move_to(np.array([0.75, 0.62, 0]), aligned_edge=DL); tt.move_to(plate)
        lead = Line(np.array([0.1, 0.1, 0]), plate.get_corner(DL) + UR * 0.05, color=INK, stroke_width=2); lead._free = True; plate._free = True
        self.at(CLICK - SKIP - 0.05)
        if n == 7:  # the whole landscape under the summit turns orange, and the landscape names the summit itself
            core.set_opacity(0); self.wait(1.7)
        else:
            self.play(FadeIn(core, scale=3), run_time=0.2)
            self.play(LaggedStart(ping(), ping(), lag_ratio=0.45), run_time=0.9)
            self.play(ping(), Create(lead), FadeIn(tag), run_time=0.6)
        # ---- the landscape gives way to the scene that follows
        self.at(LENGTH - 0.45)
        self.play(land.lit(0.0), FadeOut(panel), FadeOut(block), FadeOut(core), *([] if n == 7 else [FadeOut(tag), FadeOut(lead)]), run_time=0.4)
        self.remove(land, land.gain)
        self.at(LENGTH)


class Breath1(Breath):
    N = 1


class Breath2(Breath):
    N = 2


class Breath3(Breath):
    N = 3


class Breath5(Breath):
    N = 5


class Breath6(Breath):
    N = 6


class Breath7(Breath):
    N = 7
