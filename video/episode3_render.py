"""Schedule and renderer of the animated Part 3 video.

Usage:
  python3 video/episode3_render.py list             # print the schedule
  python3 video/episode3_render.py render all 6     # render every scene with six processes side by side
  python3 video/episode3_render.py render 3,7-9     # render chosen scenes
  python3 video/episode3_render.py still all        # one still per scene into build/episode3/animated/still/
  python3 video/episode3_render.py still 12 0.4     # the still at 40 % of the scene's length

The schedule names the phrase of the narration at which a scene starts, and the phrases at which
the parts of its picture appear. episode3_timeline.py turns these into seconds of the cut
narration, which holds both halves and the interlude between them.
"""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from episode3_scenes import *  # noqa: E402,F401,F403
from episode3_timeline import INTERLUDE, Timeline  # noqa: E402
from matplotlib.animation import FFMpegWriter  # noqa: E402
from paths import build_dir  # noqa: E402

CREDITS = 16.0  # seconds of credits after the narration


class Abs(list):
    """Moments of the narration that the schedule turns into seconds from the start of a scene."""


def schedule():
    """Return the timeline and the scenes as (start, end, scene, options, name), in edit time."""
    tl = Timeline(); E = tl.edit; half = tl.seam[1]; rows = []
    S = tl.say
    def B(phrase, after=0.0, end=False):  # a phrase of the second half
        return tl.say(phrase, max(after, half), end)

    def A(*moments):
        return Abs(m for m in moments)

    def add(when, fn, edit=False, **kw):
        rows.append((when if edit else E(when), fn, kw))

    # ---- the opening and the formal text
    add(0.0, Y_title, edit=True)
    add(S("a first reading of the whole route") - 0.2, Y_panels, station=0, kick="What has changed since Part 2", clip="open", start=8.0,
        items=[(BLUE, "A first reading of the whole route", "Part 2 quoted a reader's map for one step.\nThe map now covers the route."),
               (GREEN, "An AI model read the formal text", "statement by statement, and wrote down in ordinary\nmathematical language what each statement says"),
               (PURPLE, "A second AI model checked the claims", "against the formal text. This video uses the claims\nas they stand after that check.")],
        at=A(S("a first reading of the whole route"), S("an ai model literally read that text"), S("then a second ai model checked")))
    add(S("lets talk numbers for a second"), Y_numbers, start=30.0,
        at=A(S("on the day it was published the formal text had"), S("there were about 106 million declarations"), S("a count from the compiled text shows"),
             S("a comparison made by lean itself"), S("the step that produces the exponent one half")))
    add(S("and to give you the state of the machine checks"), Y_panels, station=0, kick="The state of the machine checks, and the question",
        items=[(ORANGE, "24 November 2026", "The notes of the people who check the formal text say that\nthe end-to-end run with the tool Comparator has not finished.\nIts result will be added when it has."),
               (BLUE, "The one question of this video", "How does the claimed proof get from the zeros\nto the exponent one half?")],
        at=A(S("on the 24th of november 2026"), S("how does the claimed proof get from the zeros")))
    add(S("we can actually give the whole route in one breath"), Y_route,
        at=A(S("a statement about zeros", after=140.0), S("an auxiliary field", after=140.0), S("a sum over primes", after=140.0), S("one slope", after=140.0),
             S("a chain of lifts", after=140.0), S("and the exponent one half", after=140.0)))
    add(S("this map brilliantly shows us"), Z_structure,
        at=A(S("so the first step is the first station"), S("the second step takes three stations"), S("the station of the auxiliary field tells where"),
             S("and the station of the chain of lifts belongs"), S("this explainer is going to walk that chain backwards")))
    # ---- station 1
    t = S("one statement and a window", after=S("the last scene will put the four parts together"))
    add(t, Y_card, num=1, sub="No zero to the right of the line, if a ceiling holds on windows")
    add(S("the five theorems of the claimed proof essentially"), Y_panels, station=1, kick="From the five theorems to one statement",
        items=[(ORANGE, "One statement", "No Dirichlet L-function has a zero\nto the right of the line at one half."),
               (BLUE, "The difference", "a weighted sum over the primes up to a number x,\nminus its main term")],
        at=A(S("no dirichlet l function has a zero", after=t), S("the proof works with a weighted sum", after=t)), size=(24, 16), y0=6.4)
    add(S("but the proof needs the ceiling only"), Z_windows,
        at=A(S("but the proof needs the ceiling only") + 0.3, S("a stretch starts at a number y"), S("so the proof sets no floor"), S("the ceiling is x raised to an exponent"),
             S("a zero to the right of the line would leave a wave")))
    # ---- station 2
    t = S("auxiliary field and primes")
    add(t, Y_card, num=2, sub="Where the wanted characters are placed, and what it costs")
    add(S("moving on to the station of the auxiliary field"), Z_field,
        at=A(S("each dirichlet l function is built from a rule", after=t), S("the proof places the characters it wants among", after=t),
             S("moving on to the station of the auxiliary field") + 0.6, S("it also has characters that the proof does not want"), S("one condition of the proof asks that each")))
    add(S("so how does it get there"), Z_candidates,
        at=A(S("so how does it get there") + 0.3, S("at least half of the candidates for q work"), S("a candidate fails in one of two ways"),
             S("the first failure is rare"), S("the second is also rare")))
    add(S("the picture behind the second count is a coin") - 1.6, Z_coin,
        at=A(S("the picture behind the second count is a coin"), S("the characters built from a prime take the values"), S("and a sum of n tosses")))
    add(S("the wanted characters sit among the characters"), Y_panels, station=2, kick="What this station hands on",
        items=[(GREEN, "The wanted characters sit among the characters of the auxiliary field", ""),
               (ORANGE, "Square-root size for the unwanted characters of a certain set", "under the conditions of this station"),
               (BLUE, "The station of the exponent uses that bound at its last step", "")],
        at=A(S("the wanted characters sit among the characters"), S("and under the conditions of this station"), S("the station of the exponent uses that bound")), size=(18, 13.5), y0=6.3)
    # ---- station 3
    t = S("characters to prime classes")
    add(t, Y_card, num=3, sub="An identity turns the characters into primes in classes")
    add(S("now the station of the auxiliary field gave each character"), Z_classes,
        at=A(S("these prime sums combined over all characters", after=t), S("each prime enters with a weight", after=t), S("the proof then adds this up over a subgroup"),
             S("from here on m is the number of lifts"), S("the m sums together minus their m main terms")))
    add(S("the question about zeros has now become"), Y_panels, station=3, kick="What this station hands on",
        items=[(ORANGE, "The question has changed", "How far can the m weighted sums over primes\nexceed their main terms?")],
        at=A(S("the question about zeros has now become") + 0.2), size=(30, 22), y0=5.6)
    # ---- the interlude and station 4
    add(tl.inserts[0][1], Y_interlude, edit=True)
    t = B("in the proof a bound on that excess")
    add(t, Z_fours, at=A(B("11 conditions on a list of real numbers"), B("together with four further statements"), B("four carry the idea"), B("this station tells those four")))
    add(B("first lets explain a lattice and its slope"), Z_lattice,
        at=A(B("a lattice is basically a regular grid"), B("its slope is minus the logarithm"), B("one of the numbers of the list is the slope"),
             B("the list also holds one slope for each"), B("each further lattice comes with a map"), B("the height of a map measures")))
    add(B("the first condition bounds the slope of the first lattice"), Z_axis,
        at=A(B("the first condition bounds the slope of the first lattice"), B("the second condition bounds the same slope"), B("one says that a certain number lies below"),
             B("the other says that the m weighted sums"), B("the bridge number lies below the slope of every further lattice"), B("by the second condition that average"),
             B("by the first condition the slope of the first lattice"), B("by the last of the four conditions")))
    add(B("in the proof it also derives the second condition"), Y_panels, station=4, kick="Where the two conditions come from",
        items=[(GREEN, "The second condition is derived", "when the further lattices are many, each of small dimension,\nand three bounds on matrices of the maps hold"),
               (PURPLE, "According to the reader's map", "the maps nearly keep lengths in the mean, and their images\nfill the first lattice evenly"),
               (ORANGE, "The first condition comes from the chains of lifts", "which the next station tells")],
        at=A(B("in the proof it also derives the second condition"), B("according to the readers map those bounds say"), B("the first condition comes from the chains of lifts")), size=(19, 13.5))
    # ---- station 5
    t = B("the chain of lifts passing through spaces")
    add(t, Y_card, num=5, sub="Where the first condition comes from")
    add(B("in the proof each further lattice comes with a chain"), Z_chain,
        at=A(B("in the proof each further lattice comes with a chain") + 0.3, B("each space has a group of symmetries"), B("these links are the theta lifts"),
             B("that main term has one piece for each member"), B("a chain of m lifts adds that main term m times"), B("according to the author the chain of lifts")))
    add(B("a second statement of the proof bounds the rest"), Z_young,
        at=A(B("one of them says that two rows of numbers"), B("a young diagram is a stack of rows"), B("the hook of a box is the box itself"),
             B("the proof shows that the product of the factorials"), B("the proof of the bound matches rows"), B("and the top row of the lift is handled apart")))
    add(B("to say what this station hands on"), Y_panels, station=5, kick="What this station hands on",
        items=[(ORANGE, "The right side of the first condition", "the main term m times, and an error term for each lift"), (BLUE, "The next station weighs those errors", "")],
        at=A(B("it hands the station of the slope the right side"), B("and the next station weighs those errors")), size=(22, 15), y0=6.2)
    # ---- station 6
    t = B("reaching exponent one half")
    add(t, Y_card, num=6, sub="Here the video turns round and walks forwards to the goal")
    add(B("in the proof the total error of the station of the slope"), Z_curves,
        at=A(B("one part carries no factor m"), B("the other is m times an allowance"), B("the proof divides the error by a multiple of m"),
             B("they are equal when m is the square root of x"), B("the square root of x is x to the power one half"), B("this step of the proof takes as given")))
    add(B("according to the author whose note says") - 0.3, Y_quote, station=6, who="Levent Alpöge", role="in his note “remark”, 20 November 2026",
        source="The length of the chain, in the author's words", quote=["Time to take m", "like √X."],
        at=A(B("time to take m like the square root of x"), B("time to take m like the square root of x", end=True)))
    add(B("this step of the proof takes as given that m lies"), Y_panels, station=6, kick="The last step, back to the first station",
        items=[(PURPLE, "The range for m is a premise", "This step takes it as given and makes no choice of m."),
               (GREEN, "A ceiling for the wanted characters", "once the prime sums of the unwanted characters that did not cancel\nare added, which the station of the auxiliary field bounded"),
               (ORANGE, "The ceiling that the first station asked for", "From it the claimed proof concludes that no zero lies\nto the right of the line.")],
        at=A(B("this step of the proof takes as given that m lies") + 0.2, B("the bound for one copy becomes a ceiling"), B("this is the ceiling that the first station asked for")), size=(19, 13.5))
    # ---- how the stations fit together
    add(B("at the goal of the route the formal text has one single line"), Y_parts, start=1.0,
        caps=[("One line of the formal text", "It joins four parts", "Each part lights the files that it rests on."),
              ("First part, station 1", "A ceiling on windows gives the zeros", "108 declarations"),
              ("Second part, stations 3, 4 and 6", "The main inequality", "A field and lattices with two requirements give the ceiling. 546 declarations."),
              ("Third part, station 2", "The auxiliary field exists", "with its two primes and the square-root size. 3,488 declarations."),
              ("Fourth part, station 5", "The lattices exist, with their conditions", "The bound for one lift belongs here. 51,775 declarations.")],
        at=A(B("at the goal of the route the formal text has one single line"), B("the first is the step of the first station"), B("the second is a step that this explainer calls the main inequality"),
             B("one proves that the auxiliary field exists"), B("the other proves that the lattices of the root exist")))
    add(B("some declarations serve more than one part"), Z_structure, full=True, clip="parts", start=53.0,
        at=A(B("some declarations serve more than one part") + 0.2, B("some declarations serve more than one part") + 0.5, B("some declarations serve more than one part") + 0.8,
             B("some declarations serve more than one part") + 1.1, B("so the four parts together use about 55000"), B("the four parts together take three statements as given")))
    add(B("the three premises carry names from advanced mathematics"), Y_panels, station=7, kick="The three premises, by name", label="Part 3 · What the route takes as given",
        items=[(GREEN, "A parametrisation of the cuspidal characters", "of general linear groups over prime fields"),
               (BLUE, "A bound on lengths of Galois cohomology groups", "that comes from Galois representations"),
               (PURPLE, "A long list of statements about the objects of the route", "one of which says that the chains of lifts exist")],
        at=A(B("they are a parametrization of the cuspidal characters"), B("a bound on lengths of galois cohomology"), B("and a long list of statements about the objects")),
        note="The next video is about the window of the first station.", note_at=B("the next explainers of the series go deeper"), size=(19, 13.5))
    rows[-1][2]["note_at"] = Abs([rows[-1][2]["note_at"]])
    add(B("the reading has begun and its first reader was a machine") - 0.4, Y_finale,
        lines=["The reading has begun,\nand its first reader was a machine.", "What the claimed proof needs next is people\nwho check that reading, one station at a time."],
        at=A(B("the reading has begun and its first reader was a machine"), B("what the claimed proof needs next is people")))
    rows[-1][2]["credits"] = tl.length - rows[-1][0]

    rows = [r for r in rows if r]
    # a card stays for at least four seconds, so the scene after it starts that much later while the narrator goes on
    for i, (e0, fn, kw) in enumerate(rows[:-1]):
        if fn in (Y_card, Y_title) and rows[i + 1][0] - e0 < 4.0:
            rows[i + 1] = (e0 + 4.0, rows[i + 1][1], rows[i + 1][2])
    out = []
    for i, (e0, fn, kw) in enumerate(rows):
        e1 = rows[i + 1][0] if i + 1 < len(rows) else tl.length + CREDITS
        if e1 <= e0:
            raise SystemExit(f"Scene {i} ({fn.__name__}) starts at {e0:.2f} s and the next one at {e1:.2f} s.")
        opts = {}
        for k, v in kw.items():
            if isinstance(v, Abs):
                v = [E(m) - e0 for m in v]; v = v[0] if k == "note_at" else v
            opts[k] = v
        out.append((e0, e1, fn, opts, f"{i:02d}_{fn.__name__}"))
    return tl, out


