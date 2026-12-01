"""Scenes of the animated Part 3 video, in the visual system of Parts 1 and 2.

A scene is a function  scene(fig, T, **options)  that draws its picture on the figure and returns a
function  up(t)  which sets the picture for the moment t, in seconds from the start of the scene.
Cue times in the options are seconds from the start of the scene. The schedule in
episode3_render.py computes them from the words of the narration.

The line at the top of every scene shows the six stations of the route and lights the station of
the scene. Scenes with a tour clip behind them read the clip frame by frame, as in Part 2.
"""
import episode2_scenes as e2
from episode2_scenes import *  # noqa: F401,F403  the theme, the helpers and the clip reader of Part 2
from paths import SOURCES

e2.TOURS = SOURCES / "episode3" / "tours"  # the tour clips of Part 3, read by backdrop()
STATIONS = ["A statement about zeros", "An auxiliary field", "Primes in classes", "One slope between two bounds",
            "A chain of lifts", "The exponent one half"]
SHORT3 = ["Zeros", "Field", "Classes", "Slope", "Lifts", "One half"]
SOFT_INK = "#C9CED6"


# ----------------------------------------------------------------------------- helpers
def canvas3(fig, station=0, label=None, grain=True):
    """The drawing area with the line of six stations at the top. station 0 lights none, 7 lights all."""
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 16); ax.set_ylim(0, 9); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 16, 9, color=BG, zorder=-10))
    if grain:
        ax.imshow(GRAIN, extent=(0, 16, 0, 9), cmap="gray", alpha=0.035, zorder=-9, aspect="auto", interpolation="bilinear")
    ax.chapter_line = []
    name = label or (f"Station {station} · {STATIONS[station - 1]}" if 1 <= station <= 6 else "Part 3 · A reader's map of the claimed proof")
    ax.chapter_line.append(ax.text(0.8, 8.42, spaced(name), fontsize=10.5, color=MUTED, weight="semibold", va="center", zorder=30))
    x0 = 15.22 - 5 * 0.62 - 0.5
    ax.chapter_line.append(ax.plot([x0 + 0.1, x0 + 5 * 0.62 + 0.4], [8.42, 8.42], color="#3a424d", lw=1.2, zorder=29)[0])
    for k in range(6):
        done = k + 1 < station or station == 7; cur = k + 1 == station
        ax.chapter_line.append(ax.add_patch(Circle((x0 + k * 0.62 + 0.25, 8.42), 0.11 if cur else 0.075, fc=ORANGE if cur else (GREEN if done else "#3a424d"),
                                                   ec="none", zorder=30)))
    return ax


def stations_strip(ax, cur, y=1.3, done=0):
    out = []
    for k in range(6):
        x = 0.8 + k * 1.75
        c = ORANGE if k + 1 == cur else (GREEN if k + 1 <= done else "#4a515b")
        out.append(ax.add_patch(FancyBboxPatch((x, y), 1.6, 0.05, boxstyle="round,pad=0,rounding_size=0.025", fc=c, ec="none")))
        out.append(ax.text(x, y - 0.28, f"{k + 1} {SHORT3[k]}", fontsize=9, color=INK if k + 1 == cur else MUTED, va="center"))
    return out


def box(ax, x, y, w, h, title, lines=(), color=BLUE, tsize=15, bsize=11.5, fc=CARD):
    """A card with a coloured border, a title and small lines. Returns its artists."""
    out = [ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12", fc=fc, ec=color, lw=1.5, gid="card")),
           ax.text(x + 0.25, y + h - 0.36, title, fontsize=tsize, color=INK, weight="semibold", va="center")]
    out += [ax.text(x + 0.25, y + h - 0.82 - 0.36 * i, s, fontsize=bsize, color=SOFT_INK, va="center") for i, s in enumerate(lines)]
    return out


def formula(ax, x, y, s, size=22, color=INK, ha="left"):
    return ax.text(x, y, s, fontsize=size, color=color, va="center", ha=ha, math_fontfamily="cm")


def cue(at, i, default):
    return at[i] if at is not None and i < len(at) else default


# ----------------------------------------------------------------------------- cards and text
def Y_title(fig, T, clip="open"):
    ax = canvas3(fig, 0, grain=False); frame = backdrop(ax, clip, 0.0, left=0.99, dim=0.25, shift=3.2)
    k = txt(ax, 0.8, 7.2, spaced("Predicting Primes · Part 3"), 12, ORANGE, "semibold")
    t1 = ax.text(0.8, 5.55, "A reader's map of\nthe claimed proof", fontsize=56, color=INK, family=HEAD, va="center", linespacing=1.05)
    t2 = txt(ax, 0.8, 3.75, "How does it get from the zeros to the exponent one half?", 19, MUTED)
    def up(t):
        frame(t); k.set_alpha(ramp(t, 0.3)); t1.set_alpha(ramp(t, 0.5, 0.9)); t2.set_alpha(ramp(t, 1.4, 0.9))
    return up


def Y_card(fig, T, num, sub, clip=None, start=6.0, kick=None, title=None, done=None):
    """The card of a station. The landscape behind it is one still frame with the file of the station lit."""
    ax = canvas3(fig, num, grain=False)
    frame = backdrop(ax, clip or f"station{num}", start, left=0.98, dim=0.2, still=True, shift=1.3)
    k = txt(ax, 0.8, 6.45, spaced(kick or f"Station {num} of 6"), 13, ORANGE, "semibold")
    title = title or STATIONS[num - 1]; words = title.split(); half = (len(words) + 1) // 2
    two = " ".join(words[:half]) + "\n" + " ".join(words[half:]) if len(title) > 18 else title
    t1 = ax.text(0.8, 4.9, two, fontsize=54, color=INK, family=HEAD, va="center", linespacing=1.02)
    t2 = txt(ax, 0.8, 3.2, sub, 18, MUTED); strip = stations_strip(ax, num, done=num - 1 if done is None else done)
    def up(t):
        frame(t); k.set_alpha(ramp(t, 0.15)); t1.set_alpha(ramp(t, 0.3, 0.7)); t2.set_alpha(ramp(t, 0.8, 0.7)); show(strip, ramp(t, 0.5))
    return up


