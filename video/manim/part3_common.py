"""Shared theme and helpers of the Manim scenes of Part 3.

The scenes are timed by the narration. A scene knows the moment of the narration at which it
starts, and every animation is placed at a moment of the narration with at().
"""
from pathlib import Path

import manimpango
import numpy as np
from manim import *
from PIL import Image

FONTS = Path(__file__).resolve().parent.parent / "fonts"
FOOTAGE = Path(__file__).resolve().parent.parent.parent / "work" / "footage"  # frames of the camera runs, written by episode3_manim.py footage
for f in FONTS.glob("*.ttf"):
    manimpango.register_font(str(f))

BG = "#101418"; INK = "#EDE8DA"; MUTED = "#8C9199"; FAINT = "#2A313A"; CARD = "#171C22"; AXIS = "#5A626D"
BLUE_ = "#58C4DD"; ORANGE_ = "#FFD866"; GREEN_ = "#7BD88F"; RED_ = "#FF7A6B"; PURPLE_ = "#B79CF2"; TEAL_ = "#5FD0C0"; SOFT = "#C9CED6"
config.background_color = BG
# The words inside a formula are set in Inter, the type of the other texts, and the symbols stay in the type of TeX.
_tex = TexTemplate(tex_compiler="xelatex", output_format=".xdv")
_tex.add_to_preamble(r"\usepackage{fontspec}" + "\n" + r"\newfontfamily\inter[Path=" + str(FONTS) + r"/,UprightFont=Inter-Regular.ttf,Scale=0.86]{Inter}" + "\n"
                     + r"\renewcommand{\text}[1]{\mathchoice{\mbox{\inter #1}}{\mbox{\inter #1}}{\mbox{\scriptsize\inter #1}}{\mbox{\tiny\inter #1}}}")
config.tex_template = _tex
SPOKEN = ["the first station", "the station of the auxiliary field", "the station of the primes in classes", "the station of the slope", "the station of the chain of lifts", "the station of the exponent"]  # as the narrator names them
STATIONS = ["A statement about zeros", "An auxiliary field", "Primes in classes", "One slope between two bounds", "A chain of lifts", "The exponent one half"]


def T(s, size=24, color=INK, weight=NORMAL, font="Inter", **kw):
    return Text(s, font=font, font_size=size, color=color, weight=weight, **kw)


def H(s, size=44, color=INK):
    """A heading in the serif of the series."""
    return Text(s, font="EB Garamond SemiBold", font_size=size, color=color)


# Sizes of text in a frame of 1280 by 720. Nothing on the screen is smaller than S_MIN.
S_LABEL, S_SMALL, S_MIN = 22, 18, 16
# Distances in units of the frame, which is 8 units high.
PAD_TEXT = 0.14          # the least distance between a text and a drawn line or the edge of a shape
PAD_BOX = 0.25           # the least padding between the border of a box and what stands in it
GAP_TEXT = 0.2           # the least distance between two texts that stand under one another and are no one block
SAFE_X, SAFE_Y = 0.45, 0.38  # the margins of the frame that stay empty
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def pow10(n):
    """Ten to a power, written with a raised exponent."""
    return "10" + str(int(round(n))).translate(SUP)


def lines(*rows, size=S_SMALL, color=INK, buff=0.12, align=LEFT, weight=NORMAL):
    """Lines of text under one another with one line spacing, aligned on one edge."""
    return para(VGroup(*[T(r, size, color, weight) for r in rows]).arrange(DOWN, buff=buff, aligned_edge=align))


def para(group):
    """Mark the texts of a group as one block, so the layout check allows their own line spacing."""
    for t in group.get_family():
        if isinstance(t, (Text, MathTex)):
            t._para = id(group)
    return group


def kicker(s, color=ORANGE_):
    return Text(s.upper(), font="Inter", font_size=16, color=color, weight=SEMIBOLD)


def badge(s, color=ORANGE_, size=S_MIN, gap=0.028):
    """A line of capitals with space between the letters, the kicker of the title cards of the series."""
    t = Text(s.upper(), font="Inter", font_size=size, color=color, weight=SEMIBOLD)
    for i, g in enumerate(t.submobjects):
        g.shift(RIGHT * gap * i)
    return t