def frames(e0, e1):
    f0, f1 = round(e0 * FPS2), round(e1 * FPS2)
    return f0, f1, (f1 - f0) / FPS2


def render(sched, idx):
    e0, e1, fn, kw, name = sched[idx]; f0, f1, T = frames(e0, e1)
    fig = plt.figure(figsize=(W, H), dpi=DPI); up0 = fn(fig, T, **kw)
    _o = fig.add_axes([0, 0, 1, 1], zorder=1000); _o.axis("off"); _o.patch.set_alpha(0)
    _r = Rectangle((0, 0), 1, 1, color=BG, transform=_o.transAxes); _o.add_patch(_r)
    def up(t): up0(t); _r.set_alpha(float(1 - ease(t / 0.35)))
    out = str(build_dir("episode3/animated/seg") / f"s{idx:03d}.mp4"); tmp = out + ".tmp.mp4"
    w = FFMpegWriter(fps=FPS2, codec="libx264", extra_args=["-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv420p"])
    with w.saving(fig, tmp, DPI):
        for f in range(f1 - f0): up(f / FPS2); w.grab_frame()
    os.replace(tmp, out); plt.close(fig)
    print(f"rendered {name}, {T:.1f} s", flush=True)


def still(sched, idx, share):
    e0, e1, fn, kw, name = sched[idx]; _, _, T = frames(e0, e1)
    fig = plt.figure(figsize=(W, H), dpi=DPI); up = fn(fig, T, **kw)
    up(0.0); up(T * share)
    out = build_dir("episode3/animated/still") / f"{name}.png"
    fig.savefig(out, dpi=50); plt.close(fig)
    return out


def pick(arg, n):
    if arg == "all":
        return list(range(n))
    ids = []
    for part in arg.split(","):
        a, _, b = part.partition("-")
        ids += list(range(int(a), int(b or a) + 1))
    return ids


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "list"
    tl, sched = schedule()
    if mode == "list":
        for i, (e0, e1, fn, kw, name) in enumerate(sched):
            print(f"{i:3d}  {e0:7.2f} to {e1:7.2f} s  {e1 - e0:5.1f} s  {fn.__name__}")
        print(f"narration {tl.length:.2f} s, interlude at {tl.inserts[0][1]:.2f} s for {INTERLUDE} s")
    elif mode == "still":
        share = float(sys.argv[3]) if len(sys.argv) > 3 else 0.9
        for i in pick(sys.argv[2], len(sched)):
            print(still(sched, i, share))
    elif mode == "render":
        ids = pick(sys.argv[2], len(sched)); jobs = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        if jobs > 1:
            procs = [subprocess.Popen([sys.executable, __file__, "render", ",".join(map(str, ids[k::jobs]))]) for k in range(jobs) if ids[k::jobs]]
            if any(p.wait() for p in procs):
                raise SystemExit("A render process failed.")
        else:
            for i in ids:
                render(sched, i)
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