def Y_panels(fig, T, station, kick, items, at, clip=None, start=0.0, size=(20, 14), y0=6.75, gap=0.42, label=None, note=None, note_at=None):
    """Statements one under another, each with a coloured bar. items: (colour, title, body)."""
    ax = canvas3(fig, station, label, grain=clip is None)
    frame = backdrop(ax, clip, start, left=0.99, dim=0.35, shift=4.2) if clip else (lambda t: None)
    kk = kicker(ax, 0.8, 7.55, kick, ORANGE); P, y = [], y0
    for color, title, body in items:
        P.append(panel(ax, 0.8, y, color, title, body, *size)); y -= 0.62 + 0.36 * (body.count("\n") + 1) + gap
    nn = txt(ax, 0.8, 0.85, note, 13, MUTED) if note else None
    def up(t):
        frame(t); kk.set_alpha(ramp(t, 0.2))
        for i, p in enumerate(P): show(p, ramp(t, cue(at, i, 0.4 + 1.5 * i), 0.5))
        if nn: nn.set_alpha(ramp(t, note_at if note_at is not None else 0.5))
    return up


def Y_quote(fig, T, station, who, role, source, quote, at, lead=None):
    """One quotation that is written out while the narrator reads it. at: start and end of the reading."""
    ax = canvas3(fig, station); kk = kicker(ax, 0.8, 7.55, source, ORANGE)
    ll = txt(ax, 0.8, 6.8, lead, 19, MUTED) if lead else None
    mark = ax.text(0.8, 6.25, "“", fontsize=84, color=ORANGE, family=HEAD, va="top", alpha=0)
    body = ax.text(1.75, 6.15, "", fontsize=38, color=INK, family=HEAD, va="top", linespacing=1.22)
    bar = FancyBboxPatch((0.8, 1.0), 0.07, 1.0, boxstyle="round,pad=0,rounding_size=0.035", fc=ORANGE, ec="none"); ax.add_patch(bar)
    a1 = ax.text(1.1, 1.72, who, fontsize=24, color=INK, family=HEAD, va="center"); a2 = ax.text(1.1, 1.22, role, fontsize=13.5, color=MUTED, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); show([bar, a1, a2], ramp(t, 0.4))
        if ll: ll.set_alpha(ramp(t, 0.3))
        mark.set_alpha(ramp(t, at[0] - 0.3, 0.4)); body.set_text(words_upto(quote, (t - at[0]) / max(at[1] - at[0], 0.1)) + ("”" if t >= at[1] else ""))
    return up


def Y_numbers(fig, T, at, clip="open", start=6.0):
    """The figures of the formal text, over the landscape. at: files, declarations, in use, repeats, file name."""
    ax = canvas3(fig, 0, "Part 3 · The formal text today", grain=False); frame = backdrop(ax, clip, start, left=0.99, dim=0.6, shift=8.0)
    kk = kicker(ax, 0.8, 7.55, "The formal text, counted", ORANGE)
    rows = [("175,187 files", "about 149,000 files", "17.4 million lines then, about 15 million now", BLUE),
            ("1.06 million declarations", "836,456 declarations", "theorems and definitions, counted together", PURPLE)]
    G = []
    for i, (then, now, small, c) in enumerate(rows):
        y = 6.55 - i * 1.5
        G.append([ax.text(0.8, y, then, fontsize=27, color=MUTED, family=HEAD, va="center"), arrow(ax, (6.9, y), (7.7, y), color=c),
                  ax.text(7.95, y, now, fontsize=30, color=INK, family=HEAD, va="center"), ax.text(0.8, y - 0.5, small, fontsize=13, color=SOFT_INK, va="center")])
    y = 3.45
    bar_bg = ax.add_patch(FancyBboxPatch((0.8, y - 0.16), 9.0, 0.32, boxstyle="round,pad=0,rounding_size=0.1", fc="#2a313a", ec="none"))
    bar = ax.add_patch(FancyBboxPatch((0.8, y - 0.16), 0.01, 0.32, boxstyle="round,pad=0,rounding_size=0.1", fc=GREEN, ec="none"))
    use = [bar_bg, bar, ax.text(0.8, y + 0.55, "The five theorems use 800,344 of them", fontsize=21, color=INK, family=HEAD, va="center"),
           ax.text(10.05, y, "95.7 %", fontsize=21, color=GREEN, family=HEAD, va="center")]
    rep = [ax.text(0.8, 2.35, "62,905 theorems state exactly what another theorem states", fontsize=17, color=INK, va="center")]
    fil = panel(ax, 0.8, 1.55, ORANGE, "The step that gives the exponent one half sits in the file", "“Lipschitz Weight And Minimum”", 14, 14)
    def up(t):
        frame(t); kk.set_alpha(ramp(t, 0.2))
        for g, t0 in zip(G, at[:2]): show(g, ramp(t, t0, 0.5))
        a = ramp(t, at[2], 0.5); show(use, a); bar.set_width(max(0.01, 9.0 * 0.957 * ease((t - at[2]) / 2.0)))
        show(rep, ramp(t, at[3], 0.5)); show(fil, ramp(t, at[4], 0.5))
    return up


def Y_route(fig, T, at, clip="route", start=0.0):
    """The route drawn on the landscape, with the six stations named one by one."""
    ax = canvas3(fig, 0, "Part 3 · The route in six stations", grain=False); frame = backdrop(ax, clip, start, left=0.99, dim=0.1, shift=3.6)
    kk = kicker(ax, 0.8, 7.55, "The whole route, in one breath", ORANGE); G = []
    for i, s in enumerate(STATIONS):
        y = 6.7 - i * 0.82
        G.append([ax.add_patch(Circle((1.05, y), 0.2, fc=CARD, ec=ORANGE, lw=1.4)), ax.text(1.05, y, str(i + 1), fontsize=13, color=ORANGE, ha="center", va="center", weight="semibold"),
                  ax.text(1.5, y, s, fontsize=22, color=INK, family=HEAD, va="center")])
    def up(t):
        frame(t); kk.set_alpha(ramp(t, 0.2))
        for g, t0 in zip(G, at): show(g, ramp(t, t0, 0.4))
    return up


def Y_interlude(fig, T):
    """The pause between the two halves of the narration, with the fourth station named."""
    ax = canvas3(fig, 4, grain=False); frame = backdrop(ax, "station4", 6.0, left=0.98, dim=0.25, still=True, shift=1.3)
    k = txt(ax, 0.8, 6.45, spaced("The fourth station"), 13, ORANGE, "semibold")
    t1 = ax.text(0.8, 4.9, "One slope between\ntwo bounds", fontsize=54, color=INK, family=HEAD, va="center", linespacing=1.02)
    t2 = txt(ax, 0.8, 3.2, "How far can the m weighted sums over primes exceed their main terms?", 17, MUTED); strip = stations_strip(ax, 4, done=3)
    def up(t):
        frame(t); k.set_alpha(ramp(t, 0.15)); t1.set_alpha(ramp(t, 0.3, 0.7)); t2.set_alpha(ramp(t, 0.9, 0.7)); show(strip, ramp(t, 0.5))
    return up


