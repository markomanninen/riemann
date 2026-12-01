"""Scenes of the animated Part 2 video, in the visual system of Part 1.

A scene is a function  scene(fig, T, **options)  that draws its picture on the figure and returns a
function  up(t)  which sets the picture for the moment t, in seconds from the start of the scene.
Cue times in the options are seconds from the start of the scene as well. The schedule in
episode2_render.py computes them from the words of the narration.

Scenes with a tour clip behind them read the clip frame by frame, so a renderer has to call up(t)
with rising moments. A jump to another moment works too, and it reopens the clip at that place.
"""
import subprocess

from scenes_b import *  # noqa: F401,F403  the theme, the helpers and the scenes of Part 1
from paths import ROOT, SOURCES, need

FPS2 = 30
PX = (1280, 720)
MONO = ["DejaVu Sans Mono"]
TOURS = SOURCES / "episode2" / "tours"
CHAPTERS = ["The news", "Where Part 1 left us", "What was announced", "Inside the repository",
            "How a machine checks a proof", "The shape of the argument", "Reactions and what comes next"]
SHORT = ["News", "Part 1", "The claim", "The code", "The checks", "The argument", "What next"]


# ----------------------------------------------------------------------------- helpers
def canvas2(fig, chapter=0, grain=True):
    """The 16 by 9 drawing area with the chapter line at the top."""
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 9); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 9, color=BG, zorder=-10))
    if grain:
        ax.imshow(GRAIN, extent=(0, 16, 0, 9), cmap="gray", alpha=0.035, zorder=-9, aspect="auto", interpolation="bilinear")
    ax.chapter_line = []  # the artists of the chapter line, for a scene that fades them
    if chapter:
        ax.chapter_line.append(ax.text(0.8, 8.42, spaced(f"Chapter {chapter} · {CHAPTERS[chapter - 1]}"), fontsize=10.5, color=MUTED,
                                       weight="semibold", va="center", zorder=30))
        n = len(CHAPTERS); x0 = 15.22 - (n - 1) * 0.52 - 0.42
        for k in range(n):
            ax.chapter_line.append(ax.add_patch(FancyBboxPatch((x0 + k * 0.52, 8.39), 0.42, 0.05, boxstyle="round,pad=0,rounding_size=0.025",
                                                               fc=ORANGE if k + 1 == chapter else "#3a424d", ec="none", zorder=30)))
    return ax


