"""Schedule and renderer of the animated Part 2 video.

Usage:
  python3 video/episode2_render.py list             # print the schedule
  python3 video/episode2_render.py render all       # render every scene into build/episode2/animated/seg/
  python3 video/episode2_render.py render 3,7-9     # render chosen scenes
  python3 video/episode2_render.py render all 6     # render with six processes side by side
  python3 video/episode2_render.py still 3,7-9      # one still per scene into build/episode2/animated/still/
  python3 video/episode2_render.py still 12 0.4     # the still at 40 % of the scene's length

The schedule names the phrase of the narration at which a scene starts, and the phrases at which
the parts of its picture appear. episode2_timeline.py turns these into seconds, so the pictures
follow the narrator also after the narration has been cut by the edit list.
"""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from episode2_scenes import *  # noqa: E402,F401,F403
from episode2_timeline import Timeline  # noqa: E402
from matplotlib.animation import FFMpegWriter  # noqa: E402
from paths import build_dir  # noqa: E402

CREDITS = 16.0  # seconds of credits after the narration


class Abs(list):
    """Moments of the narration that the schedule turns into seconds from the start of a scene."""


def schedule():
    """Return the timeline and the scenes as (start, end, scene, options, name), in edit time."""
    tl = Timeline(); S, E = tl.say, tl.edit; ins = dict(tl.inserts); rows = []

    def A(*moments, after=0.0):
        return Abs(S(m, after) if isinstance(m, str) else m for m in moments)

    def add(when, fn, edit=False, **kw):
        rows.append((when if edit else E(S(when) if isinstance(when, str) else when), fn, kw))

    # ---- chapter 1, the news
    add(0.0, X_title)
    add("see a mathematician just published", X_news, start=E(S("see a mathematician just published")),
        at=A("see a mathematician just published", "it was published entirely", "now several independent programs", "yet no human"))
    # ---- chapter 2, where Part 1 left us (starts after the news collage)
    add(ins["A"], X_chapter, edit=True, num=2, sub="How accurately can we predict the primes?", clip="cards", start=0.0)
    add("we were asking how accurately", R_stair, at=A("now gausss smooth estimate", "is all about its error margin"))
    add("back in 1859", R_strip, at=A("a zero with a real part", "so the famous riemann hypothesis says", "if thats true", "then in autumn 2026",
                                     "and a proof checker verified it", "but the hypothesis itself stayed open"))
    # ---- chapter 3, what was announced
    add("well this explainer picks up", X_chapter, num=3, sub="A four-page note, and 17.4 million lines of code", clip="cards", start=7.0)
    add(S("so the author of this new bombshell") + 1.9, X_author,
        at=A(S("so the author of this new bombshell") + 2.0, "a mathematician working at the ai company", "and on the 20th of november", "he posted a very brief", "inside that note"))
    add("i believe i have working with claude", X_quotes, chapter=3, who="Levent Alpöge", role="in his note “remark”, 20 November 2026",
        source="The claim, in the author's words", quotes=[["I believe I have, working with Claude,", "discovered a proof of the", "Riemann hypothesis."]],
        at=A("i believe i have working with claude", S("discovered a proof of the riemann hypothesis", end=True)))
    add("he then went on to write", X_quotes, chapter=3, who="Levent Alpöge", role="in his note “remark”, 20 November 2026",
        source="Near the end of the project", lead="Near the end, the AI moved faster than he could follow.",
        quotes=[["Claude far outpaced me near the finish line.", "No, Claude flew, and danced, and sparkled", "near that finish line."]],
        at=A("claude far outpaced me", S("sparkled near that finish line", end=True)))
    add("now we absolutely have to keep two numbers", X_numbers,
        at=A("the first number is lines of code", "is code for a proof checker called lean", "the code has 175187 files", "about 17.4 million lines",
             "it proves 818755", "it has absolutely zero comments", "and the main file is just 12 lines"))
    add("the claimed proof says it proves five theorems", X_five,
        at=A("the first is the riemann hypothesis", "which is the public library", "the other four say the same thing",
             "like say all the primes whose last digit is seven", "the result is heavily machine checked"))
    add("but then there is the second number", X_pages, at=A("pages the author says", "ran past 250000 pages", "he kept that colossal printout"))
    # ---- chapter 4, inside the repository
    add("so lets take a look inside the repository", X_chapter, num=4, sub="175,187 files, counted and searched", clip="cards", start=14.0)
    add("every number here was counted", X_tour, chapter=4, clip="repo-map",
        caps=[("How the numbers were found", "Counted from the files", "or taken from the notes of the people who check them"),
              ("The download", "A compressed archive of 239 MB", ""),
              ("Unpacked", "About 1 GB of plain text", "in 175,187 files. Each dot is one file, and each ring is a folder.")],
        at=A("every number here was counted", "the proof arrives as a compressed archive", "once unpacked"))
    add("theyre sorted into seven distinct libraries", X_tour, chapter=4, clip="repo-libraries",
        caps=[("The files are sorted", "Seven libraries", ""), ("The largest library", "Development", "141,928 files and 12.2 million lines"),
              ("The smallest library", "Lemmata", "167 files")],
        at=A("theyre sorted into seven distinct libraries", "the largest is called development", "the smallest is called"))
    add("now the folder names heavily suggest", X_tour, chapter=4, clip="repo-theories",
        caps=[("What the folder names suggest", "Whole theories, built from scratch", "A dot stands higher, the longer the chain of files below it."),
              ("A folder of the code", "Étale cohomology", "a way to count solutions to geometric equations"),
              ("A folder of the code", "Resolution of singularities", "a method for smoothing out sharp points in mathematical shapes"),
              ("A folder of the code", "Class field theory", "the study of how number fields behave"),
              ("A folder of the code", "The theta correspondence", "a bridge that connects different types of mathematical symmetries")],
        at=A("now the folder names heavily suggest", "among them are", "theres the resolution of singularities", "it includes class field theory",
             "and finally the theta correspondence"))
    add("make no mistake", X_tour, chapter=4, clip="repo-fingerprints",
        caps=[("Seen in the code", "The fingerprints of a machine", ""), ("A fingerprint", "Zero comments", "in 17.4 million lines"),
              ("A fingerprint", "Folders named like “Misc Lemmas Q”", "names that sound generated"),
              ("A fingerprint", "One file of 17,981 lines", "the longest file of the code, shown here in white")],
        at=A("make no mistake", "it has zero comments many folders", "many folders have auto generated", "and there is one single file"))
    add("at the very top sits the main file", X_mainfile, at=A("the theorem called riemann hypothesis", "and that name points to"))
    add("the people who checked the code", X_search,
        at=A("leans word for a hole", "and it occurs zero times", "furthermore the code declares", "they also read the core statements",
             "in lean one divided by two", "and the readers manually confirmed"))
    add("compiling everything takes", X_buildcost, at=A("compiling everything takes", "with 48 processor cores", "and 503 gigabytes"))
    # ---- chapter 5, how a machine checks a proof
    add("so how exactly does a machine check a proof", X_chapter, num=5, sub="Several programs, written by different people", clip="cards", start=21.0)
    add(S("well a proof checker has a small program") + 0.6, X_kernel,
        at=A("called the kernel", "the kernel accepts a step", "but a kernel is still a program", "so the proof was run through several"))
    add("on the evening of the 20th of november", X_checklist, chapter=5, title="The results of the first day",
        sub="Reported by Andrew Sutherland of MIT on the evening of 20 November 2026.",
        items=[("All 175,187 files compiled without errors", ""), ("The five theorems depend only on the three standard axioms of Lean", ""),
               ("Lean's own kernel accepted every file", ""), ("The independent kernel nanoda accepted the whole proof", "in about 28 minutes"),
               ("The independent kernel con-leche accepted the whole proof", "in about 3 minutes"),
               ("The independent kernel lean4lean accepted every file", "")],
        at=A("first all 175187 files compiled", "second the five theorems", "third leans own kernel", "fourth the independent kernel",
             "fifth the independent kernel", "sixth the independent kernel"))
    add("now three rigorous runs", X_checklist, chapter=5, title="Three runs were still under way that evening", sub="The evening of 20 November 2026.", running=True,
        items=[("Lean's own kernel on the whole proof in one piece", ""), ("A final end-to-end run with a tool called Comparator", ""),
               ("An independent rebuild in a sealed environment", "")],
        at=A("they were leans own kernel", "a final end to end run", "and an independent rebuild"))
    add("comparator is kind of fascinating", X_comparator, at=A("the test question is written", "and the tool checks"))
    # ---- chapter 6, the shape of the argument
    add("now we come to the actual shape", X_chapter, num=6, sub="The mirror, the ceiling, the geometry and the engine", clip="cards", start=28.0)
    add(S("according to the code the heart") + 1.0, X_mirror,
        at=A("no dirichlet l function is zero", "according to the code this relies on a mirror symmetry", "according to the code if the right side",
             "the left side of the strip is empty too", "and the zeros of the strip can only sit"))
    add("next is the ceiling part", X_ceiling,
        at=A("it defines a weighted count", "at x equal to one million", "now the square root of one million", "take a ceiling of x",
             "if the difference stays below that ceiling", "because its wave would grow faster"))
    add("from there we get into the geometry", X_lattice,
        at=A("the ceiling comes from special lattices", "the size of such a lattice is a sum of pieces", "the prime pieces add up",
             "and a vital result called the slope inequality"))
    add("finally there is the engine", X_engine,
        at=A("the argument is a descendant", "stepanovs method needs a function", "and whole numbers have none", "the claimed proof replaces the derivative",
             "for a prime count that reaches up to x", "in the note it actually says"))
    add("right now this monumental result", X_status)
    # ---- chapter 7, reactions and what comes next
    add("the reactions from the mathematical community", X_chapter, num=7, sub="Checked is one thing, and understood is another", clip="cards", start=35.0)
    add("andrew sutherland of mit told scientific american", X_quotes, chapter=7, who="Andrew Sutherland",
        role="MIT, speaking to Scientific American. He reported the first checks.", source="Reactions",
        quotes=[["This is indeed an historic moment."], ["There is much work to be done to understand", "the mathematical details of the proof."]],
        at=A("this is indeed an historic moment", S("this is indeed an historic moment", end=True), "there is much work to be done",
             S("mathematical details of the proof", end=True)))
    add("similarly fields medalist terence tao", X_quotes, chapter=7, who="Terence Tao", role="UCLA, winner of the Fields Medal", source="Reactions",
        lead="Terence Tao wrote that the proof",
        quotes=[["appears to use the full power of modern", "developments on the Langlands program", "and arithmetic geometry."],
                ["I imagine the digestion process", "will take some time."]],
        at=A("appears to use the full power", S("langlands program and arithmetic geometry", end=True), "i imagine the digestion process",
             S("will take some time", end=True)))
    add("here are the voices of caution", X_big, chapter=7, lines=["The voices of caution"], kick="Next", at=[0.2])
    add(ins["C"], X_big, edit=True, chapter=7, lines=["Checked is one thing.", "Understood is another."], colors=[INK, BLUE],
        at=A("checked is one thing", "and understood is another"))
    add("and just when you thought", X_twist,
        at=A("ravi vakil of stanford announced", "and that it is all human with no ai", "the first claimed proof has machine checks", "the second has human readers"))
    add("so what happens next", X_next, at=A("well the machine checks have to finish", "and then people actually have to find out", "the million dollar prize"))
    add("lets look at the scoreboard", X_score,
        at=A("in 1859 the zeros were somewhere", "in 1896 the line", S("the strip was narrowed") - 1.7, "and on 20 november 2026", S("machine checked", after=645.0),
             "and it is still being digested"))
    add("for 167 years", X_big, chapter=7, clip="close", lines=["For 167 years the hard part\nwas finding a proof.", "Now the hard part\nmay be reading one."],
        colors=[INK, ORANGE], y0=5.6, dy=2.3, at=A("for 167 years", "now the hard part may be reading one"))
    closing = tl.length - rows[-1][0]
    rows.append((tl.length, X_credits, dict(start=closing)))

    out = []
    for i, (e0, fn, kw) in enumerate(rows):
        e1 = rows[i + 1][0] if i + 1 < len(rows) else tl.length + CREDITS
        if e1 <= e0:
            raise SystemExit(f"Scene {i} ({fn.__name__}) starts at {e0:.2f} s and the next one at {e1:.2f} s.")
        opts = {k: [E(m) - e0 for m in v] if isinstance(v, Abs) else v for k, v in kw.items()}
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
    out = str(build_dir("episode2/animated/seg") / f"s{idx:03d}.mp4"); tmp = out + ".tmp.mp4"
    # a scene file is an intermediate that the build encodes once more, so it is kept nearly free of loss
    w = FFMpegWriter(fps=FPS2, codec="libx264", extra_args=["-preset", "veryfast", "-crf", "10", "-pix_fmt", "yuv420p"])
    with w.saving(fig, tmp, DPI):
        for f in range(f1 - f0): up(f / FPS2); w.grab_frame()
    os.replace(tmp, out); plt.close(fig)
    print(f"rendered {name}, {T:.1f} s", flush=True)


def still(sched, idx, share):
    e0, e1, fn, kw, name = sched[idx]; _, _, T = frames(e0, e1)
    fig = plt.figure(figsize=(W, H), dpi=DPI); up = fn(fig, T, **kw)
    up(0.0); up(T * share)
    out = build_dir("episode2/animated/still") / f"{name}.png"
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
        print(f"narration {tl.length:.2f} s, inserts at {', '.join(f'{n} {t:.2f} s' for n, t in tl.inserts)}")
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