# ----------------------------------------------------------------------------- the structure of the route
def Z_structure(fig, T, at, full=False, clip=None, start=0.0, station=0):
    """Two steps that form a chain and two parts that supply it. With full, the counts and the premises as well.

    at: the first step, the second step, the two supplies together or one after the other, then with full the
    total and the three premises.
    """
    ax = canvas3(fig, 7 if full else station, "Part 3 · How the stations fit together", grain=clip is None)
    frame = backdrop(ax, clip, start, left=0.0, dim=0.72) if clip else (lambda t: None)
    kk = kicker(ax, 0.8, 7.6, "One line of the formal text joins four parts" if full else "A chain of two if-then steps, and two supplies", ORANGE)
    n = lambda s: [s] if full else []
    A = box(ax, 0.8, 5.05, 6.6, 2.05, "If a ceiling holds on windows,", ["then no zero lies to the right of the line.", "Station 1"] + n("108 declarations"), ORANGE)
    B = box(ax, 8.6, 5.05, 6.6, 2.05, "If a field and lattices meet two requirements,", ["then the ceiling holds.", "Stations 3, 4 and 6"] + n("546 declarations"), ORANGE)
    arr = [arrow(ax, (8.5, 6.1), (7.5, 6.1), color=ORANGE, lw=2.2)]
    C = box(ax, 8.6, 2.35, 3.15, 2.05, "The auxiliary field", ["exists. Station 2"] + n("3,488 declarations"), BLUE, tsize=14)
    D = box(ax, 12.05, 2.35, 3.15, 2.05, "The lattices", ["exist, with their", "conditions. Station 5"] + n("51,775 declarations"), GREEN, tsize=14)
    arr2 = [arrow(ax, (10.2, 4.45), (10.6, 5.0), color=BLUE), arrow(ax, (13.6, 4.45), (13.2, 5.0), color=GREEN)]
    extra = []
    if not full:
        side = [ax.text(0.8, 3.85, "The video walks this chain backwards,", fontsize=15, color=SOFT_INK, va="center"),
                ax.text(0.8, 3.45, "from the goal on the left.", fontsize=15, color=SOFT_INK, va="center")]
    else:
        side = [ax.text(0.8, 4.0, "The four parts together", fontsize=15, color=SOFT_INK, va="center"),
                ax.text(0.8, 3.45, "about 55,000 of 800,344", fontsize=24, color=INK, family=HEAD, va="center"),
                ax.text(0.8, 2.95, "declarations", fontsize=15, color=SOFT_INK, va="center")]
        prem = [("second premise", 10.17, BLUE, "Galois cohomology"), ("first and third premise", 13.62, GREEN, "cuspidal characters, a long list")]
        for s, x, c, small in prem:
            extra += [arrow(ax, (x, 1.35), (x, 2.3), color=c, ls="--"), ax.text(x, 1.05, s, fontsize=12, color=c, ha="center", va="center", weight="semibold"),
                      ax.text(x, 0.72, small, fontsize=10.5, color=MUTED, ha="center", va="center")]
        extra += [ax.text(0.8, 1.05, "The other 745,000 or so declarations prove the three premises.", fontsize=13, color=MUTED, va="center")]
    def up(t):
        frame(t); kk.set_alpha(ramp(t, 0.2))
        show(A, ramp(t, at[0], 0.5)); show(B + arr, ramp(t, at[1], 0.5))
        show(C + arr2[:1], ramp(t, at[2], 0.5)); show(D + arr2[1:], ramp(t, cue(at, 3, at[2] + 2.0), 0.5))
        show(side, ramp(t, cue(at, 4, at[0] + 1.0), 0.5))
        if extra: show(extra, ramp(t, cue(at, 5, T - 6), 0.5))
    return up


# ----------------------------------------------------------------------------- station 1
def Z_windows(fig, T, at):
    """The difference under a ceiling that is asked only on windows. at: the difference, a window, no floor, the exponent, the wave."""
    ax = canvas3(fig, 1); kk = kicker(ax, 0.8, 7.6, "A ceiling that is needed only on windows", ORANGE)
    px, py, pw, ph = 1.3, 2.0, 13.4, 4.7
    ax.plot([px, px + pw], [py + 1.6, py + 1.6], color=AXIS, lw=1.2); ax.plot([px, px], [py, py + ph], color=AXIS, lw=1.2)
    ax.text(px + pw, py + 1.25, "x, on a logarithmic scale", fontsize=11.5, color=MUTED, ha="right", va="center")
    u = np.linspace(0, 1, 900); X = px + u * pw
    ceil = py + 1.6 + 0.55 + 1.25 * u
    rng = np.random.default_rng(4); base = sum(np.sin(2 * np.pi * (f * u + p)) * a for f, p, a in zip((3.1, 5.7, 9.3, 14.2), rng.random(4), (0.34, 0.27, 0.2, 0.14)))
    diff = py + 1.6 + (0.25 + 0.9 * u) * base * 0.75
    wave = py + 1.6 + (0.2 + 3.4 * u ** 2.2) * np.sin(2 * np.pi * 6.5 * u + 0.6)
    ld, = ax.plot(X, diff, color=BLUE, lw=2.2); lw_, = ax.plot(X, wave, color=RED, lw=2.0, alpha=0)
    wins = [(0.12, 0.26), (0.47, 0.64), (0.8, 0.98)]; W_ = []; shade = []
    for a, b in wins:
        m = (u >= a) & (u <= b)
        shade.append(ax.add_patch(Rectangle((px + a * pw, py), (b - a) * pw, ph, fc=ORANGE, alpha=0.0, ec="none")))
        W_ += [ax.plot(X[m], ceil[m], color=ORANGE, lw=3.0, solid_capstyle="round")[0],
               ax.text(px + a * pw + 0.06, py + ph - 0.25, "window", fontsize=11, color=ORANGE, va="center")]
    lab = [ax.text(px + 0.15, py + 1.6 + 0.95, "the difference", fontsize=13, color=BLUE, va="center")]
    f1 = formula(ax, 0.8, 1.25, r"$Y \leq x \leq Y^{3/2}$", 24, ORANGE); f2 = formula(ax, 5.6, 1.25, r"$G(x) \leq x^{\,1/2 + c\,\varepsilon}$", 24, INK)
    nofloor = ax.text(px + 0.5 * pw, py + 0.3, "no floor is asked", fontsize=13, color=MUTED, ha="center", va="center")
    brk = ax.text(px + 0.89 * pw, py + ph + 0.1, "a growing wave would break the ceiling here", fontsize=12.5, color=RED, ha="center", va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); show([ld] + lab, ramp(t, at[0], 0.6)); show(W_, ramp(t, at[1], 0.6)); show(shade, 0.09 * ramp(t, at[1], 0.6)); f1.set_alpha(ramp(t, at[1] + 0.6))
        nofloor.set_alpha(ramp(t, at[2])); f2.set_alpha(ramp(t, at[3]))
        a = ramp(t, at[4], 0.8); lw_.set_alpha(a); k = int(len(u) * ease((t - at[4]) / 5.0)); lw_.set_data(X[:max(k, 2)], wave[:max(k, 2)])
        brk.set_alpha(ramp(t, at[4] + 4.5))
    return up