class Clip:
    """Frames of a video file at a fixed size and rate, read in order through ffmpeg."""

    def __init__(self, path, start=0.0):
        self.path, self.start, self.i, self.proc, self.cur = str(path), start, -1, None, None
        self.size = PX[0] * PX[1] * 3

    def _open(self, i):
        if self.proc:
            self.proc.kill(); self.proc.wait()
        self.proc = subprocess.Popen(
            ["ffmpeg", "-loglevel", "quiet", "-ss", f"{self.start + i / FPS2:.4f}", "-i", self.path,
             "-vf", f"scale={PX[0]}:{PX[1]}:flags=lanczos,fps={FPS2}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.i = i - 1

    def frame(self, i):
        if i == self.i and self.cur is not None:
            return self.cur
        if self.proc is None or i != self.i + 1:
            self._open(i)
        data = self.proc.stdout.read(self.size)
        if len(data) == self.size:
            self.cur = np.frombuffer(data, np.uint8).reshape(PX[1], PX[0], 3)
        elif self.cur is None:
            self.cur = np.zeros((PX[1], PX[0], 3), np.uint8)  # the clip is shorter than the moment asked for
        self.i = i
        return self.cur

    def close(self):
        """Stop reading. A scene that shows one still frame closes its clip after that frame."""
        if self.proc:
            self.proc.kill(); self.proc.wait(); self.proc = None


def veil(left=0.0, bottom=0.0, dim=0.0, top=0.95, corner=0.0):
    """The share of a tour clip that shows at each pixel, from 0 for none to 1 for all of it.

    The clip fades out towards the top, where the chapter line stands, and towards the left and the
    bottom where a scene asks for it, so text stays readable there. dim lowers the whole clip.
    corner takes the clip away in the lower left corner, where a tour scene writes its caption.
    """
    yy, xx = np.mgrid[0:PX[1], 0:PX[0]]
    x = (xx + 0.5) / PX[0] * 16; y = 9 - (yy + 0.5) / PX[1] * 9
    fall = lambda u, strength: 1 - np.clip(1 - u, 0, 1) ** 1.4 * strength  # u is 0 at the edge and 1 where the fade ends
    step = lambda u: np.clip(u, 0, 1) ** 2 * (3 - 2 * np.clip(u, 0, 1))
    m = np.full(x.shape, 1.0 - dim) * (1 - top * step((y - 7.3) / 0.9))  # the top fade starts at y = 7.3 and is full at the chapter line
    if left: m = m * fall(x / 11.5, left)
    if bottom: m = m * fall(y / 4.2, bottom)
    if corner:  # full strength up to x = 7.5 and y = 3.2, gone at x = 11 and y = 4.7
        m = m * (1 - corner * step((11.0 - x) / 3.5) * step((4.7 - y) / 1.5))
    return m.astype(np.float32)[..., None]


def backdrop(ax, clip, start=0.0, left=0.0, bottom=0.0, dim=0.0, still=False, corner=0.0, shift=0.0, later=None):
    """Put a tour clip behind the scene. Returns a function that shows the frame of the moment t.

    Only what the clip draws on its own background is laid over the background of the scenes: the
    dots, the rings and the names. The background itself stays the flat colour of every other scene,
    so a fade of the clip leaves no gradient between two dark colours, which a video encoder would
    turn into visible bands. With still=True the scene shows the one frame at the moment start,
    which suits a scene of a few seconds. shift moves the clip's picture to the right by that many
    units of the canvas, away from text on the left. later is (moment, seconds, options). From that
    moment of the scene the veil changes, within that many seconds, into the veil that veil() makes
    from the options.
    """
    src = Clip(need(TOURS / f"{clip}.mp4"), start); m = veil(left, bottom, dim, corner=corner)
    m2 = veil(**later[2]) if later else None
    ground = np.array(mpl.colors.to_rgb(BG), np.float32) * 255; own = [None]; px = int(round(shift / 16 * PX[0]))

    def picture(i, share=0.0):
        f = src.frame(i).astype(np.float32)
        if own[0] is None:  # the clip's own background, read from the border of the first frame shown
            own[0] = np.median(np.concatenate([f[:4].reshape(-1, 3), f[-4:].reshape(-1, 3)]), axis=0)
        d = f - own[0]
        d = np.sign(d) * np.maximum(np.abs(d) - 1.5, 0)  # the encoder's noise around the background counts as background
        if px:
            d = np.roll(d, px, axis=1); d[:, :px] = 0
        return np.clip(ground + (m + (m2 - m) * share if share else m) * d, 0, 255).astype(np.uint8)

    im = ax.imshow(picture(0), extent=(0, 16, 0, 9), zorder=-8, aspect="auto", interpolation="none", gid="backdrop")
    ax.imshow(GRAIN, extent=(0, 16, 0, 9), cmap="gray", alpha=0.035, zorder=-7.8, aspect="auto", interpolation="bilinear")
    ax.set_xlim(0, 16); ax.set_ylim(0, 9)
    if still:
        src.close()
        return lambda t: None
    return lambda t: im.set_data(picture(int(round(max(t, 0) * FPS2)), ramp(t, later[0], later[1]) if later else 0.0))


def correction(ax, x, y, w, lines, label="Correction of the narration", size=12.5):
    """A box that states a fact which the narration gets wrong, with its lower left corner at (x, y). Returns its artists.

    Every such box looks the same, so a viewer knows it at a glance. It has an orange border, a
    label and the correct statement. The box says what is true and leaves the sound out of it.
    The box measures its lines. A line has to end 0.3 units before the right border, as it starts
    0.3 units after the left one, and the scene stops with a message when a line is longer.
    """
    h = 0.5 + 0.32 * len(lines); tint = tuple(c + 0.10 * (o - c) for c, o in zip(mpl.colors.to_rgb(CARD), mpl.colors.to_rgb(ORANGE)))
    r = ax.figure.canvas.get_renderer(); to_units = ax.transData.inverted()
    for line in lines:
        probe = ax.text(x + 0.3, y, line, fontsize=size); b = probe.get_window_extent(r); probe.remove()
        right = to_units.transform((b.x1, b.y0))[0]
        if right > x + w - 0.3:
            raise SystemExit(f"The correction line {line!r} ends at {right:.2f}, and the box leaves room up to {x + w - 0.3:.2f}. Shorten the line.")
    out = [ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12", fc=tint, ec=ORANGE, lw=1.6, gid="card")),  # the audit keeps its text inside
           kicker(ax, x + 0.3, y + h - 0.25, label, ORANGE)]
    out += [ax.text(x + 0.3, y + h - 0.58 - 0.32 * i, line, fontsize=size, color=INK, va="center") for i, line in enumerate(lines)]
    return out


def tick(ax, x, y, s=0.16, color=GREEN, lw=3.2):
    """A check mark."""
    return ax.plot([x - s, x - s * 0.3, x + s], [y, y - s * 0.7, y + s * 0.8], color=color, lw=lw, solid_capstyle="round",
                   solid_joinstyle="round")[0]


def arrow(ax, a, b, color=AXIS, lw=1.8, style="-|>", rad=0.0, ls="-"):
    """An arrow from a to b. Unlike an annotation it follows set_alpha."""
    return ax.add_patch(mpl.patches.FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=14, color=color, lw=lw, linestyle=ls,
                                                    connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))


def words_upto(lines, share):
    """The first share of the words of a text that is given as lines, with its line breaks kept."""
    total = sum(len(l.split()) for l in lines); k = int(round(np.clip(share, 0, 1) * total)); out = []
    for l in lines:
        w = l.split(); out.append(" ".join(w[:max(0, min(len(w), k))])); k -= len(w)
    return "\n".join(out)


def count(value, share, unit=""):
    """A number that runs up to its value, written with thousands separators."""
    return f"{int(round(value * ease(share))):,}{unit}"


def chapters_strip(ax, cur, y=1.3):
    out = []
    for k in range(len(CHAPTERS)):
        x = 0.8 + k * 1.3
        out.append(ax.add_patch(FancyBboxPatch((x, y), 1.16, 0.05, boxstyle="round,pad=0,rounding_size=0.025",
                                               fc=ORANGE if k + 1 == cur else "#4a515b", ec="none")))
        out.append(ax.text(x, y - 0.28, f"{k + 1} {SHORT[k]}", fontsize=8.5, color=INK if k + 1 == cur else MUTED, va="center"))
    return out


# ----------------------------------------------------------------------------- cards and text
def X_title(fig, T, clip="open"):
    ax = canvas2(fig, 0, grain=False); frame = backdrop(ax, clip, 0.0, left=0.97, dim=0.25)
    k = txt(ax, 0.8, 7.2, spaced("Predicting Primes · Part 2"), 12, ORANGE, "semibold")
    t1 = ax.text(0.8, 5.55, "The claimed proof that\nmachines have checked\nand nobody has read", fontsize=52, color=INK, family=HEAD, va="center",
                 linespacing=1.05)
    t2 = txt(ax, 0.8, 3.35, "Friday, 20 November 2026", 19, MUTED)
    def up(t):
        frame(t); k.set_alpha(ramp(t, 0.3)); t1.set_alpha(ramp(t, 0.5, 0.9)); t2.set_alpha(ramp(t, 1.4, 0.9))
    return up


def X_chapter(fig, T, num, sub, clip, start=0.0, title=None):
    """A chapter card. It lasts a few seconds, so the landscape behind it is one still frame of the clip."""
    ax = canvas2(fig, 0, grain=False); frame = backdrop(ax, clip, start, left=0.98, dim=0.3, still=True, shift=1.3)
    title = title or CHAPTERS[num - 1]
    k = txt(ax, 0.8, 6.45, spaced(f"Chapter {num} of {len(CHAPTERS)}"), 13, ORANGE, "semibold")
    words = title.split(); half = (len(words) + 1) // 2
    two = " ".join(words[:half]) + "\n" + " ".join(words[half:]) if len(title) > 16 else title
    t1 = ax.text(0.8, 4.9, two, fontsize=56, color=INK, family=HEAD, va="center", linespacing=1.02)
    t2 = txt(ax, 0.8, 3.2, sub, 19, MUTED); strip = chapters_strip(ax, num)
    def up(t):
        frame(t); k.set_alpha(ramp(t, 0.15)); t1.set_alpha(ramp(t, 0.3, 0.7)); t2.set_alpha(ramp(t, 0.8, 0.7)); show(strip, ramp(t, 0.5))
    return up


def X_news(fig, T, at, clip="open", start=0.0):
    """The opening statements over the landscape of the proof."""
    ax = canvas2(fig, 1, grain=False); frame = backdrop(ax, clip, start, left=0.97)
    k = kicker(ax, 0.8, 7.55, "Friday, 20 November 2026", ORANGE)
    P = [panel(ax, 0.8, 6.55, ORANGE, "A claimed proof of the Riemann Hypothesis", "A mathematician published it. He found it\ntogether with an AI model.", 21, 14.5),
         panel(ax, 0.8, 4.75, BLUE, "Published entirely as computer code", "This landscape is that code. Each dot is one file.", 21, 14.5),
         panel(ax, 0.8, 3.3, GREEN, "Machine-checked", "Several independent programs have accepted it.", 21, 14.5),
         panel(ax, 0.8, 1.85, RED, "Read in full by no human", "Nobody has read it from start to finish.", 21, 14.5)]
    def up(t):
        frame(t); k.set_alpha(ramp(t, 0.2))
        for p, t0 in zip(P, at): show(p, ramp(t, t0, 0.5))
    return up


def X_big(fig, T, chapter, lines, at=None, sizes=None, colors=None, kick=None, y0=5.3, dy=1.5):
    """A few large lines, one after another."""
    ax = canvas2(fig, chapter)
    at = at or [0.3 + 1.6 * i for i in range(len(lines))]; sizes = sizes or [40] * len(lines); colors = colors or [INK] * len(lines)
    kk = kicker(ax, 0.8, y0 + 1.25, kick, ORANGE) if kick else None
    arts = [ax.text(0.8, y0 - i * dy, s, fontsize=sizes[i], color=colors[i], family=HEAD, va="center", linespacing=1.1) for i, s in enumerate(lines)]
    def up(t):
        if kk: kk.set_alpha(ramp(t, 0.2))
        for a, t0 in zip(arts, at): a.set_alpha(ramp(t, t0, 0.6))
    return up


def X_quotes(fig, T, chapter, who, role, source, quotes, at, lead=None, lead_at=0.3):
    """One or two quotations that are written out while the narrator reads them.

    quotes is a list of quotations, each a list of lines. at gives the start and the end of the
    reading of each quotation, in order.
    """
    ax = canvas2(fig, chapter); kk = kicker(ax, 0.8, 7.55, source, ORANGE)
    ll = txt(ax, 0.8, 6.8, lead, 19, MUTED) if lead else None
    n = len(quotes); size = 38 if n == 1 else 30; top = 6.15 if lead else 6.6
    arts, y = [], top
    for q in quotes:
        mark = ax.text(0.8, y + 0.1, "“", fontsize=size * 2.2, color=ORANGE, family=HEAD, va="top", alpha=0)
        body = ax.text(1.75, y, "", fontsize=size, color=INK, family=HEAD, va="top", linespacing=1.22)
        arts.append((mark, body, q)); y -= (len(q) * size * 1.22 / 57.6) + (0.75 if n > 1 else 0)
    bar = FancyBboxPatch((0.8, 1.0), 0.07, 1.0, boxstyle="round,pad=0,rounding_size=0.035", fc=ORANGE, ec="none"); ax.add_patch(bar)
    a1 = ax.text(1.1, 1.72, who, fontsize=24, color=INK, family=HEAD, va="center"); a2 = ax.text(1.1, 1.22, role, fontsize=13.5, color=MUTED, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); show([bar, a1, a2], ramp(t, 0.4))
        if ll: ll.set_alpha(ramp(t, lead_at))
        for i, (mark, body, q) in enumerate(arts):
            t0, t1 = at[2 * i], at[2 * i + 1]
            mark.set_alpha(ramp(t, t0 - 0.3, 0.4)); body.set_text(words_upto(q, (t - t0) / max(t1 - t0, 0.1)) + ("”" if t >= t1 else ""))
    return up


def X_author(fig, T, at):
    """The author and his note of four pages. at: name, role, date, note, sentence."""
    ax = canvas2(fig, 3); kk = kicker(ax, 0.8, 7.55, "The author", ORANGE)
    name = ax.text(0.8, 6.45, "Levent Alpöge", fontsize=56, color=INK, family=HEAD, va="center")
    role = txt(ax, 0.8, 5.45, "Mathematician at the AI company Anthropic", 20, MUTED)
    date = panel(ax, 0.8, 4.1, ORANGE, "20 November 2026", "He posts a short note.", 19, 14.5)
    last = panel(ax, 0.8, 2.45, BLUE, "One sentence in it", "carries the whole claim.", 19, 14.5)
    pages = []
    for i in range(4):
        x, y = 9.3 + i * 0.62, 1.55 + (3 - i) * 0.22
        pg = [ax.add_patch(FancyBboxPatch((x, y), 3.3, 4.5, boxstyle="round,pad=0,rounding_size=0.08", fc="#EDE8DA", ec="#9a958a", lw=1.0, zorder=5 + i))]
        if i == 3:
            pg.append(ax.text(x + 1.65, y + 3.85, "remark", fontsize=20, color="#22262b", family=HEAD, ha="center", va="center", zorder=10))
            pg.append(ax.text(x + 1.65, y + 3.42, "Levent Alpöge", fontsize=9, color="#555a61", ha="center", va="center", zorder=10))
            for j in range(11):
                pg.append(ax.plot([x + 0.35, x + (2.95 if j % 4 != 3 else 2.2)], [y + 2.95 - j * 0.24] * 2, color="#b9b3a4", lw=2.2, zorder=10)[0])
        pages.append(pg)
    cap = ax.text(11.9, 0.95, "a note of four pages, titled “remark”", fontsize=13.5, color=MUTED, ha="center", va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); name.set_alpha(ramp(t, at[0])); role.set_alpha(ramp(t, at[1])); show(date, ramp(t, at[2]))
        for i, pg in enumerate(pages): show(pg, ramp(t, at[3] + i * 0.35, 0.4))
        cap.set_alpha(ramp(t, at[3] + 1.2)); show(last, ramp(t, at[4]))
    return up


# ----------------------------------------------------------------------------- the recap of Part 1
def R_stair(fig, T, at):
    """The question of Part 1. at: Gauss's estimate, the error."""
    ax = canvas2(fig, 2)
    head(ax, "The question of Part 1", "How accurately can we predict the number of primes up to x?")
    p = chart(fig, ax, 0.8, 0.7, 9.6, 5.75, "x", "number of primes up to x")
    N = 200; P = primes_upto(N); x = np.linspace(2, N, 1400); pi = np.searchsorted(P, x, side="right")
    Li = np.array([float(mp.li(v) - mp.li(2)) for v in x])
    p.set_xlim(0, N); p.set_ylim(0, 50); st, = p.step([], [], where="post", color=INK, lw=2.2); li, = p.plot([], [], color=BLUE, lw=3)
    gap = p.fill_between(x, pi, Li, color=RED, alpha=0, lw=0)
    P1 = panel(ax, 11.0, 5.9, INK, "π(x), the true count", "Steps up by one at every prime.")
    P2 = panel(ax, 11.0, 4.45, BLUE, "Li(x), Gauss's estimate", "A smooth curve that tracks\nthe staircase closely.")
    P3 = panel(ax, 11.0, 2.65, RED, "The error", "The whole story is about\nthe size of this gap.")
    def up(t):
        k = int(ramp(t, 0.3, max(at[0] - 0.5, 1)) * len(x)); st.set_data(x[:k], pi[:k])
        j = int(ramp(t, at[0], 2.5) * len(x)); li.set_data(x[:j], Li[:j])
        show(P1, ramp(t, 0.8)); show(P2, ramp(t, at[0])); show(P3, ramp(t, at[1])); gap.set_alpha(0.3 * ramp(t, at[1]))
    return up


def R_strip(fig, T, at):
    """Zeros, waves, the hypothesis and the band of autumn 2026. at: wave, hypothesis, error, band, checked, open."""
    ax = canvas2(fig, 2); head(ax, "Every zero of the zeta function adds a wave to the error", "Riemann, 1859")
    card(ax, 0.8, 0.7, 5.2, 5.75); X = lambda s: 1.7 + s * 3.4; Y = lambda v: 1.55 + v * 0.088
    ax.add_patch(Rectangle((X(0), Y(0)), 3.4, Y(50) - Y(0), color=SOFT))
    band = Rectangle((X(1 / 8), Y(0)), X(7 / 8) - X(1 / 8), Y(50) - Y(0), color=PURPLE, alpha=0); ax.add_patch(band)
    line, = ax.plot([X(.5), X(.5)], [Y(0), Y(50)], color=AXIS, lw=1.4)
    z = ZEROS[ZEROS < 50]; sc = ax.scatter([], [], s=46, color=ORANGE, zorder=4)
    for v, l in ((0, "0"), (.5, "½"), (1, "1")): ax.text(X(v), 1.22, l, fontsize=11.5, color=MUTED, ha="center")
    bl = [ax.text(X(v), 0.92, l, fontsize=10.5, color=PURPLE, ha="center", alpha=0) for v, l in ((1 / 8, "1/8"), (7 / 8, "7/8"))]
    ax.text(X(.5), 6.1, "real part σ of a zero", fontsize=11, color=MUTED, ha="center")
    w = chart(fig, ax, 6.3, 2.75, 4.2, 3.7, "x", "", pad=(0.55, 0.7, 0.25, 0.85)); xs = np.linspace(1, 400, 1200)
    w.set_xlim(1, 400); w.set_ylim(-420, 420); w.set_yticks([])
    env = w.fill_between(xs, -np.sqrt(xs), np.sqrt(xs), color=BLUE, alpha=0); wl, = w.plot([], [], color=BLUE, lw=1.7)
    w2, = w.plot([], [], color=ORANGE, lw=1.3, alpha=0.9)
    wt = ax.text(6.55, 6.0, "a zero with real part $\\sigma$ adds\na wave that grows like $x^{\\sigma}$", fontsize=11.5, color=MUTED, va="center", linespacing=1.35)
    leg = [ax.text(6.55, 2.4, r"$\sigma = 7/8$", fontsize=13, color=ORANGE, va="center"), ax.text(8.4, 2.4, r"$\sigma = 1/2$", fontsize=13, color=BLUE, va="center")]
    P1 = panel(ax, 11.0, 6.2, BLUE, "The Riemann Hypothesis", "Every non-trivial zero has\nreal part exactly ½.")
    P2 = panel(ax, 11.0, 4.8, GREEN, "If it is true", "The error is only about √x.\nAbout half the digits of\nGauss's estimate are right.")
    P3 = panel(ax, 11.0, 2.9, PURPLE, "Autumn 2026", "An AI system wrote a proof that\nevery zero has real part between 1/8\nand 7/8. A proof checker verified it.")
    fin = ax.text(6.3, 1.0, "The hypothesis itself stayed open.", fontsize=23, color=INK, family=HEAD, va="center")
    def up(t):
        k = int(ramp(t, 0.6, 3.5) * len(z)); sc.set_offsets(np.c_[np.full(k, X(.5)), Y(z[:k])] if k else np.empty((0, 2)))
        j = int(ramp(t, at[0], 4) * len(xs)); xx = xs[:j]
        w2.set_data(xx, xx ** (7 / 8) * np.cos(14.13 * np.log(xx))); wl.set_data(xx, np.sqrt(xx) * np.cos(14.13 * np.log(xx)))
        wt.set_alpha(ramp(t, at[0])); show(leg, ramp(t, at[0] + 1)); env.set_alpha(0.14 * ramp(t, at[2]))
        h = ramp(t, at[1]); line.set_color(BLUE if h > 0.5 else AXIS); line.set_linewidth(1.4 + 1.4 * h); show(P1, h); show(P2, ramp(t, at[2]))
        band.set_alpha(0.3 * ramp(t, at[3])); show(bl, ramp(t, at[3])); show(P3, ramp(t, at[3])); fin.set_alpha(ramp(t, at[5]))
    return up


# ----------------------------------------------------------------------------- what was announced
def X_numbers(fig, T, at):
    """The first number, lines of code. at: label, Lean, files, lines, theorems, comments, main file."""
    ax = canvas2(fig, 3); head(ax, "Two numbers to keep apart", "What was published, and what the machines checked, is code.")
    card(ax, 0.8, 0.7, 14.4, 5.75)
    k1 = kicker(ax, 1.3, 5.95, "The first number · 17.4 million lines of code", ORANGE)
    lean = ax.text(1.3, 5.35, "Code for a proof checker called Lean", fontsize=22, color=INK, family=HEAD, va="center")
    cols = [(1.3, 175187, "", "files"), (5.4, 17.4, " million", "lines of code"), (10.9, 818755, "", "theorems and lemmas")]
    nums = [ax.text(x, 3.75, "", fontsize=46, color=BLUE, family=HEAD, va="center") for x, *_ in cols]
    labs = [ax.text(x, 2.85, l, fontsize=15, color=MUTED, va="center") for x, _, _, l in cols]
    c1 = chip(ax, 1.3, 1.2, 3.3, 0.7, "0 comments", ec=RED, size=15, alpha=0)
    c2 = chip(ax, 4.9, 1.2, 4.3, 0.7, "main file of 12 lines", ec=GREEN, size=15, alpha=0)
    def up(t):
        k1.set_alpha(ramp(t, at[0])); lean.set_alpha(ramp(t, at[1]))
        for i, (n, (x, v, unit, l)) in enumerate(zip(nums, cols)):
            s = (t - at[2 + i]) / 1.6; n.set_alpha(ramp(t, at[2 + i], 0.3)); labs[i].set_alpha(ramp(t, at[2 + i], 0.5))
            n.set_text(f"{v * ease(s):.1f}{unit}" if unit else count(v, s))
        show(c1, ramp(t, at[5])); show(c2, ramp(t, at[6]))
    return up


def X_five(fig, T, at):
    """The five theorems. at: first, Mathlib, other four, class of primes, machine-checked.

    The narrator says that the other four theorems are about Dirichlet L-functions. The main file
    has one more about the zeta function and three about Dirichlet L-functions, so the picture
    shows that split and a correction box states it. The word four stays audible, because it runs
    into the words around it and a silenced word would cut them.
    """
    ax = canvas2(fig, 3); head(ax, "The claimed proof says it proves five theorems")
    card(ax, 0.8, 0.7, 7.6, 5.75)
    r1 = [ax.add_patch(FancyBboxPatch((1.2, 4.75), 6.8, 1.35, boxstyle="round,pad=0,rounding_size=0.14", fc=SOFT, ec=BLUE, lw=1.4)),
          ax.text(1.55, 5.67, "1", fontsize=26, color=BLUE, family=HEAD, va="center"), ax.text(2.2, 5.67, "The Riemann Hypothesis", fontsize=21, color=INK, family=HEAD, va="center")]
    r1b = ax.text(2.2, 5.12, "in the exact form defined by Mathlib,\nthe public library of mathematics for Lean", fontsize=11.5, color=MUTED, va="center", linespacing=1.35)
    rest = []
    for i in range(4):
        x = 1.2 + i * 1.74; c = BLUE if i == 0 else PURPLE
        rest += [ax.add_patch(FancyBboxPatch((x, 3.07), 1.58, 1.35, boxstyle="round,pad=0,rounding_size=0.14", fc=CARD, ec=c, lw=1.4)),
                 ax.text(x + 0.79, 3.9, str(i + 2), fontsize=26, color=c, family=HEAD, ha="center", va="center"),
                 ax.text(x + 0.79, 3.34, "zeta function" if i == 0 else "L-functions", fontsize=9.5, color=MUTED, ha="center", va="center")]
    r2 = correction(ax, 1.2, 1.76, 6.8, ["Three of them are about Dirichlet L-functions, not four.", "One more is about the zeta function, as the cards show."])
    done = chip(ax, 1.2, 0.88, 3.6, 0.72, "machine-checked", ec=GREEN, size=15.5, color=GREEN, alpha=0)
    card(ax, 8.8, 0.7, 6.4, 5.75); kk = kicker(ax, 9.2, 5.95, "A Dirichlet L-function counts primes in one class", PURPLE)
    P = set(primes_upto(100)); cells = {}
    for n in range(1, 101):
        cx = 9.5 + ((n - 1) % 10) * 0.56; cy = 5.3 - ((n - 1) // 10) * 0.4
        r = FancyBboxPatch((cx - 0.22, cy - 0.16), 0.44, 0.32, boxstyle="round,pad=0,rounding_size=0.06", fc=CARD, ec=FAINT, lw=0.8); ax.add_patch(r)
        cells[n] = (r, ax.text(cx, cy, str(n), fontsize=9, color=MUTED if n in P else "#4b525c", ha="center", va="center"))
    cap = ax.text(9.2, 1.05, "for example, the primes whose last digit is 7", fontsize=13.5, color=INK, va="center")
    seven = [n for n in sorted(P) if n % 10 == 7]
    def up(t):
        show(r1, ramp(t, at[0])); r1b.set_alpha(ramp(t, at[1])); show(rest, ramp(t, at[2])); show(r2, ramp(t, at[2] + 0.4)); kk.set_alpha(ramp(t, at[2] + 1.5))
        for n, (r, lab) in cells.items():
            show([r, lab], ramp(t, at[2] + 1.5))
            on = n in seven and t > at[3] + seven.index(n) * 0.25
            r.set_facecolor(PURPLE if on else CARD); r.set_edgecolor(PURPLE if on else FAINT); lab.set_color(BG if on else (MUTED if n in P else "#4b525c"))
            lab.set_weight("bold" if on else "normal")
        cap.set_alpha(ramp(t, at[3])); show(done, ramp(t, at[4]))
    return up


def X_pages(fig, T, at):
    """The second number, pages. at: the label, the sentence about the count.

    A footnote of the author's note says that he amused himself and hit more than 250,000 pages,
    and that Claude called the text a book. The note says that he decided to present only Lean.
    The narrator then said that the author kept the text to himself and that nobody has checked
    it. The note says neither. It says that he found a massive unreadable text inappropriate to
    post and decided to present Lean alone. That sentence is cut from the narration by the edit
    list, so the scene ends half a second after the count is spoken. The count, the two chips and
    the box with what the note says therefore appear while the narrator speaks the sentence about
    the count, and the box stays for more than four seconds.
    """
    ax = canvas2(fig, 3); head(ax, "The second number is pages", "The author's note also mentions a written-out version, which he did not post.")
    A = [card(ax, 0.8, 0.7, 6.9, 5.75), kicker(ax, 1.25, 5.95, "Lines of Lean code", BLUE),
         ax.text(1.25, 4.75, "17.4 million", fontsize=50, color=BLUE, family=HEAD, va="center"), ax.text(1.25, 3.8, "lines in 175,187 files", fontsize=15, color=MUTED, va="center")]
    A2 = [chip(ax, 1.25, 2.3, 2.6, 0.7, "published", ec=GREEN, size=14.5), chip(ax, 4.05, 2.3, 3.3, 0.7, "machine-checked", ec=GREEN, size=14.5)]
    B = [card(ax, 8.3, 0.7, 6.9, 5.75), kicker(ax, 8.75, 5.95, "Pages of the written-out version", ORANGE)]
    num = ax.text(8.75, 4.75, "", fontsize=46, color=ORANGE, family=HEAD, va="center"); sub = ax.text(8.75, 3.8, "pages, according to the author's note", fontsize=15, color=MUTED, va="center")
    B2 = [chip(ax, 8.75, 2.3, 2.3, 0.7, "not posted", ec=RED, size=14.5), chip(ax, 11.25, 2.3, 3.5, 0.7, "no machine check", ec=RED, size=14.5)]
    note = correction(ax, 8.75, 0.95, 6.0, ["He decided to present the Lean code alone.", "A massive text would be unreadable, he writes."], label="What the note says")
    stack = [ax.plot([13.5, 14.8], [3.45 + i * 0.045] * 2, color="#b9b3a4", lw=1.2, alpha=0)[0] for i in range(26)]
    def up(t):
        show(A, 1); [show(c, 1) for c in A2]; show(B, ramp(t, at[0]))
        s = (t - at[1]) / 1.8; num.set_alpha(ramp(t, at[1], 0.3)); num.set_text("over " + count(250000, s) if s > 0 else ""); sub.set_alpha(ramp(t, at[1] + 0.4))
        for i, l in enumerate(stack): l.set_alpha(0.9 if ease(s) * len(stack) > i and s > 0 else 0)
        for c in B2: show(c, ramp(t, at[1] + 1.9))
        show(note, ramp(t, at[1] + 2.4))
    return up


# ----------------------------------------------------------------------------- inside the repository
def X_tour(fig, T, chapter, clip, caps, at, start=0.0, left=0.7, bottom=0.97):
    """A tour of the landscape with captions at the lower left.

    caps is a list of captions, each (kicker, title, text). A caption appears at its moment in at
    and stays until the next one appears.
    """
    ax = canvas2(fig, chapter, grain=False); frame = backdrop(ax, clip, start, left=left, bottom=bottom, corner=0.92)
    arts = []
    for kick, big, small in caps:
        arts.append([kicker(ax, 0.8, 2.95, kick, ORANGE), ax.text(0.8, 2.25, big, fontsize=33, color=INK, family=HEAD, va="center"),
                     ax.text(0.8, 1.45, small, fontsize=15.5, color="#C9CED6", va="center", linespacing=1.4)])
    def up(t):
        frame(t)
        for i, g in enumerate(arts):
            end = at[i + 1] if i + 1 < len(at) else T + 9
            show(g, ramp(t, at[i], 0.4) * (1 - ramp(t, end - 0.3, 0.3)))
    return up


MAIN_LEAN = ["import Statements", "import Supplements.Kernels.MainTheoremsAll", "",
             "theorem riemannHypothesis : RiemannHypothesis := rhOfAll", "",
             "theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := rhOfAll", "",
             "theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := allChi", "",
             "theorem LFunction_eq_zero_re : DirichletLZerosOnLine := claimAll.2.1", "",
             "theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine := critAll"]


def X_mainfile(fig, T, at):
    """The main file of twelve lines. at: the theorem, the heart."""
    ax = canvas2(fig, 4); head(ax, "At the very top sits the main file", "Twelve lines. Each theorem is proved in one line that points to a result elsewhere.")
    card(ax, 0.8, 0.7, 10.6, 5.75); kicker(ax, 1.2, 6.05, "Main.lean")
    hi = Rectangle((1.1, 0), 10.0, 0.36, color=BLUE, alpha=0); ax.add_patch(hi); rows = []
    for i, line in enumerate(MAIN_LEAN):
        y = 5.5 - i * 0.4
        rows.append([ax.text(1.25, y, f"{i + 1:2d}", fontsize=9.5, color="#59616c", family=MONO, va="center"),
                     ax.text(1.85, y, line, fontsize=10.0, color=INK if line.startswith("theorem") else MUTED, family=MONO, va="center")])
    hi.set_y(5.5 - 3 * 0.4 - 0.18)
    names = [("riemannHypothesis", BLUE, "the theorem"), ("rhOfAll", PURPLE, "the one name that proves it"), ("“Every Character”", ORANGE, "the heart of the claimed proof")]
    chain = []
    for i, (n, c, lab) in enumerate(names):
        y = 5.35 - i * 1.75
        g = list(chip(ax, 11.8, y, 3.4, 0.72, n, ec=c, size=13.5 if i < 2 else 15, alpha=0)) + [ax.text(13.5, y - 0.3, lab, fontsize=11, color=MUTED, ha="center", va="center")]
        if i: g.append(arrow(ax, (13.5, y + 1.3), (13.5, y + 0.78), lw=1.6))
        chain.append(g)
    def up(t):
        for i, r in enumerate(rows): show(r, ramp(t, 0.3 + i * 0.17, 0.3))
        hi.set_alpha(0.22 * ramp(t, at[0])); show(chain[0], ramp(t, at[0])); show(chain[1], ramp(t, at[0] + 2.2)); show(chain[2], ramp(t, at[1]))
    return up


RIDE_DIM = 0.6  # how much of the ride is taken away in the search scene, so the panel's text leads
RIDE_START = 19.8  # the second of the ride clip at which the search scene begins. From there the rider turns slowly through a tower of files.
PANEL_SHOWS = 0.18  # the share of the picture behind the search panel that shows through the panel


def X_search(fig, T, at, clip="repo-ride", start=RIDE_START):
    """What the checkers searched and read. at: sorry, its count, axioms, by hand, whole numbers, confirmed."""
    ax = canvas2(fig, 4, grain=False); frame = backdrop(ax, clip, start, dim=RIDE_DIM)
    ax.add_patch(FancyBboxPatch((0.6, 0.6), 7.7, 6.9, boxstyle="round,pad=0,rounding_size=0.18", fc=(*mpl.colors.to_rgb(CARD), 1 - PANEL_SHOWS),
                                ec=FAINT, lw=1.2, zorder=-6))
    kk = ax.text(1.0, 7.03, "The people who checked the code\nsearched every file as text.", fontsize=12.5, color=ORANGE, weight="semibold", va="center", linespacing=1.3)
    def row(y, word, what):
        return [ax.text(1.0, y, word, fontsize=24, color=INK, family=MONO, va="center"), ax.text(1.0, y - 0.55, what, fontsize=12.5, color=MUTED, va="center")]
    R1 = row(6.2, "sorry", "Lean's word for a hole in a proof"); Z1 = ax.text(7.9, 6.0, "", fontsize=38, color=GREEN, family=HEAD, ha="right", va="center")
    R2 = row(4.75, "axiom", "axioms that the code declares of its own"); Z2 = ax.text(7.9, 4.55, "", fontsize=38, color=GREEN, family=HEAD, ha="right", va="center")
    H = [kicker(ax, 1.0, 3.5, "They read the core statements by hand", ORANGE)]
    N1 = [ax.text(1.0, 2.75, "1 / 2  =  0", fontsize=21, color=RED, family=MONO, va="center"), ax.text(4.6, 2.75, "in whole numbers", fontsize=13, color=MUTED, va="center")]
    N2 = [ax.text(1.0, 2.05, "1 / 2  =  0.5", fontsize=21, color=GREEN, family=MONO, va="center"), ax.text(4.6, 2.05, "in real numbers", fontsize=13, color=MUTED, va="center")]
    OK = [tick(ax, 1.15, 1.2), ax.text(1.55, 1.2, "The ½ of the statement is the real number ½.", fontsize=14.5, color=INK, weight="semibold", va="center")]
    def up(t):
        frame(t); kk.set_alpha(ramp(t, 0.2)); show(R1, ramp(t, at[0])); show(R2, ramp(t, at[2])); show(H, ramp(t, at[3]))
        for z, t0 in ((Z1, at[1]), (Z2, at[2] + 1.4)):
            u = (t - t0) / 1.2
            z.set_text("" if u < 0 else (f"{int(175187 * (1 - ease(u))):,}" if u < 1 else ("0 times" if z is Z1 else "0")))
            z.set_color(MUTED if u < 1 else GREEN)
        show(N1, ramp(t, at[4])); show(N2, ramp(t, at[4] + 2.2)); show(OK, ramp(t, at[5]))
    return up


def X_buildcost(fig, T, at):
    """The cost of compiling. at: hours, cores, memory."""
    ax = canvas2(fig, 4); head(ax, "Compiling everything", "The cost of one full build of the published code.")
    data = [(0.8, "7 to 10", "hours", ORANGE), (5.6, "48", "processor cores", BLUE), (10.4, "503 GB", "of memory", PURPLE)]; G = []
    for x, big, lab, c in data:
        G.append([card(ax, x, 1.4, 4.4, 4.6), ax.text(x + 0.45, 4.4, big, fontsize=54, color=c, family=HEAD, va="center"), ax.text(x + 0.45, 3.3, lab, fontsize=17, color=MUTED, va="center")])
    bar = [ax.add_patch(Rectangle((1.25, 2.1), 3.5, 0.1, color=FAINT)), ax.add_patch(Rectangle((1.25, 2.1), 0, 0.1, color=ORANGE))]
    sq = [ax.add_patch(Rectangle((6.05 + (i % 16) * 0.22, 2.5 - (i // 16) * 0.22), 0.15, 0.15, color=FAINT)) for i in range(48)]
    mem = [ax.add_patch(Rectangle((10.85, 2.1), 3.5, 0.1, color=FAINT)), ax.add_patch(Rectangle((10.85, 2.1), 0, 0.1, color=PURPLE))]
    def up(t):
        for g, t0 in zip(G, at): show(g, ramp(t, t0))
        show(bar, ramp(t, at[0])); bar[1].set_width(3.5 * ramp(t, at[0], max(T - at[0], 1)))
        for i, r in enumerate(sq): r.set_alpha(ramp(t, at[1])); r.set_color(BLUE if t > at[1] + 0.3 + i * 0.03 else FAINT)
        show(mem, ramp(t, at[2])); mem[1].set_width(3.5 * ramp(t, at[2], 1.5))
    return up


# ----------------------------------------------------------------------------- how a machine checks a proof
KERNELS = ["Lean's own kernel", "nanoda", "con-leche", "lean4lean"]


def X_kernel(fig, T, at):
    """The kernel. at: kernel, the rule, bugs, several kernels."""
    ax = canvas2(fig, 5); head(ax, "A proof checker has a small program at its centre", "It is called the kernel.")
    A = [card(ax, 0.8, 3.0, 5.6, 3.3), kicker(ax, 1.15, 5.95, "The proof, step by step")]
    steps = [ax.add_patch(Rectangle((1.2 + (i % 18) * 0.275, 5.3 - (i // 18) * 0.3), 0.2, 0.2, color="#59616c")) for i in range(126)]
    K = [ax.add_patch(FancyBboxPatch((7.2, 3.85), 2.0, 1.6, boxstyle="round,pad=0,rounding_size=0.2", fc=SOFT, ec=GREEN, lw=2)),
         ax.text(8.2, 4.65, "kernel", fontsize=24, color=INK, family=HEAD, ha="center", va="center"),
         arrow(ax, (6.5, 4.65), (7.1, 4.65)), arrow(ax, (9.3, 4.65), (10.0, 4.65))]
    B = [card(ax, 10.1, 3.0, 5.1, 3.3), kicker(ax, 10.45, 5.95, "The rule", GREEN),
         ax.text(10.45, 4.75, "It accepts a step only when\nthe step follows from\nthe rules of logic.", fontsize=17.5, color=INK, family=HEAD, va="center", linespacing=1.3)]
    bug = panel(ax, 0.8, 2.3, RED, "But a kernel is a program", "It can have bugs.", 18, 14)
    kc = [chip(ax, 5.3 + i * 2.5, 1.25, 2.3, 0.7, n, ec=GREEN, size=12.5, alpha=0) for i, n in enumerate(KERNELS)]
    cap = ax.text(5.3, 2.35, "So the proof was run through several kernels\nthat different people wrote independently.", fontsize=13.5, color=INK, va="center", linespacing=1.4)
    def up(t):
        show(A, ramp(t, 0.3)); show(K, ramp(t, at[0])); show(B, ramp(t, at[1]))
        k = int(ramp(t, at[1], max(at[2] - at[1], 2)) * len(steps))
        for i, r in enumerate(steps): r.set_alpha(ramp(t, 0.3)); r.set_color(GREEN if i < k else "#59616c")
        show(bug, ramp(t, at[2])); cap.set_alpha(ramp(t, at[3]))
        for i, c in enumerate(kc): show(c, ramp(t, at[3] + 0.6 + i * 0.4))
    return up


def X_checklist(fig, T, chapter, title, sub, items, at, running=False):
    """Results that appear one by one. items are (text, detail). With running the rows show a moving bar."""
    ax = canvas2(fig, chapter); head(ax, title, sub); n = len(items); dy = min(0.86, 5.3 / n); rows = []
    for i, (text, detail) in enumerate(items):
        y = 5.95 - i * dy
        g = [ax.add_patch(FancyBboxPatch((0.8, y - dy * 0.42), 14.4, dy * 0.84, boxstyle="round,pad=0,rounding_size=0.12", fc=CARD, ec=FAINT, lw=1.0)),
             ax.text(1.25, y, str(i + 1), fontsize=20, color=ORANGE if running else GREEN, family=HEAD, va="center"),
             ax.text(2.0, y, text, fontsize=16.5, color=INK, va="center"), ax.text(12.1, y, detail, fontsize=13.5, color=MUTED, va="center")]
        mark = [ax.add_patch(Rectangle((13.2, y - 0.05), 1.6, 0.1, color=FAINT)), ax.add_patch(Rectangle((13.2, y - 0.05), 0.5, 0.1, color=ORANGE))] if running else [tick(ax, 14.55, y)]
        rows.append((g, mark))
    def up(t):
        for i, (g, mark) in enumerate(rows):
            show(g, ramp(t, at[i], 0.4)); show(mark, ramp(t, at[i] + (0 if running else 0.5), 0.4))
            if running: mark[1].set_x(13.2 + 1.1 * (0.5 + 0.5 * np.sin(2.2 * t + i)))
    return up


def X_comparator(fig, T, at):
    """Comparator as an examiner. at: the question, the check."""
    ax = canvas2(fig, 5); head(ax, "Comparator works like a strict examiner", "One of the three runs that were still under way.")
    Q = [ax.add_patch(FancyBboxPatch((0.8, 2.3), 6.2, 3.9, boxstyle="round,pad=0,rounding_size=0.12", fc="#EDE8DA", ec="#9a958a", lw=1.0)),
         ax.text(1.2, 5.75, spaced("The question"), fontsize=10, color="#6b6f76", weight="semibold", va="center"),
         ax.text(1.2, 5.2, "written on a clean sheet, using only Mathlib", fontsize=12.5, color="#3a3f46", va="center"),
         ax.text(1.2, 3.9, "theorem riemannHypothesis :\n    RiemannHypothesis", fontsize=15, color="#16191d", family=MONO, va="center", linespacing=1.5)]
    C = [card(ax, 9.0, 2.3, 6.2, 3.9), kicker(ax, 9.4, 5.75, "What the code proves", BLUE),
         ax.text(9.4, 5.2, "the theorem at the top of 17.4 million lines", fontsize=12.5, color=MUTED, va="center"),
         ax.text(9.4, 3.9, "theorem riemannHypothesis :\n    RiemannHypothesis", fontsize=15, color=INK, family=MONO, va="center", linespacing=1.5)]
    eq = [ax.add_patch(Circle((8.0, 4.25), 0.55, fc=SOFT, ec=ORANGE, lw=2)), ax.text(8.0, 4.22, "=?", fontsize=20, color=ORANGE, family=HEAD, ha="center", va="center")]
    fin = ax.text(0.8, 1.35, "The tool checks that the theorem proved by the code is exactly that question.", fontsize=17, color=INK, weight="semibold", va="center")
    def up(t):
        show(Q, ramp(t, at[0])); show(C, ramp(t, at[1] - 1.2)); show(eq, ramp(t, at[1])); fin.set_alpha(ramp(t, at[1] + 0.6))
    return up


# ----------------------------------------------------------------------------- the shape of the argument
def X_mirror(fig, T, at):
    """The mirror. at: the statement, the mirror, right side empty, left side empty, on the line."""
    ax = canvas2(fig, 6); kk = kicker(ax, 0.8, 7.6, "According to the code · the heart of the claimed proof", ORANGE)
    st = ax.text(0.8, 6.35, "No Dirichlet L-function is zero\nto the right of the line where\nthe real part is ½.", fontsize=29, color=INK, family=HEAD, va="center", linespacing=1.15)
    card(ax, 8.6, 0.7, 6.6, 6.8); X = lambda s: 9.3 + s * 5.2; y0, y1 = 1.6, 6.9
    ax.add_patch(Rectangle((X(0), y0), 5.2, y1 - y0, color=SOFT))
    right = Rectangle((X(.5), y0), 2.6, y1 - y0, color=GREEN, alpha=0); left = Rectangle((X(0), y0), 2.6, y1 - y0, color=GREEN, alpha=0); ax.add_patch(right); ax.add_patch(left)
    mid, = ax.plot([X(.5), X(.5)], [y0, y1], color=BLUE, lw=2.2)
    for v, l in ((0, "0"), (.5, "½"), (1, "1")): ax.text(X(v), 1.25, l, fontsize=12, color=MUTED, ha="center")
    ax.text(X(.5), 0.92, "real part σ", fontsize=10.5, color=MUTED, ha="center")
    rl = ax.text(X(.75), 6.5, "empty", fontsize=13, color=GREEN, weight="semibold", ha="center", va="center"); ll = ax.text(X(.25), 6.5, "empty too", fontsize=13, color=GREEN, weight="semibold", ha="center", va="center")
    zr = ax.scatter([X(.8)], [4.4], s=150, facecolor="none", edgecolor=RED, lw=2.2, zorder=5); zl = ax.scatter([X(.2)], [4.4], s=150, facecolor="none", edgecolor=RED, lw=2.2, zorder=5)
    arc = arrow(ax, (X(.8) - 0.15, 4.55), (X(.2) + 0.15, 4.55), color=RED, lw=1.5, style="<|-|>", rad=0.35, ls="--")
    al = ax.text(X(.5) + 0.55, 5.6, "σ  ↔  1 − σ", fontsize=13, color=RED, ha="left", va="center")
    z = ZEROS[ZEROS < 50]; dots = ax.scatter([], [], s=50, color=ORANGE, zorder=6)
    P1 = panel(ax, 0.8, 4.55, PURPLE, "A mirror symmetry", "Known since the 19th century. It takes a zero\nwith real part σ to a zero with real part 1 − σ.", 18, 14)
    P2 = panel(ax, 0.8, 2.95, GREEN, "Both sides are empty", "If the right side has no zeros,\nthe left side has none either.", 18, 14)
    P3 = panel(ax, 0.8, 1.5, BLUE, "Only the line is left", "The zeros of the strip can only sit on the line.", 18, 14)
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); st.set_alpha(ramp(t, at[0])); right.set_alpha(0.22 * ramp(t, at[0] + 2)); rl.set_alpha(ramp(t, at[0] + 2))
        m = ramp(t, at[1]) ; gone_r = ramp(t, at[2] + 0.8); gone_l = ramp(t, at[3])
        zr.set_alpha(m * (1 - gone_r)); zl.set_alpha(m * (1 - gone_l)); arc.set_alpha(m * (1 - gone_l)); al.set_alpha(m * (1 - gone_l)); show(P1, m)
        left.set_alpha(0.22 * gone_l); ll.set_alpha(gone_l); show(P2, ramp(t, at[2]))
        k = int(ramp(t, at[4], 2) * len(z)); dots.set_offsets(np.c_[np.full(k, X(.5)), y0 + z[:k] / 50 * (y1 - y0) * 0.97] if k else np.empty((0, 2))); show(P3, ramp(t, at[4]))
    return up


def weighted_count(N=1_000_000):
    """The weighted count of primes of the code, Sz(x), and its main term, for x = 0 … N."""
    lam = np.zeros(N + 1); sieve = np.ones(N + 1, bool); sieve[:2] = False
    for i in range(2, int(N ** .5) + 1):
        if sieve[i]: sieve[i * i::i] = False
    for q in np.nonzero(sieve)[0]:
        v = q
        while v <= N: lam[v] = np.log(q); v *= q
    n = np.arange(N + 1, dtype=float); n[0] = 1; x = np.arange(N + 1, dtype=float)
    sz = x * np.cumsum(lam / n) - np.cumsum(lam)
    return x, sz, x * np.log(np.maximum(x, 1)) - (1 + 0.5772156649015329) * x


def X_ceiling(fig, T, at):
    """The ceiling. at: the definition, both numbers, the square root, the ceiling, the condition, the wave."""
    ax = canvas2(fig, 6); kk = kicker(ax, 0.8, 7.6, "According to the code", ORANGE); h = txt(ax, 0.8, 6.95, "The ceiling", 30, weight="bold")
    x, sz, main = weighted_count(); g = sz - main; pick_ = np.unique(np.linspace(100, len(x) - 1, 3000).astype(int)); xs = x[pick_]
    p = chart(fig, ax, 0.8, 0.7, 8.4, 5.55, "x", "", pad=(1.0, 0.9, 0.85, 0.35)); p.set_xlim(0, 1e6); p.set_ylim(-1500, 1500)
    p.set_xticks([0, 250000, 500000, 750000, 1000000]); p.set_xticklabels(["0", "250,000", "500,000", "750,000", "1,000,000"]); p.set_yticks([-1000, 0, 1000]); p.set_yticklabels(["−1,000", "0", "1,000"])
    c1, = p.plot([], [], color=ORANGE, lw=2.4); c2, = p.plot([], [], color=ORANGE, lw=2.4); d, = p.plot([], [], color=BLUE, lw=2.6)
    wave, = p.plot([], [], color=RED, lw=1.8, ls=(0, (5, 3))); wv = 0.0398 * xs ** 0.75 * np.cos(14.13 * np.log(xs))
    cl = p.text(540000, 880, "the ceiling, about √x", fontsize=12, color=ORANGE, ha="center", va="center", alpha=0)
    dl = p.text(520000, 160, "the difference", fontsize=12, color=BLUE, ha="center", va="center", alpha=0)
    wl = p.text(330000, -1300, "the wave of a zero to the right of the line", fontsize=11.5, color=RED, ha="center", va="center", alpha=0)
    P1 = [ax.add_patch(FancyBboxPatch((9.8, 5.05), 0.07, 2.1, boxstyle="round,pad=0,rounding_size=0.035", fc=BLUE, ec="none")),
          ax.text(10.08, 6.95, "A weighted count of primes up to x", fontsize=15.5, color=INK, weight="semibold", va="center"),
          ax.text(10.08, 6.4, r"$\sum_{n \leq x} \Lambda(n)\,\left(\frac{x}{n} - 1\right)$", fontsize=15, color=BLUE, va="center"),
          ax.text(10.08, 5.75, "minus its smooth main term", fontsize=13, color=MUTED, va="center"),
          ax.text(10.08, 5.3, r"$x \ln x - (1 + \gamma)\,x$", fontsize=15, color=BLUE, va="center")]
    N1 = [kicker(ax, 9.8, 4.55, "Computed at x = 1,000,000"), ax.text(9.8, 4.05, "12,238,306", fontsize=21, color=INK, family=HEAD, va="center"), ax.text(12.55, 4.05, "the weighted count", fontsize=12, color=MUTED, va="center"),
          ax.text(9.8, 3.5, "12,238,295", fontsize=21, color=INK, family=HEAD, va="center"), ax.text(12.55, 3.5, "the main term", fontsize=12, color=MUTED, va="center")]
    N2 = [ax.text(9.8, 2.85, "difference about 11,  √x = 1,000", fontsize=17, color=BLUE, family=HEAD, va="center")]
    P3 = panel(ax, 9.8, 2.1, GREEN, "If the difference stays under the ceiling", "for all large x, a zero to the right of\nthe line is impossible.", 14.5, 13)
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); h.set_alpha(ramp(t, 0.3)); show(P1, ramp(t, at[0])); show(N1, ramp(t, at[1])); show(N2, ramp(t, at[2]))
        k = int(ramp(t, at[0] + 1.5, 4) * len(xs)); d.set_data(xs[:k], g[pick_][:k]); dl.set_alpha(ramp(t, at[0] + 4))
        j = int(ramp(t, at[2], 2.5) * len(xs)); c1.set_data(xs[:j], np.sqrt(xs[:j])); c2.set_data(xs[:j], -np.sqrt(xs[:j])); cl.set_alpha(ramp(t, at[3]))
        show(P3, ramp(t, at[4])); m = int(ramp(t, at[5], 3) * len(xs)); wave.set_data(xs[:m], wv[:m]); wl.set_alpha(ramp(t, at[5] + 1))
    return up


def X_lattice(fig, T, at):
    """The geometry. at: lattices, the pieces, the prime pieces, the cap.

    The left card shows what the two words of the narrator mean. A lattice grows from one point
    as two steps are repeated, which is what makes a grid regular. When the narrator comes to
    the shape of a lattice, the cell between the two steps is filled and the steps are skewed,
    so the cell changes its shape while the grid stays regular.
    """
    ax = canvas2(fig, 6); kk = kicker(ax, 0.8, 7.6, "According to the reader's map · an unofficial guide that nobody has confirmed yet", ORANGE)
    h = txt(ax, 0.8, 6.95, "The geometry", 30, weight="bold")
    card(ax, 0.8, 0.7, 5.6, 5.55); ij = np.array([(i, j) for i in range(-9, 10) for j in range(-9, 10)], float)
    cx, cy, half = 3.6, 3.5, 2.05; reach = np.abs(ij).sum(axis=1)  # the number of steps from the middle point to each point
    pts = ax.scatter(np.full(len(ij), cx), np.full(len(ij), cy), s=26, color=BLUE, edgecolors="none", zorder=3); blue = np.array(mpl.colors.to_rgba(BLUE))
    home = ax.scatter([cx], [cy], s=46, color=INK, zorder=5)
    cell = ax.add_patch(mpl.patches.Polygon([[cx, cy]] * 4, closed=True, fc=PURPLE, ec=PURPLE, lw=1.2, alpha=0, zorder=2))
    b1 = arrow(ax, (cx, cy), (cx, cy), color=ORANGE, lw=2.4); b2 = arrow(ax, (cx, cy), (cx, cy), color=ORANGE, lw=2.4); b1.set_zorder(4); b2.set_zorder(4)
    lab = ax.text(1.15, 1.0, "a lattice, shown in two of many dimensions", fontsize=12.5, color=MUTED, va="center")
    lab2 = ax.text(1.15, 5.95, "two steps, repeated, reach every point", fontsize=11, color=ORANGE, va="center")
    lab3 = ax.text(1.15, 5.95, "the cell between the steps shows its shape", fontsize=11, color=PURPLE, va="center")
    kk2 = kicker(ax, 7.0, 6.0, "The size of a lattice is a sum of pieces")
    primes = [2, 3, 5, 7, 11, 13, 17]; ws = [1.25, 1.0, 0.82, 0.7, 0.55, 0.5, 0.45]; xs_ = 7.0; seg = []
    for q, w_ in zip(primes, ws):
        seg.append([ax.add_patch(FancyBboxPatch((xs_, 4.55), w_ - 0.06, 0.8, boxstyle="round,pad=0,rounding_size=0.08", fc=BLUE, ec="none", alpha=0.9)),
                    ax.text(xs_ + (w_ - 0.06) / 2, 4.95, str(q), fontsize=12, color=BG, weight="bold", ha="center", va="center")]); xs_ += w_
    dots3 = ax.text(xs_ + 0.12, 4.95, "…", fontsize=16, color=MUTED, va="center"); xs_ += 0.6
    shape = [ax.add_patch(FancyBboxPatch((xs_, 4.55), 1.5, 0.8, boxstyle="round,pad=0,rounding_size=0.08", fc=PURPLE, ec="none", alpha=0.9)),
             ax.text(xs_ + 0.75, 4.95, "shape", fontsize=12, color=BG, weight="bold", ha="center", va="center")]; end = xs_ + 1.5
    l1 = ax.text(7.0, 4.15, "one piece for each prime", fontsize=12.5, color=BLUE, va="center"); l2 = ax.text(end, 4.15, "one for its shape", fontsize=12.5, color=PURPLE, ha="right", va="center")
    P2 = panel(ax, 7.0, 3.2, BLUE, "The prime pieces", "add up to at least the weighted count of primes.", 16, 13.5)
    cap = [ax.plot([end + 0.25, end + 0.25], [4.3, 5.6], color=RED, lw=3)[0], ax.text(end + 0.25, 5.85, "cap", fontsize=12.5, color=RED, weight="bold", ha="center", va="center")]
    P3 = panel(ax, 7.0, 1.85, RED, "The slope inequality", "puts a cap on the total.", 16, 13.5)
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); h.set_alpha(ramp(t, 0.3))
        skew = at[1] + 2.6; tau = max(0.0, t - skew); g = ramp(t, skew, 2.0)  # the grid stands still until the narrator comes to the shape
        a = 0.30 * np.sin(0.4 * tau) * g; sh = 0.25 + 0.4 * np.sin(0.5 * tau) * g
        v1 = 0.52 * np.array([np.cos(a), np.sin(a)]); v2 = 0.52 * np.array([sh * np.cos(a) - np.sin(a), sh * np.sin(a) + np.cos(a)])
        xy = ij[:, :1] * v1 + ij[:, 1:] * v2; inside = np.clip((half - np.abs(xy).max(axis=1)) / 0.15, 0, 1)
        grown = np.clip((t - (at[0] + 1.0 + 0.3 * reach)) / 0.3, 0, 1)  # a point appears when its number of steps has been walked
        pts.set_offsets(np.c_[cx + xy[:, 0], cy + xy[:, 1]]); rgba = np.tile(blue, (len(ij), 1)); rgba[:, 3] = grown * inside; pts.set_facecolors(rgba)
        home.set_alpha(ramp(t, at[0], 0.3)); lab.set_alpha(ramp(t, at[0] + 0.8))
        lab2.set_alpha(ramp(t, at[0] + 1.0) * (1 - ramp(t, skew - 0.2, 0.4))); lab3.set_alpha(ramp(t, skew + 0.2))
        o = np.array([cx, cy]); grow = ramp(t, at[0] + 0.3, 0.6)
        b1.set_positions(o, o + v1 * max(grow, 1e-3)); b2.set_positions(o, o + v2 * max(grow, 1e-3)); show([b1, b2], ramp(t, at[0] + 0.3, 0.3))
        cell.set_xy([o, o + v1, o + v1 + v2, o + v2]); cell.set_alpha(0.38 * ramp(t, skew))
        kk2.set_alpha(ramp(t, at[1]))
        for i, g_ in enumerate(seg): show(g_, ramp(t, at[1] + 0.4 + i * 0.25, 0.3))
        dots3.set_alpha(ramp(t, at[1] + 2.2)); show(shape, ramp(t, at[1] + 2.6)); l1.set_alpha(ramp(t, at[1] + 1)); l2.set_alpha(ramp(t, at[1] + 2.8))
        show(P2, ramp(t, at[2])); show(cap, ramp(t, at[3])); show(P3, ramp(t, at[3]))
    return up


def X_engine(fig, T, at):
    """The engine. at: Stepanov, vanishing, whole numbers, theta lifts, the length, Claude.

    The right card shows three ideas of the narrator as they happen. The curve's touch on zero
    flattens while a counter tells how many times over it vanishes there, and a tangent then
    rides along the curve, since a curve has one slope at each place. On the whole numbers the
    same short line rocks freely through one point, since a single point fixes no slope. The two
    chains have 10 and 20 links for a reach of 100 and of 400, which is the square root.
    """
    ax = canvas2(fig, 6); kk = kicker(ax, 0.8, 7.6, "According to the author", ORANGE); h = txt(ax, 0.8, 6.95, "The engine", 30, weight="bold")
    P1 = panel(ax, 0.8, 5.9, INK, "A descendant of Stepanov's method", "Sergei Stepanov introduced it in 1969.", 16.5, 13.5)
    P2 = panel(ax, 0.8, 4.6, BLUE, "It needs a function that vanishes", "many times over at each point.\nThat takes derivatives.", 16.5, 13.5)
    P3 = panel(ax, 0.8, 2.95, RED, "Whole numbers have no derivatives", "So the method needs a replacement.", 16.5, 13.5)
    P4 = panel(ax, 0.8, 1.75, PURPLE, "A chain of theta lifts instead", "The claimed proof replaces the derivative with it.\nA theta lift is a construction from number theory.", 16.5, 13.5)
    card(ax, 8.6, 0.7, 6.6, 5.75); qw, qh = 5.6, 1.85; q = fig.add_axes([9.1 / 16, 3.95 / 9, qw / 16, qh / 9]); q.patch.set_alpha(0); q.axis("off")
    u = np.linspace(0.15, 3.85, 800)
    q.set_xlim(0, 4); q.set_ylim(-0.25, 1.1); q.plot([0, 4], [0, 0], color=AXIS, lw=1.2); curve, = q.plot([], [], color=BLUE, lw=2.4)
    touch = q.scatter([1, 2, 3], [0, 0, 0], s=60, color=ORANGE, zorder=4, alpha=0)
    tangent, = q.plot([], [], color=ORANGE, lw=2.2, solid_capstyle="round", zorder=5)
    ql = ax.text(9.1, 6.1, "a flatter touch on zero vanishes more times over", fontsize=11.5, color=MUTED, va="center")
    order = ax.text(11.9, 4.07, "", fontsize=11, color=ORANGE, weight="semibold", ha="center", va="center")
    x5 = 9.4 + 4 * 0.56  # the whole number through which the line rocks
    ints = [ax.scatter([9.4 + i * 0.56 for i in range(10)], [3.45] * 10, s=42, color=RED, zorder=4), ax.plot([9.1, 14.7], [3.45, 3.45], color=AXIS, lw=1.0)[0],
            ax.text(9.1, 2.92, "whole numbers are separate points with no slope", fontsize=11.5, color=MUTED, va="center")]
    rock, = ax.plot([], [], color=ORANGE, lw=2.2, solid_capstyle="round", zorder=5)
    rows = []  # the two chains, each as (label, links, count)
    for y, reach, n in ((2.45, 100, 10), (2.03, 400, 20)):
        rows.append((ax.text(9.1, y, f"x = {reach}", fontsize=11, color=MUTED, va="center"),
                     [ax.add_patch(Circle((10.35 + i * 0.16, y), 0.09, fc="none", ec=PURPLE, lw=1.7)) for i in range(n)],
                     ax.text(10.35 + (n - 1) * 0.16 + 0.3, y, f"{n} lifts", fontsize=11, color=PURPLE, weight="semibold", va="center")))
    ln = ax.text(9.1, 1.5, "", fontsize=12, color=INK, weight="semibold", va="center")
    cl = ax.text(9.1, 1.08, "The note says that this length was Claude's suggestion.", fontsize=11.5, color=ORANGE, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); h.set_alpha(ramp(t, 0.3)); show(P1, ramp(t, at[0])); show(P2, ramp(t, at[1])); show(P3, ramp(t, at[2])); show(P4, ramp(t, at[3]))
        m = 1 + 3 * ramp(t, at[1] + 2.4, 3.0); f = np.abs(np.sin(np.pi * u)) ** (2 * m)  # the touch on zero goes from order 2 to order 8
        k = int(ramp(t, at[1], 2.0) * len(u)); curve.set_data(u[:k], f[:k]); touch.set_alpha(ramp(t, at[1] + 1.8)); ql.set_alpha(ramp(t, at[1]))
        order.set_text(f"vanishes {2 * int(round(m))} times over"); order.set_alpha(ramp(t, at[1] + 2.0))
        # a tangent rides back and forth over the top of one arch, drawn 0.7 units long whatever its slope
        ride = at[1] + 5.6; w = 1.5 + 0.10 * np.sin(0.9 * (t - ride)); sw = np.sin(np.pi * w)
        slope = 2 * m * np.pi * np.abs(sw) ** (2 * m - 1) * np.sign(sw) * np.cos(np.pi * w)
        dx, dy = qw / 4, slope * qh / 1.35; r = 0.35 / np.hypot(dx, dy); fw = np.abs(sw) ** (2 * m)
        tangent.set_data([w - r, w + r], [fw - slope * r, fw + slope * r]); tangent.set_alpha(ramp(t, ride))
        show(ints, ramp(t, at[2])); tilt = np.radians(40) * np.sin(1.5 * (t - at[2]))
        rock.set_data([x5 - 0.5 * np.cos(tilt), x5 + 0.5 * np.cos(tilt)], [3.45 - 0.5 * np.sin(tilt), 3.45 + 0.5 * np.sin(tilt)]); rock.set_alpha(ramp(t, at[2] + 0.6))
        for (label, links, total), t0, span in zip(rows, (at[3], at[4]), (2.0, 2.5)):
            label.set_alpha(ramp(t, t0)); shown = int(ramp(t, t0 + 0.3, span) * len(links) + 1e-6)
            for i, c in enumerate(links): c.set_alpha(1 if i < shown else 0)
            total.set_alpha(ramp(t, t0 + 0.3 + span))
        ln.set_alpha(ramp(t, at[4] + 1.0)); ln.set_text("For a prime count up to x, the chain is about √x lifts long.")
        cl.set_alpha(ramp(t, at[5]))
    return up


def X_status(fig, T, at=None):
    """What is readable so far."""
    ax = canvas2(fig, 6); kk = kicker(ax, 0.8, 7.6, "The state on 21 November 2026", ORANGE)
    t1 = ax.text(0.8, 6.7, "Still being digested", fontsize=44, color=INK, family=HEAD, va="center")
    rows = [("The mirror", "can be read in the code", GREEN), ("The ceiling", "can be read in the code", GREEN),
            ("The geometry", "known from an unofficial reader's map", ORANGE), ("The engine", "known from the author's note", ORANGE)]; G = []
    for i, (a, b, c) in enumerate(rows):
        y = 5.2 - i * 0.95
        G.append([ax.add_patch(FancyBboxPatch((0.8, y - 0.36), 0.07, 0.72, boxstyle="round,pad=0,rounding_size=0.035", fc=c, ec="none")),
                  ax.text(1.15, y, a, fontsize=21, color=INK, family=HEAD, va="center"), ax.text(5.0, y, b, fontsize=15, color=MUTED, va="center")])
    fin = ax.text(0.8, 1.25, "Nobody has yet explained the geometry and the engine in readable form.", fontsize=17.5, color=INK, weight="semibold", va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); t1.set_alpha(ramp(t, 0.3, 0.7))
        for i, g in enumerate(G): show(g, ramp(t, 1.0 + i * 0.45))
        fin.set_alpha(ramp(t, 3.4))
    return up


# ----------------------------------------------------------------------------- reactions and what comes next
def X_twist(fig, T, at):
    """The second claim of the same day. at: the announcement, all human, the first, the second."""
    ax = canvas2(fig, 7); head(ax, "The same day brought a twist", "A second claim, announced by Ravi Vakil of Stanford.")
    def side(x, kick, c, name, sub, good, bad, by):
        g = [card(ax, x, 0.7, 6.9, 5.75), kicker(ax, x + 0.45, 5.95, kick, c), ax.text(x + 0.45, 5.2, name, fontsize=25, color=INK, family=HEAD, va="center"),
             ax.text(x + 0.45, 4.5, sub, fontsize=13.5, color=MUTED, va="center", linespacing=1.4)]
        st = [tick(ax, x + 0.62, 3.2), ax.text(x + 1.05, 3.2, good, fontsize=16, color=INK, weight="semibold", va="center"),
              ax.plot([x + 0.47, x + 0.77], [2.2, 2.2], color=RED, lw=3.2, solid_capstyle="round")[0], ax.text(x + 1.05, 2.2, bad, fontsize=16, color=INK, weight="semibold", va="center"),
              ax.text(x + 0.45, 1.25, by, fontsize=12.5, color=c, va="center")]
        return g, st
    A, A2 = side(0.8, "The first claimed proof", BLUE, "Levent Alpöge with Claude", "the Riemann Hypothesis, also for\nDirichlet L-functions, as Lean code", "machine checks", "almost no human readers", "found with an AI model")
    B, B2 = side(8.3, "The second, a proposed proof", ORANGE, "Alessandro Masullo", "the generalized Riemann hypothesis\n", "human readers", "almost no checks", "all human, with no AI")
    def up(t):
        show(A, 1); show(B, ramp(t, at[0])); show(B2[4:], ramp(t, at[1])); show(A2[4:], ramp(t, at[1])); show(A2[:4], ramp(t, at[2])); show(B2[:4], ramp(t, at[3]))
    return up


def X_next(fig, T, at):
    """What happens next. at: the checks, the why, the prize."""
    ax = canvas2(fig, 7); head(ax, "What happens next")
    S1 = [card(ax, 0.8, 4.35, 14.4, 1.75), ax.text(1.3, 5.22, "1", fontsize=40, color=GREEN, family=HEAD, va="center"),
          ax.text(2.3, 5.45, "The machine checks have to finish", fontsize=23, color=INK, family=HEAD, va="center"), ax.text(2.3, 4.85, "Three runs were still under way.", fontsize=14, color=MUTED, va="center")]
    S2 = [card(ax, 0.8, 2.4, 14.4, 1.75), ax.text(1.3, 3.27, "2", fontsize=40, color=BLUE, family=HEAD, va="center"),
          ax.text(2.3, 3.5, "People have to find out why the claimed proof works", fontsize=23, color=INK, family=HEAD, va="center"), ax.text(2.3, 2.9, "Checked is one thing, and understood is another.", fontsize=14, color=MUTED, va="center")]
    C = panel(ax, 0.8, 1.6, ORANGE, "The million-dollar prize of the Clay Mathematics Institute", "Its rules ask for a published proof and about two years of acceptance by the mathematical community.", 17, 13.5)
    def up(t): show(S1, ramp(t, at[0])); show(S2, ramp(t, at[1])); show(C, ramp(t, at[2]))
    return up


def X_score(fig, T, at):
    """The scoreboard. at: 1859, 1896, autumn 2026, 20 November 2026, machine-checked, still being digested."""
    ax = canvas2(fig, 7); head(ax, "The scoreboard")
    rows = [("1859", "zeros somewhere in the strip from 0 to 1", "", MUTED, 0, 1), ("1896", "the line with real part 1 is cleared", "the prime number theorem", GREEN, 0.02, 0.98),
            ("Autumn 2026", "the strip is narrowed to 1/8 … 7/8", "verified by a proof checker", PURPLE, 1 / 8, 7 / 8),
            ("20 November 2026", "a claimed proof puts every zero on the line ½", "", BLUE, 0.485, 0.515)]
    HK = [kicker(ax, x_, 6.7, s_) for x_, s_ in ((0.8, "when"), (3.6, "where the zeros can be"), (10.2, "result or status"), (13.4, "allowed band"))]; G = []
    for i, (a, b, c, col, lo, hi) in enumerate(rows):
        y = 5.8 - i * 1.12; X = lambda v: 13.4 + v * 1.8
        G.append([ax.text(0.8, y, a, fontsize=15, color=col, weight="bold", va="center"), ax.text(3.6, y, b, fontsize=15, color=INK, va="center"), ax.text(10.2, y, c, fontsize=13.5, color=col, weight="semibold", va="center"),
                  ax.add_patch(FancyBboxPatch((X(0), y - 0.13), 1.8, 0.26, boxstyle="round,pad=0,rounding_size=0.05", fc=FAINT, ec="none")),
                  ax.add_patch(FancyBboxPatch((X(lo), y - 0.13), X(hi) - X(lo), 0.26, boxstyle="round,pad=0,rounding_size=0.05", fc=col, ec="none")), ax.plot([0.8, 15.2], [y - 0.56, y - 0.56], color=FAINT, lw=1)[0]])
    c1 = chip(ax, 3.6, 0.85, 3.5, 0.68, "machine-checked", ec=GREEN, size=14.5, color=GREEN, alpha=0); c2 = chip(ax, 7.35, 0.85, 4.4, 0.68, "still being digested", ec=ORANGE, size=14.5, color=ORANGE, alpha=0)
    def up(t):
        show(HK, ramp(t, 0.8))
        for g, t0 in zip(G, at): show(g, ramp(t, t0))
        show(c1, ramp(t, at[4])); show(c2, ramp(t, at[5]))
    return up


CREDITS_DIM = 0.8  # how much of the landscape is taken away behind the credits


def X_finale(fig, T, lines, at, credits, clip="close"):
    """The two closing lines and the credits, as one shot over the landscape.

    The landscape grows behind the closing lines until it fills the screen. The narration ends at
    the moment credits. There the lines and the chapter line leave, the landscape fades until a
    fifth of it is left, and the credits appear over it. at: the first line, the second line.
    """
    ax = canvas2(fig, 7, grain=False); frame = backdrop(ax, clip, 0.0, left=0.97, dim=0.2, later=(credits, 2.0, dict(dim=CREDITS_DIM)))
    big = [ax.text(0.8, 5.6 - i * 2.3, s_, fontsize=40, color=c, family=HEAD, va="center", linespacing=1.1) for i, (s_, c) in enumerate(zip(lines, (INK, ORANGE)))]
    title = ax.text(0.8, 7.7, "Predicting Primes · Part 2", fontsize=38, color=INK, family=HEAD, va="center")
    def block(x, y, k, rows, t0):
        g = [kicker(ax, x, y, k, ORANGE)]
        for i, (s_, c, w_) in enumerate(rows): g.append(ax.text(x, y - 0.48 - i * 0.4, s_, fontsize=12.5, color=c, weight=w_, va="center"))
        return g, t0
    n, m, soft = "normal", "semibold", "#C9CED6"  # the small lines are lighter than in other scenes, because they stand over the landscape
    B = [block(0.8, 6.6, "The claimed proof", [("Levent Alpöge, “remark”, and the Lean code", INK, m), ("published on 20 November 2026", soft, n),
                                                 ("Numbers of the code were counted from its files", soft, n), ("or come from the notes of the people who check it.", soft, n)], 1.4),
         block(8.4, 6.6, "Reaction excerpts", [("YouTube videos of 20 and 21 November 2026", INK, m), ("World Science Festival, Numberphile, Dwarkesh Clips", soft, n),
                                                 ("and twelve further channels, named on screen", soft, n), ("Used for commentary and education.", soft, n), ("All rights remain with their makers.", soft, n)], 2.9),
         block(0.8, 4.1, "The landscape of the proof", [("Each dot is one file of the published code,", soft, n), ("raised by the longest chain of imports below it.", soft, n),
                                                          ("Drawn from the import lines of the files.", soft, n)], 4.4),
         block(8.4, 3.7, "Narration", [("AI-generated voice (NotebookLM), from an original script", soft, n)], 5.9),
         block(8.4, 2.5, "Status", [("A claimed proof. The last machine checks were still", soft, n), ("under way on 21 November 2026.", soft, n)], 6.9)]
    c = ax.text(0.8, 0.9, "© 2026 Marko T. Manninen", fontsize=15, color=INK, weight="semibold", va="center")
    def up(t):
        frame(t); stay = 1 - ramp(t, credits, 0.7); show(ax.chapter_line, stay)
        for a_, t0 in zip(big, at): a_.set_alpha(ramp(t, t0, 0.6) * stay)
        title.set_alpha(ramp(t, credits + 0.9, 0.7))
        for g, t0 in B: show(g, ramp(t, credits + t0))
        c.set_alpha(ramp(t, credits + 8.4))
    return up