def pill(s, fg=BG, bg=ORANGE_, size=S_MIN):
    """A filled label with round ends, the coloured mark of the part on the cover of the series."""
    t = Text(s.upper(), font="Inter", font_size=size, color=fg, weight=BOLD)
    h = t.height + 2 * PAD_TEXT + 0.04
    r = RoundedRectangle(width=t.width + 0.52, height=h, corner_radius=h / 2 - 0.001, stroke_width=0, fill_color=bg, fill_opacity=1)
    return VGroup(r, t.move_to(r))


def title_veil(u, v):
    """The share of a camera run that shows on a title card, as on the title card of Part 2.

    The run fades out towards the left, where the title stands, and towards the top line. It is
    lowered to three quarters as a whole. u runs across the frame and v down it, both from 0 to 1.
    """
    left = 1 - np.clip(1 - u / 0.72, 0, 1) ** 1.4 * 0.97
    w = np.clip((0.189 - v) / 0.1, 0, 1); top = 1 - 0.95 * w * w * (3 - 2 * w)
    return 0.75 * left * top


def primes_from(start, count):
    out, n = [], start
    while len(out) < count:
        if n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1)):
            out.append(n)
        n += 1
    return out


def legendre(a, p):
    """The quadratic character of the prime p at a, which is 1, -1 or 0."""
    v = pow(a % p, (p - 1) // 2, p)
    return -1 if v == p - 1 else v


# ----------------------------------------------------------------------------- pictograms of the six stations
def pic_zeros(s=1.0):
    strip = Rectangle(width=0.9, height=1.2, stroke_color=AXIS, stroke_width=2, fill_color=CARD, fill_opacity=1)
    line = Line(strip.get_bottom(), strip.get_top(), color=ORANGE_, stroke_width=2.5)
    dots = VGroup(*[Dot(line.point_from_proportion(u), radius=0.045, color=INK) for u in (0.2, 0.42, 0.6, 0.83)])
    axis = Line(LEFT * 0.75, RIGHT * 0.75, color=AXIS, stroke_width=2).next_to(strip, DOWN, buff=0.16)
    br = Line(LEFT * 0.28, RIGHT * 0.28, color=ORANGE_, stroke_width=5).next_to(axis, UP, buff=0.05).shift(RIGHT * 0.25)
    g = VGroup(strip, line, dots, axis, br).scale(s); g.parts = dict(strip=strip, line=line, dots=dots, bracket=br)
    return g


def pic_field(s=1.0):
    rng = np.random.default_rng(7); ring = Circle(radius=0.68, color=AXIS, stroke_width=2)
    pts = [np.array([0.56 * np.sqrt(r) * np.cos(a), 0.56 * np.sqrt(r) * np.sin(a), 0]) for r, a in zip(rng.random(34), rng.random(34) * TAU)]
    outer = VGroup(*[Dot(p, radius=0.035, color=RED_) for p in pts if np.linalg.norm(p) > 0.3])
    core = VGroup(*[Dot(p, radius=0.045, color=GREEN_) for p in pts if np.linalg.norm(p) <= 0.3])
    inner = Circle(radius=0.32, color=GREEN_, stroke_width=2)
    g = VGroup(ring, outer, inner, core).scale(s); g.parts = dict(ring=ring, outer=outer, core=core, inner=inner)
    return g


def pic_classes(s=1.0):
    cols = VGroup(); colors = [BLUE_, PURPLE_, TEAL_, ORANGE_]
    for i, c in enumerate(colors):
        col = VGroup(*[Square(0.2, stroke_width=0, fill_color=c, fill_opacity=0.9) for _ in range([4, 2, 3, 5][i])]).arrange(UP, buff=0.04)
        cols.add(col)
    cols.arrange(RIGHT, buff=0.1, aligned_edge=DOWN)
    base = Line(cols.get_corner(DL) + LEFT * 0.1, cols.get_corner(DR) + RIGHT * 0.1, color=AXIS, stroke_width=2).shift(DOWN * 0.06)
    g = VGroup(cols, base).scale(s); g.parts = dict(cols=cols)
    return g


def pic_slope(s=1.0):
    a, b = np.array([0.34, 0.06, 0]), np.array([0.12, 0.3, 0])
    pts = VGroup(*[Dot(i * a + j * b, radius=0.03, color=TEAL_) for i in range(-1, 3) for j in range(-1, 3)])
    cell = Polygon(ORIGIN, a, a + b, b, stroke_width=0, fill_color=TEAL_, fill_opacity=0.5)
    lat = VGroup(cell, pts).move_to(ORIGIN)
    bar = Line(LEFT * 0.5, RIGHT * 0.5, color=INK, stroke_width=4)
    top = Line(LEFT * 0.62, RIGHT * 0.62, color=ORANGE_, stroke_width=3).shift(UP * 0.72)
    bot = Line(LEFT * 0.62, RIGHT * 0.62, color=GREEN_, stroke_width=3).shift(DOWN * 0.72)
    g = VGroup(lat, bar, top, bot).scale(s); g.parts = dict(top=top, bot=bot, bar=bar)
    return g


def pic_lifts(s=1.0):
    boxes = VGroup(*[Square(0.2 + 0.09 * i, color=PURPLE_, stroke_width=2.5, fill_color=CARD, fill_opacity=1) for i in range(4)]).arrange(RIGHT, buff=0.14, aligned_edge=DOWN)
    links = VGroup(*[Line(boxes[i].get_right(), boxes[i + 1].get_left(), color=ORANGE_, stroke_width=2.5) for i in range(3)])
    g = VGroup(links, boxes).scale(s).move_to(ORIGIN); g.parts = dict(boxes=boxes)
    return g


def pic_half(s=1.0):
    ax = VGroup(Line(ORIGIN, RIGHT * 1.3, color=AXIS, stroke_width=2), Line(ORIGIN, UP * 1.1, color=AXIS, stroke_width=2))
    u = np.linspace(0.14, 1, 40)
    fall = VMobject(color=BLUE_, stroke_width=3).set_points_smoothly([np.array([1.3 * x, min(1.05, 0.11 / x), 0]) for x in u])
    rise = VMobject(color=GREEN_, stroke_width=3).set_points_smoothly([np.array([1.3 * x, 0.95 * x, 0]) for x in u])
    xm = np.sqrt(0.11 / 0.95); dot = Dot(np.array([1.3 * xm, 0.95 * xm, 0]), radius=0.06, color=ORANGE_)
    g = VGroup(ax, fall, rise, dot).scale(s).move_to(ORIGIN); g.parts = dict(dot=dot)
    return g


PICS = [pic_zeros, pic_field, pic_classes, pic_slope, pic_lifts, pic_half]


def dial(value, r=0.2, color=INK):
    """A small clock face whose hand shows a value on the unit circle. None stands for the value zero."""
    face = Circle(radius=r, color=AXIS, stroke_width=2, fill_color=CARD, fill_opacity=1)
    if value is None:
        return VGroup(face, Dot(face.get_center(), radius=r * 0.22, color=MUTED))
    hand = Line(face.get_center(), face.get_center() + r * 0.85 * np.array([value.real, value.imag, 0]), color=color, stroke_width=3.5)
    return VGroup(face, hand)


def light(piece, a0=0.32, a1=1.0, **kw):
    """An animation that brings a dimmed drawing to its full strength, or dims it with a1 below a0."""
    return UpdateFromAlphaFunc(piece, lambda m, a: set_alpha(m, a0 + (a1 - a0) * a), **kw)


def stamp(s="As of 24 November 2026", color=ORANGE_):
    """The date of the figures on the screen, as a framed line of capitals.

    The formal text is still being changed and the counts of it change with it, so a figure is
    shown as the narrator says it, with the day on which it stood.
    """
    t = Text(s.upper(), font="Inter", font_size=S_MIN, color=color, weight=SEMIBOLD)
    r = RoundedRectangle(width=t.width + 0.44, height=t.height + 0.34, corner_radius=0.08, color=color, stroke_width=2)
    return VGroup(r, t.move_to(r))


def pulse(m, width=7, **kw):
    """Thicken the outline of a box for a moment, which leaves its fill and the text in it as they are."""
    return m.animate(rate_func=there_and_back, **kw).set_stroke(width=width)


def set_alpha(m, a):
    """Dim a drawing to the share a of its own opacities. A shape without a fill stays without one."""
    for sub in m.family_members_with_points():
        if not hasattr(sub, "_alpha0"):
            sub._alpha0 = (sub.get_stroke_opacity(), sub.get_fill_opacity())
        sub.set_stroke(opacity=sub._alpha0[0] * a); sub.set_fill(opacity=sub._alpha0[1] * a)
    return m


def route_map(cur=0, done=0, s=0.36):
    """The six pictograms on one line, small, for a corner of the frame."""
    items = VGroup()
    for i, f in enumerate(PICS):
        p = set_alpha(f(s), 1.0 if i + 1 == cur or i + 1 <= done else 0.32)
        items.add(p)
    items.arrange(RIGHT, buff=0.34)
    line = Line(items.get_left() + LEFT * 0.1, items.get_right() + RIGHT * 0.1, color=FAINT, stroke_width=2).next_to(items, DOWN, buff=0.12)
    ticks = VGroup(*[Dot([items[i].get_center()[0], line.get_y(), 0], radius=0.05 if i + 1 == cur else 0.035,
                         color=ORANGE_ if i + 1 == cur else (GREEN_ if i + 1 <= done else AXIS)) for i in range(6)])
    return VGroup(items, line, ticks)


class Footage(ImageMobject):
    """A recorded camera run over the landscape of the formal text, as the backmost layer of a scene.

    The frames are in work/footage/NAME. A frame keeps only what the clip drew over its own
    background, multiplied by the gain, and that is laid on the flat background of the scene, so a
    faint landscape shows no bands and the picture has no edge where it ends. The run follows the
    clock of the scene. `start` is the moment of the narration at which second `skip` of the run
    is shown. `veil` is a function of the place in the picture, across and down as shares from 0 to
    1, that gives the share of the drawing to keep there, which keeps a column of text clear. Add the layer with
    bring_to_back, raise its gain with an animation of `gain`, and remove it when its gain is zero.
    """

    def __init__(self, scene, name, start, skip=0.0, veil=None, height=None):
        files = sorted((FOOTAGE / name).glob("*.jpg"))
        if not files:
            raise SystemExit(f"No frames of the camera run {name}. Run episode3_manim.py footage first.")
        self.frames = [str(f) for f in files]; self.made = files[0].stat().st_mtime  # the date is part of what Manim compares before it reuses a rendered animation
        self.start, self.skip, self.shown = start, skip, None
        first = np.asarray(Image.open(self.frames[0]).convert("RGB"))
        # the background of the clip itself, with room for the noise of its encoding
        self.ground = np.median(first.reshape(-1, 3), axis=0).astype(np.float32) + 6
        self.paper = np.array(color_to_int_rgb(BG), np.float32)
        self.veil = None
        if veil is not None:
            u = np.linspace(0, 1, first.shape[1], dtype=np.float32)[None, :]; v = np.linspace(0, 1, first.shape[0], dtype=np.float32)[:, None]
            self.veil = (np.asarray(veil(u, v), np.float32) * np.ones((first.shape[0], first.shape[1]), np.float32))[..., None]
        self.gain = ValueTracker(0.0)
        super().__init__(self.picture(0, 0.0))
        self.scale_to_fit_height(height or config.frame_height)
        self.add_updater(lambda m, dt: m.follow(scene))  # an updater that takes dt also runs while the scene waits

    def picture(self, i, gain):
        x = np.asarray(Image.open(self.frames[i]).convert("RGB"), np.float32) - self.ground
        np.clip(x, 0, None, out=x)
        if self.veil is not None:
            x *= self.veil
        out = np.empty(x.shape[:2] + (4,), np.uint8)
        out[..., :3] = np.clip(self.paper + gain * x, 0, 255); out[..., 3] = 255
        return out

    def follow(self, scene):
        now = scene.START + scene.renderer.time
        i = int(np.clip(round((now - self.start + self.skip) * 30), 0, len(self.frames) - 1)); g = round(float(self.gain.get_value()), 4)
        if (i, g) != self.shown:
            self.pixel_array = self.picture(i, g); self.shown = (i, g)

    def lit(self, value, **kw):
        """An animation that brings the brightness of the run to a value."""
        return self.gain.animate(**kw).set_value(value)


from part3_holds import HOLDS, held  # noqa: E402


class Timed(Scene):
    """A scene whose animations are placed at moments of the narration."""
    START = 0.0  # the moment of the narration at which the scene begins, in seconds of the cut narration

    def at(self, moment):
        """Wait until the moment of the narration. A moment that has passed is left behind without a wait."""
        dt = (moment - self.START) + held(self.START, moment) - self.renderer.time
        if dt > 1 / 30:
            self.wait(dt)

    def hold(self, moment):
        """Go to the moment at which a hold begins. What is played next runs while the narration waits, and at() of a later moment waits out the rest of the hold."""
        assert moment in HOLDS, f"no hold begins at {moment}"
        dt = (moment - self.START) + held(self.START, moment) - self.renderer.time
        if dt > 1 / 30:
            self.wait(dt)

    def do(self, moment, *anims, **kw):
        self.at(moment); self.play(*anims, **kw)

    # ---- the check of texts, paddings and safe areas, run after every animation
    def play(self, *args, **kw):
        super().play(*args, **kw)
        self.audit()

    def _say(self, key, msg):
        seen = self.__dict__.setdefault("_seen", set()); now = self.START + self.renderer.time
        if key not in seen:
            seen.add(key); print(f"LAYOUT CHECK {int(now // 60)}:{now % 60:04.1f}  {msg}", flush=True)

    def _split(self):
        """The texts on the screen and the drawn shapes that are no part of a text."""
        texts, glyphs, shapes = [], set(), []
        digits = {id(g) for m in self.mobjects for sub in m.get_family() if isinstance(sub, DecimalNumber) for g in sub.get_family()[1:]}
        for m in self.mobjects:
            for sub in m.get_family():
                if id(sub) in digits:  # a digit of a running number, which is read as one text
                    continue
                if isinstance(sub, (Text, MathTex, DecimalNumber)):
                    glyphs.update(id(g) for g in sub.get_family())
                    if sub.submobjects and max(g.get_fill_opacity() for g in sub.family_members_with_points()) > 0.2 and sub.width > 0.05:
                        texts.append(sub)
        for m in self.mobjects:
            for sub in m.family_members_with_points():
                if not isinstance(sub, VMobject) or id(sub) in glyphs or getattr(sub, "_free", False) or any(sub is f for f in getattr(self, "free", [])):
                    continue
                if sub.get_stroke_opacity() * sub.get_stroke_width() > 0.3 or sub.get_fill_opacity() > 0.08:
                    shapes.append(sub)
        return texts, shapes

    @staticmethod
    def _samples(sub):
        """Points along the outline of a shape, about 0.08 units apart."""
        key = (len(sub.points), float(sub.points.sum()))
        if getattr(sub, "_samples_key", None) != key:
            pts = sub.points; n = len(pts) // 4; out = []
            for p0, p1, p2, p3 in pts[:n * 4].reshape(n, 4, 3):
                k = int(np.clip(np.ceil(np.linalg.norm(p3 - p0) / 0.08), 1, 150)); t = np.linspace(0, 1, k + 1)[:, None]
                out.append(((1 - t) ** 3) * p0 + 3 * ((1 - t) ** 2) * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3)
            sub._samples_key = key; sub._samples = np.concatenate(out)[:, :2] if out else np.zeros((0, 2))
        return sub._samples

    def audit(self):
        """Report what a viewer would see as careless layout.

        A text or a shape outside the safe area, a text below the smallest size, two texts that
        overlap, and a drawn line or the edge of a shape that comes closer to a text than PAD_TEXT.
        The last check also finds a text that stands too close to the border of its own box.
        """
        texts, shapes = self._split()
        fw, fh = config.frame_width / 2 - SAFE_X, config.frame_height / 2 - SAFE_Y
        def name(t):
            if isinstance(t, DecimalNumber):
                return f"the number {t.get_value():.2f} at ({t.get_x():.1f}, {t.get_y():.1f})"
            return getattr(t, "text", None) or t.get_tex_string()
        wide = [m for g in getattr(self, "wide", []) for m in g.get_family()]  # a drawing that pans through the frame behind masks
        for t in texts:
            if any(t is o for o in wide):
                continue
            if t.get_left()[0] < -fw or t.get_right()[0] > fw or t.get_bottom()[1] < -fh or t.get_top()[1] > fh:
                self._say(("out", name(t)), f"text outside the safe area: {name(t)!r}")
            if isinstance(t, Text) and t.font_size < S_MIN - 0.01:
                self._say(("small", name(t)), f"text smaller than {S_MIN}: {name(t)!r} at {t.font_size:.0f}")
        for i, a in enumerate(texts):
            for b in texts[i + 1:]:
                w = min(a.get_right()[0], b.get_right()[0]) - max(a.get_left()[0], b.get_left()[0])
                h = min(a.get_top()[1], b.get_top()[1]) - max(a.get_bottom()[1], b.get_bottom()[1])
                if w > 0.04 and h > 0.04 and name(a) != name(b):
                    self._say(("over", name(a), name(b)), f"texts overlap: {name(a)!r} and {name(b)!r}")
                elif w > 0.2 and -GAP_TEXT < h <= 0.04 and getattr(a, "_para", 1) != getattr(b, "_para", 2):
                    self._say(("cramped", name(a), name(b)), f"texts stand {-h:.2f} apart, {GAP_TEXT} is wanted: {name(a)!r} and {name(b)!r}")
        boxes = [(t, t.get_left()[0] - PAD_TEXT, t.get_right()[0] + PAD_TEXT, t.get_bottom()[1] - PAD_TEXT, t.get_top()[1] + PAD_TEXT) for t in texts]
        for sh in shapes:
            pts = self._samples(sh)
            if not len(pts):
                continue
            if not any(sh is o for o in wide) and ((np.abs(pts[:, 0]) > fw + 0.02).any() or (np.abs(pts[:, 1]) > fh + 0.02).any()):
                c = sh.get_center()
                self._say(("shape out", type(sh).__name__, round(float(c[0]), 1), round(float(c[1]), 1)), f"{type(sh).__name__} near ({c[0]:.1f}, {c[1]:.1f}) leaves the safe area")
            for t, x0, x1, y0, y1 in boxes:
                if ((pts[:, 0] > x0) & (pts[:, 0] < x1) & (pts[:, 1] > y0) & (pts[:, 1] < y1)).any():
                    c = sh.get_center()
                    self._say(("near", name(t), type(sh).__name__), f"{type(sh).__name__} near ({c[0]:.1f}, {c[1]:.1f}) comes closer than {PAD_TEXT} to the text {name(t)!r}")

    def inside(self, box, *members, pad=None, what="box"):
        """Check that the members lie inside the box with a padding. Call it where a box is filled."""
        pad = PAD_BOX if pad is None else pad
        for m in members:
            gaps = (m.get_left()[0] - box.get_left()[0], box.get_right()[0] - m.get_right()[0], m.get_bottom()[1] - box.get_bottom()[1], box.get_top()[1] - m.get_top()[1])
            if min(gaps) < pad - 0.005:
                side = ("left", "right", "bottom", "top")[int(np.argmin(gaps))]
                label = getattr(m, "text", None) or type(m).__name__
                self._say(("pad", what, label, side), f"padding of {min(gaps):.2f} at the {side} of the {what}, {pad} is wanted: {label!r}")

    def header(self, station, done=None):
        k = kicker(f"Station {station} · {STATIONS[station - 1]}", MUTED).to_corner(UL, buff=0.5)
        self.left = k.get_left()[0]  # the left edge on which the texts of a scene are aligned
        rm = route_map(station, station - 1 if done is None else done).to_corner(UR, buff=0.5)
        self.add(k, rm); self.route = rm; self.kick = k
        return k, rm

    def name_station(self, n, moment, pulse=True, hold=2.6):
        """Name a station on the route map at the moment the narrator names it.

        The narrator calls a station by its subject, such as the station of the slope, and the
        corner line gives stations by number. A ring comes round the pictogram of the station, the
        pictogram swells once, and the spoken name stands to the left of the route map for a few
        seconds. Call it once after header, for any moment of the scene.
        """
        icon = self.route[0][n - 1]; c = icon.get_center().copy()
        tag = T(SPOKEN[n - 1], S_MIN, ORANGE_).move_to(np.array([self.route.get_left()[0] - 0.4, self.route[0].get_center()[1], 0]), aligned_edge=RIGHT)
        if tag.get_left()[0] < self.kick.get_right()[0] + 0.4:  # beside a long corner line the name stands without the words the station of
            tag = T(SPOKEN[n - 1].replace("the station of ", ""), S_MIN, ORANGE_).move_to(tag.get_right(), aligned_edge=RIGHT)
        ring = Circle(radius=max(icon.width, icon.height) / 2 + 0.1, color=ORANGE_, stroke_width=3).move_to(c); ring._free = True
        tag.set_opacity(0); ring.set_stroke(opacity=0); self.add(tag, ring); size = [1.0]
        def follow(m, dt):
            t = self.START + self.renderer.time - moment
            a = float(np.clip(min(t / 0.3, (hold - t) / 0.4), 0, 1)) if 0 <= t <= hold else 0.0
            m.set_opacity(a); ring.set_stroke(opacity=a)
            if pulse:
                want = 1 + 0.3 * np.sin(np.pi * t / 0.9) if 0 <= t <= 0.9 else 1.0
                if abs(want - size[0]) > 1e-6:
                    icon.scale(want / size[0]); size[0] = want
        tag.add_updater(follow)