# ----------------------------------------------------------------------------- station 2
def Z_field(fig, T, at):
    """The wanted characters inside the characters of the auxiliary field. at: characters, the field, q and d, unwanted, square-root size."""
    ax = canvas3(fig, 2); kk = kicker(ax, 0.8, 7.6, "The wanted characters among the characters of an auxiliary field", ORANGE)
    rng = np.random.default_rng(7); n = 150; ang = rng.random(n) * 2 * np.pi; rad = np.sqrt(rng.random(n)) * 2.35
    X, Y = 4.2 + rad * np.cos(ang) * 1.25, 4.3 + rad * np.sin(ang); want = rad < 0.85
    ring = ax.add_patch(mpl.patches.Ellipse((4.2, 4.3), 6.3, 5.0, fc="none", ec=AXIS, lw=1.3)); inner = ax.add_patch(mpl.patches.Ellipse((4.2, 4.3), 2.5, 2.0, fc="none", ec=GREEN, lw=1.5))
    dw = ax.scatter(X[want], Y[want], s=34, color=GREEN, zorder=5); du = ax.scatter(X[~want], Y[~want], s=22, color="#5a626d", zorder=4)
    l1 = ax.text(4.2, 6.95, "characters of the auxiliary field", fontsize=12.5, color=MUTED, ha="center", va="center")
    l2 = ax.text(4.2, 4.3, "wanted", fontsize=13, color=BG, ha="center", va="center", weight="semibold", zorder=6,
                 bbox=dict(boxstyle="round,pad=0.25", fc=GREEN, ec="none"))
    P = [panel(ax, 8.6, 6.6, BLUE, "A character", "a rule that gives every whole number\na value according to its class", 17, 13),
         panel(ax, 8.6, 5.0, PURPLE, "Two very large primes", "the auxiliary field comes with them", 17, 13),
         panel(ax, 8.6, 2.75, RED, "Unwanted characters", "the proof asks square-root size\nfor the prime sums of a set of them", 17, 13)]
    f1 = formula(ax, 8.88, 3.85, r"$q \equiv 3\ (8),\quad d \equiv 7\ (16),\quad q \mid d+1$", 17, INK)
    f2 = formula(ax, 8.88, 1.15, r"$|G_\chi(x)| \leq x^{\,1/2+\varepsilon}$", 21, ORANGE)
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); show(P[0], ramp(t, at[0], 0.5)); show([ring, du, l1], ramp(t, at[1], 0.6)); show([inner, dw, l2], ramp(t, at[1] + 0.8, 0.6))
        show(P[1] + [f1], ramp(t, at[2], 0.5)); show(P[2], ramp(t, at[3], 0.5)); du.set_color(RED if t >= at[3] else "#5a626d"); f2.set_alpha(ramp(t, at[4]))
    return up


def Z_candidates(fig, T, at):
    """Counting the candidates. at: the cloud, at least half work, the two failures named, first is rare, second is rare."""
    ax = canvas3(fig, 2); kk = kicker(ax, 0.8, 7.6, "Finding the two primes by counting", ORANGE)
    rng = np.random.default_rng(11); n = 420; X = 0.9 + rng.random(n) * 7.4; Y = 1.6 + rng.random(n) * 5.2
    kind = rng.random(n); bad1 = kind < 0.07; bad2 = (kind >= 0.07) & (kind < 0.2); good = ~(bad1 | bad2)
    sc = ax.scatter(X, Y, s=20, color="#5a626d"); cols = np.array([mpl.colors.to_rgba("#5a626d")] * n)
    order = rng.permutation(n)
    cap = ax.text(0.9, 1.15, "candidate primes", fontsize=12.5, color=MUTED, va="center")
    P = [panel(ax, 9.0, 6.6, GREEN, "At least half of the candidates work", "for q, and then again for d", 17, 13),
         panel(ax, 9.0, 5.0, RED, "First failure", "an L-function has a zero\nclose to the line at one", 17, 13),
         panel(ax, 9.0, 3.05, ORANGE, "Second failure", "a truncated prime sum\nis too large", 17, 13)]
    r1 = ax.text(9.28, 3.72, "rare, since few characters have such a zero", fontsize=12, color=SOFT_INK, va="center")
    r2 = ax.text(9.28, 1.75, "rare, since the squares average to the length", fontsize=12, color=SOFT_INK, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); a = ramp(t, at[0], 0.6); sc.set_alpha(a); cap.set_alpha(a)
        k = int(n * ease((t - at[1]) / 4.0)); c = cols.copy(); idx = order[:max(k, 0)]
        c[idx[good[idx]]] = mpl.colors.to_rgba(GREEN)
        if t >= at[2]: c[idx[bad1[idx]]] = mpl.colors.to_rgba(RED); c[idx[bad2[idx]]] = mpl.colors.to_rgba(ORANGE)
        sc.set_facecolor(c); show(P[0], ramp(t, at[1], 0.5)); show(P[1], ramp(t, at[2], 0.5)); show(P[2], ramp(t, at[2] + 3.0, 0.5))
        r1.set_alpha(ramp(t, at[3])); r2.set_alpha(ramp(t, at[4]))
    return up


def Z_coin(fig, T, at):
    """A walk of plus and minus steps inside a funnel of square-root width. at: the coin, the signs, the square root."""
    ax = canvas3(fig, 2); kk = kicker(ax, 0.8, 7.6, "According to the reader's map, the picture is a coin", ORANGE)
    px, py, pw, ph = 1.3, 1.7, 13.4, 5.2; N = 400
    ax.plot([px, px + pw], [py + ph / 2, py + ph / 2], color=AXIS, lw=1.1); n = np.arange(N + 1); X = px + n / N * pw
    s = 2.1 / np.sqrt(N); up_ = py + ph / 2 + s * np.sqrt(n); dn = py + ph / 2 - s * np.sqrt(n)
    fun = [ax.plot(X, up_, color=ORANGE, lw=1.6, ls="--")[0], ax.plot(X, dn, color=ORANGE, lw=1.6, ls="--")[0]]
    rng = np.random.default_rng(5); walks = [np.concatenate([[0], np.cumsum(rng.choice([-1, 1], N))]) for _ in range(4)]
    L = [ax.plot([], [], color=c, lw=1.7, alpha=0.9)[0] for c in (BLUE, GREEN, PURPLE, "#8fa3b8")]
    lab = ax.text(px + pw - 0.1, py + ph / 2 + s * np.sqrt(N) + 0.3, "about the square root of n", fontsize=13, color=ORANGE, ha="right", va="center")
    cnt = ax.text(px, py - 0.45, "", fontsize=14, color=INK, va="center"); sg = ax.text(px + 4.0, py - 0.45, "each step is plus one or minus one, like a toss of a coin", fontsize=13, color=MUTED, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); k = int(N * np.clip((t - at[0]) / max(T - at[0] - 2.0, 4.0), 0, 1))
        for l, w in zip(L, walks): l.set_data(X[:k + 1], py + ph / 2 + s * w[:k + 1])
        cnt.set_text(f"n = {k}" if t >= at[0] else ""); sg.set_alpha(ramp(t, at[1])); show(fun + [lab], ramp(t, at[2], 0.6))
    return up


# ----------------------------------------------------------------------------- station 3
def Z_classes(fig, T, at):
    """Classes of primes on one side and characters on the other. at: the identity, the weights, the subgroup, m lifts, m copies."""
    ax = canvas3(fig, 3); kk = kicker(ax, 0.8, 7.6, "An exact identity between classes of primes and characters", ORANGE)
    L = box(ax, 0.8, 4.5, 6.0, 2.6, "Primes in certain classes", ["one weighted sum over primes,", "minus its main term"], BLUE)
    R_ = box(ax, 9.2, 4.5, 6.0, 2.6, "Characters of the auxiliary field", ["the prime sums of all characters,", "combined"], PURPLE)
    eq = ax.text(8.0, 5.8, "=", fontsize=44, color=INK, ha="center", va="center", family=HEAD)
    f1 = formula(ax, 0.95, 3.85, r"$A=\sum_p 2\log p\,\sum_i \max(a/p^i - w,\ 0)$", 16.5, BLUE)
    wn = ax.text(0.95, 3.35, "each weight is zero or more", fontsize=12, color=MUTED, va="center")
    rng = np.random.default_rng(3); cx = 9.6 + rng.random(26) * 5.2; cy = 4.72 + rng.random(26) * 0.5; keep = rng.random(26) < 0.4
    dots = ax.scatter(cx, cy, s=30, color=PURPLE, zorder=5)
    sub = ax.text(9.35, 3.85, "Summing over a subgroup cancels every character", fontsize=12.5, color=SOFT_INK, va="center")
    sub2 = ax.text(9.35, 3.45, "with more than one value on it", fontsize=12.5, color=SOFT_INK, va="center")
    M = [ax.add_patch(FancyBboxPatch((0.8 + i * 0.62, 1.6), 0.5, 0.7, boxstyle="round,pad=0,rounding_size=0.08", fc=CARD, ec=BLUE, lw=1.2)) for i in range(9)]
    ml = ax.text(0.8, 2.6, "one weighted sum for each of the m lifts", fontsize=13, color=BLUE, va="center")
    f2 = formula(ax, 7.1, 1.95, r"$\sum_j (A_j - M_j)\ \geq\ m\cdot K\ -\ \mathrm{small}$", 21, INK)
    kn = ax.text(7.1, 1.25, "K is the side of the characters, the same for every lift", fontsize=12, color=MUTED, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); show(L + R_ + [eq], ramp(t, at[0], 0.6)); dots.set_alpha(ramp(t, at[0], 0.6)); show([f1, wn], ramp(t, at[1], 0.5))
        a = ramp(t, at[2], 0.5); show([sub, sub2], a); c = np.array([mpl.colors.to_rgba(PURPLE)] * 26); c[~keep, 3] = 1 - 0.85 * ramp(t, at[2] + 0.8, 1.2); dots.set_facecolor(c)
        if t < at[0]: dots.set_alpha(0)
        show(M + [ml], ramp(t, at[3], 0.5)); show([f2, kn], ramp(t, at[4], 0.5))
    return up


# ----------------------------------------------------------------------------- station 4
def Z_fours(fig, T, at):
    """Eleven conditions, four of which carry the idea, and four further statements. at: eleven, four further, four carry, those four."""
    ax = canvas3(fig, 4); kk = kicker(ax, 0.8, 7.6, "Two different fours", ORANGE)
    t1 = ax.text(0.8, 6.95, "Eleven conditions on a list of real numbers", fontsize=20, color=INK, family=HEAD, va="center")
    rows, nums = [], []; pick = {0: "1", 1: "2", 2: "3", 3: "4"}
    for i in range(11):
        y = 6.35 - i * 0.45
        rows.append(ax.add_patch(FancyBboxPatch((0.8, y - 0.16), 6.2, 0.32, boxstyle="round,pad=0,rounding_size=0.08", fc="#2a313a", ec="none")))
        nums.append(ax.text(0.55, y, pick.get(i, ""), fontsize=13, color=ORANGE, ha="center", va="center", weight="semibold"))
    names = ["first condition, the slope from above", "second condition, the slope from below", "the bridge number below every slope", "the m sums at most the bridge number plus a loss"]
    lab = [ax.text(1.0, 6.35 - i * 0.45, s, fontsize=11.5, color=BG, va="center", weight="semibold") for i, s in enumerate(names)]
    B = box(ax, 9.0, 3.6, 6.2, 3.1, "Taken as given", [], PURPLE, tsize=17)
    brow = [ax.add_patch(FancyBboxPatch((9.3, 5.75 - i * 0.5 - 0.16), 5.6, 0.32, boxstyle="round,pad=0,rounding_size=0.08", fc=PURPLE, ec="none", alpha=0.75)) for i in range(4)]
    bl = ax.text(9.0, 3.2, "four further statements that the step takes as given", fontsize=12.5, color=PURPLE, va="center")
    cl = ax.text(0.8, 1.05, "four of the eleven carry the idea, and this station tells those four", fontsize=13, color=ORANGE, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); a = ramp(t, at[0], 0.5); t1.set_alpha(a); show(rows, a)
        b = ramp(t, at[1], 0.5) * (1 - 0.6 * ramp(t, at[2], 0.5)); show(B + [bl], b)
        for r in brow: r.set_alpha(0.75 * b)
        c = ramp(t, at[2], 0.5)
        for i, r in enumerate(rows): r.set_facecolor(ORANGE if i < 4 and t >= at[2] else "#2a313a")
        show(lab, c); cl.set_alpha(c); show(nums, ramp(t, at[3], 0.4))
    return up


def Z_lattice(fig, T, at):
    """A lattice, its slope, the first lattice and the further lattices with their maps. at: lattice, slope, first, further, map, height bound."""
    ax = canvas3(fig, 4); kk = kicker(ax, 0.8, 7.6, "A lattice and its slope", ORANGE)
    a_, b_ = np.array([0.62, 0.12]), np.array([0.22, 0.56]); o = np.array([1.5, 2.3]); pts = np.array([o + i * a_ + j * b_ for i in range(8) for j in range(7)])
    sc = ax.scatter(pts[:, 0], pts[:, 1], s=26, color=BLUE); cell = ax.add_patch(mpl.patches.Polygon([o + 3 * a_ + 3 * b_, o + 4 * a_ + 3 * b_, o + 4 * a_ + 4 * b_, o + 3 * a_ + 4 * b_], fc=PURPLE, alpha=0.6, ec="none"))
    f1 = formula(ax, 1.2, 1.35, r"$\mathrm{slope} = -\,\log(\mathrm{volume\ of\ one\ cell})\ /\ \mathrm{dimension}$", 17, INK)
    fl = ax.text(1.5, 6.75, "the first lattice", fontsize=14, color=BLUE, va="center")
    F = []
    for k in range(3):
        oo = np.array([10.4 + k * 1.75, 5.2 - k * 1.45]); sc2 = 0.5 + 0.12 * k
        pp = np.array([oo + sc2 * (i * np.array([0.42, 0.05]) + j * np.array([0.1, 0.4])) for i in range(4) for j in range(4)])
        F.append([ax.scatter(pp[:, 0], pp[:, 1], s=13, color=GREEN), arrow(ax, (oo[0] - 0.25, oo[1] + 0.3), (7.3, 4.2 + 0.5 * (1 - k)), color=GREEN, rad=0.12)])
    fu = ax.text(10.3, 6.95, "further lattices, each with a map", fontsize=14, color=GREEN, va="center")
    hb = panel(ax, 9.4, 1.75, ORANGE, "The height bound", "bounds how much the map can stretch a length,\non a logarithmic scale", 16, 12.5)
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); sc.set_alpha(ramp(t, at[0], 0.6)); cell.set_alpha(0.6 * ramp(t, at[1], 0.5)); f1.set_alpha(ramp(t, at[1] + 0.5))
        fl.set_alpha(ramp(t, at[2]))
        for k, g in enumerate(F):
            g[0].set_alpha(ramp(t, at[3] + 0.3 * k, 0.5)); g[1].set_alpha(ramp(t, at[4] + 0.3 * k, 0.5))
        fu.set_alpha(ramp(t, at[3])); show(hb, ramp(t, at[5], 0.5))
    return up


def Z_axis(fig, T, at):
    """The chain of the four conditions on one axis.

    at: first condition, second condition, bridge number, loss, then the chain in four moves: take off the height
    bound, use the second condition, use the first condition, the m sums.
    """
    ax = canvas3(fig, 4); kk = kicker(ax, 0.8, 7.6, "Four conditions that form a chain", ORANGE)
    C = [formula(ax, 0.8, 6.75, r"1.$\ \ \mu_0 + h_u \ \leq\ m\cdot(\mathrm{main\ term}) + \mathrm{errors}$", 15.5),
         formula(ax, 0.8, 6.05, r"2.$\ \ \mathrm{mean}(\mu_u - h_u) - \log J - \mathrm{corr.} \ \leq\ \mu_0$", 16.5),
         formula(ax, 0.8, 5.35, r"3.$\ \ \beta \ \leq\ \mu_u$", 16.5), formula(ax, 0.8, 4.65, r"4.$\ \ A_1 + \dots + A_m \ \leq\ \beta + \mathrm{loss}$", 16.5)]
    legend = ax.text(0.8, 3.75, "μ₀ slope of the first lattice,  μᵤ and hᵤ slope and height bound\nof a further lattice,  β the bridge number,  J their number", fontsize=11.5, color=MUTED, va="center", linespacing=1.5)
    x = 10.9; ax.plot([x, x], [1.3, 7.2], color=AXIS, lw=1.4)
    def mark(y, s, c): return [ax.plot([x - 0.25, x + 0.25], [y, y], color=c, lw=3, solid_capstyle="round")[0], ax.text(x + 0.45, y, s, fontsize=12.5, color=c, va="center")]
    ceil = mark(6.9, "m times the main term, plus errors", ORANGE); m3 = mark(4.9, "slope of the first lattice", BLUE)
    m2 = mark(3.6, "mean of slope minus height bound", GREEN); m1 = mark(2.3, "bridge number minus mean height bound", PURPLE)
    lift = [arrow(ax, (x - 0.5, 4.9), (x - 0.5, 6.7), color=BLUE, lw=2), ax.text(x - 0.7, 5.8, "plus the mean\nheight bound", fontsize=10.5, color=BLUE, ha="right", va="center")]
    res = formula(ax, 0.8, 2.35, r"$A_1 + \dots + A_m \ \leq\ m\cdot(\mathrm{main\ term}) + \mathrm{total\ error}$", 18.5, ORANGE)
    rn = ax.text(0.8, 1.65, "the total error holds the errors, the logarithm, the corrections and the loss", fontsize=12, color=MUTED, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2))
        for c, t0 in zip(C, at[:4]): c.set_alpha(ramp(t, t0, 0.5))
        legend.set_alpha(ramp(t, at[0] + 1.0)); show(m1, ramp(t, at[4], 0.5)); show(m2 + m3, ramp(t, at[5], 0.5)); show(ceil + lift, ramp(t, at[6], 0.5))
        show([res, rn], ramp(t, at[7], 0.5))
    return up


# ----------------------------------------------------------------------------- station 5
def Z_chain(fig, T, at):
    """The chain of m links through spaces of growing rank, and the main term of a lift. at: chain, spaces and rank, lifts, main term, m times."""
    ax = canvas3(fig, 5); kk = kicker(ax, 0.8, 7.6, "A chain of m links through a row of spaces", ORANGE)
    n = 7; G = []
    for i in range(n):
        s = 0.55 + 0.17 * i; x = 1.2 + i * 2.0; y = 5.4
        G.append([ax.add_patch(FancyBboxPatch((x - s / 2, y - s / 2), s, s, boxstyle="round,pad=0,rounding_size=0.08", fc=CARD, ec=BLUE, lw=1.5)),
                  ax.text(x, y - s / 2 - 0.3, ["k", "k + (t+1)", "k + 2(t+1)", "…", "…", "…", "k + m(t+1) − 1"][i], fontsize=10.5, color=MUTED, ha="center", va="center")])
        if i: G[-1].append(arrow(ax, (x - 2.0 + (0.55 + 0.17 * (i - 1)) / 2 + 0.1, y), (x - s / 2 - 0.1, y), color=ORANGE))
    rk = ax.text(1.2, 6.75, "each space has a unitary group, and its rank grows by the same amount", fontsize=13, color=SOFT_INK, va="center")
    lf = ax.text(1.2, 3.85, "According to the reader's map, the links are the theta lifts of the author's note.", fontsize=13.5, color=ORANGE, va="center")
    f1 = formula(ax, 1.2, 2.75, r"$\mathrm{one\ piece\ for\ each\ top\ place:}\quad a\log a\ -\ a\ -\ a\,\omega$", 19, INK)
    f2 = ax.text(1.2, 1.85, "A chain of m lifts adds this main term m times, the m times a main term of the fourth station.", fontsize=13, color=SOFT_INK, va="center")
    qt = ax.text(1.2, 3.3, "According to the author, the chain of lifts “wins multiplicity m”.", fontsize=13.5, color=INK, va="center")
    def up(t):
        qt.set_alpha(ramp(t, cue(at, 5, at[2] + 6.0)))
        kk.set_alpha(ramp(t, 0.2))
        for i, g in enumerate(G): show(g, ramp(t, at[0] + 0.25 * i, 0.4))
        rk.set_alpha(ramp(t, at[1])); lf.set_alpha(ramp(t, at[2])); f1.set_alpha(ramp(t, at[3])); f2.set_alpha(ramp(t, at[4]))
    return up


def Z_young(fig, T, at):
    """A Young diagram with one hook, and the rows of a lift beside it. at: interlacing, the diagram, the hook, the inequality, matching rows, the top row."""
    ax = canvas3(fig, 5); kk = kicker(ax, 0.8, 7.6, "The error of a lift, interlacing and the hook product", ORANGE)
    rows = [7, 5, 5, 3, 2]; s = 0.62; x0, y0 = 1.1, 6.6; cells = {}
    for r, n in enumerate(rows):
        for c in range(n):
            cells[(r, c)] = ax.add_patch(Rectangle((x0 + c * s, y0 - (r + 1) * s), s, s, fc=CARD, ec=BLUE, lw=1.2))
    hook = [(1, 1)] + [(1, c) for c in range(2, 5)] + [(r, 1) for r in range(2, 5)]
    dl = ax.text(x0, y0 + 0.3, "a Young diagram, no row longer than the row above", fontsize=12.5, color=MUTED, va="center")
    hl = ax.text(x0 + 5.4 * s, y0 - 2.9 * s, "the hook of a box", fontsize=12.5, color=ORANGE, va="center")
    f1 = formula(ax, 1.1, 2.35, r"$\lambda_1!\,\lambda_2!\cdots\lambda_r!\ \leq\ \mathrm{product\ of\ the\ hook\ lengths}$", 18, INK)
    il = panel(ax, 8.4, 6.75, PURPLE, "Interlacing", "two rows of numbers of a lift\nalternate strictly in size", 16, 12.5)
    L = []
    for r in range(5):
        y = 4.55 - r * 0.5; w = [5.6, 4.6, 3.9, 3.0, 2.2][r]
        L.append(ax.add_patch(FancyBboxPatch((8.4, y - 0.15), w, 0.3, boxstyle="round,pad=0,rounding_size=0.08", fc=GREEN if r else ORANGE, ec="none", alpha=0.85)))
    ll = ax.text(8.4, 5.05, "rows of numbers of a lift", fontsize=12.5, color=MUTED, va="center")
    tr = ax.text(14.2, 4.55, "top row, the main term", fontsize=11.5, color=ORANGE, va="center")
    mr = ax.text(8.4, 1.85, "According to the reader's map, each middle row\nis matched with one row of the diagram.", fontsize=12.5, color=SOFT_INK, va="center", linespacing=1.4)
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); show(il, ramp(t, at[0], 0.5)); a = ramp(t, at[1], 0.6)
        for p in cells.values(): p.set_alpha(a); p.set_facecolor(CARD)
        dl.set_alpha(a)
        if t >= at[2]:
            for k in hook: cells[k].set_facecolor(ORANGE)
        hl.set_alpha(ramp(t, at[2])); f1.set_alpha(ramp(t, at[3])); show(L + [ll], ramp(t, at[4], 0.5)); mr.set_alpha(ramp(t, at[4] + 0.5)); tr.set_alpha(ramp(t, at[5]))
    return up


# ----------------------------------------------------------------------------- station 6
def Z_curves(fig, T, at):
    """Two parts of the error over m. at: the first part, the second part, after the division, equal, the exponent, the range."""
    ax = canvas3(fig, 6); kk = kicker(ax, 0.8, 7.6, "Two parts of the error, over the number m of lifts", ORANGE)
    px, py, pw, ph = 1.6, 1.9, 9.2, 4.9
    ax.plot([px, px + pw], [py, py], color=AXIS, lw=1.2); ax.plot([px, px], [py, py + ph], color=AXIS, lw=1.2)
    ax.text(px + pw, py - 0.35, "m, the number of lifts", fontsize=12, color=MUTED, ha="right", va="center")
    u = np.linspace(0.12, 1, 400); X = px + u * pw; fall = py + ph * 0.14 / u * 0.62; rise = py + ph * u * 0.78
    lf, = ax.plot(X, np.clip(fall, py, py + ph), color=BLUE, lw=2.6); lr, = ax.plot(X, rise, color=GREEN, lw=2.6)
    um = np.sqrt(0.14 * 0.62 / 0.78); xm = px + um * pw; ym = py + ph * um * 0.78
    dot = [ax.add_patch(Circle((xm, ym), 0.12, fc=ORANGE, ec="none", zorder=6)), ax.plot([xm, xm], [py, ym], color=ORANGE, lw=1.3, ls="--")[0],
           ax.text(xm, py - 0.35, "m = √x", fontsize=14, color=ORANGE, ha="center", va="center", weight="semibold")]
    band = ax.add_patch(Rectangle((xm - 0.9, py), 1.8, ph, fc=ORANGE, alpha=0.08, ec="none"))
    l1 = ax.text(px + 0.75, py + ph - 0.2, "about x divided by m", fontsize=13, color=BLUE, va="center"); l2 = ax.text(px + pw - 0.1, py + ph * 0.86, "about m", fontsize=13, color=GREEN, ha="right", va="center")
    P = [panel(ax, 11.5, 6.6, BLUE, "A part without a factor m", "about x, in suitable units", 15.5, 12.5), panel(ax, 11.5, 5.2, GREEN, "m times an allowance", "about m times m", 15.5, 12.5),
         panel(ax, 11.5, 3.8, ORANGE, "Divided by a multiple of m", "the bound for one copy", 15.5, 12.5)]
    f1 = formula(ax, 11.6, 2.45, r"$\sqrt{x} = x^{1/2}$", 26, ORANGE)
    rg = ax.text(11.6, 1.55, "the range for m is a premise", fontsize=12.5, color=MUTED, va="center")
    def up(t):
        kk.set_alpha(ramp(t, 0.2)); show(P[0], ramp(t, at[0], 0.5)); show(P[1], ramp(t, at[1], 0.5)); show(P[2], ramp(t, at[2], 0.5))
        a = ramp(t, at[2] + 1.5, 0.6); lf.set_alpha(a); lr.set_alpha(a); l1.set_alpha(a); l2.set_alpha(a)
        show(dot, ramp(t, at[3], 0.5)); f1.set_alpha(ramp(t, at[4])); band.set_alpha(0.08 * ramp(t, at[5])); rg.set_alpha(ramp(t, at[5]))
    return up


# ----------------------------------------------------------------------------- the parts and the close
def Y_parts(fig, T, caps, at, clip="parts", start=0.0):
    """The four parts lit one after another in the landscape, with a caption for each."""
    ax = canvas3(fig, 7, "Part 3 · How the stations fit together", grain=False); frame = backdrop(ax, clip, start, left=0.7, bottom=0.97, corner=0.92)
    arts = []
    for kick, big, small in caps:
        arts.append([kicker(ax, 0.8, 2.95, kick, ORANGE), ax.text(0.8, 2.25, big, fontsize=31, color=INK, family=HEAD, va="center"),
                     ax.text(0.8, 1.45, small, fontsize=15, color=SOFT_INK, va="center", linespacing=1.4)])
    def up(t):
        frame(t)
        for i, g in enumerate(arts):
            end = at[i + 1] if i + 1 < len(at) else T + 9
            show(g, ramp(t, at[i], 0.4) * (1 - ramp(t, end - 0.3, 0.3)))
    return up


CREDITS_DIM3 = 0.8


def Y_finale(fig, T, lines, at, credits, clip="close"):
    """The two closing lines and the credits, as one shot over the landscape with the route lit."""
    ax = canvas3(fig, 7, grain=False); frame = backdrop(ax, clip, 0.0, left=0.97, dim=0.2, later=(credits, 2.0, dict(dim=CREDITS_DIM3)))
    big = [ax.text(0.8, 5.6 - i * 2.3, s_, fontsize=38, color=c, family=HEAD, va="center", linespacing=1.1) for i, (s_, c) in enumerate(zip(lines, (INK, ORANGE)))]
    title = ax.text(0.8, 7.7, "Predicting Primes · Part 3", fontsize=38, color=INK, family=HEAD, va="center")
    def block(x, y, k, rows, t0):
        g = [kicker(ax, x, y, k, ORANGE)]
        for i, (s_, c, w_) in enumerate(rows): g.append(ax.text(x, y - 0.48 - i * 0.4, s_, fontsize=12.5, color=c, weight=w_, va="center"))
        return g, t0
    n, m = "normal", "semibold"
    B = [block(0.8, 6.6, "The claimed proof", [("Levent Alpöge, “remark”, and the Lean code", INK, m), ("published on 20 November 2026", SOFT_INK, n),
                                                 ("Figures of the code come from counts of its files", SOFT_INK, n), ("and from the notes of the people who check it.", SOFT_INK, n)], 1.4),
         block(8.4, 6.6, "The reader's map", [("Written by an AI model from the formal text,", INK, m), ("checked against it by further runs of the model", SOFT_INK, n),
                                                ("and by a model of another maker.", SOFT_INK, n), ("No mathematician has checked it yet.", SOFT_INK, n)], 2.9),
         block(0.8, 4.1, "The landscape of the proof", [("Each dot is one file of the published code,", SOFT_INK, n), ("raised by the longest chain of imports below it.", SOFT_INK, n),
                                                          ("The lit files are those the route rests on.", SOFT_INK, n)], 4.4),
         block(8.4, 4.1, "Narration", [("AI-generated voice (NotebookLM), from an original script", SOFT_INK, n)], 5.9),
         block(8.4, 2.9, "Status", [("A claimed proof. On 24 November 2026 the end-to-end run", SOFT_INK, n), ("of the machine checks had not finished.", SOFT_INK, n)], 6.9)]
    c = ax.text(0.8, 0.9, "© 2026 Marko T. Manninen", fontsize=15, color=INK, weight="semibold", va="center")
    def up(t):
        frame(t); stay = 1 - ramp(t, credits, 0.7); show(ax.chapter_line, stay)
        for a_, t0 in zip(big, at): a_.set_alpha(ramp(t, t0, 0.6) * stay)
        title.set_alpha(ramp(t, credits + 0.9, 0.7))
        for g, t0 in B: show(g, ramp(t, credits + t0))
        c.set_alpha(ramp(t, credits + 8.4))
    return up
