"""Check a Whisper transcript of one half of the Part 3 narration against the script.

Usage:
  python3 scripts/episode3_check.py HALF WORDS.json [OUT.txt]
  python3 scripts/episode3_check.py HALF --script

HALF is a for Scenes 1 to 4 or b for Scenes 5 to 8. WORDS.json is a Whisper transcript with
segments. The script prints the length, the first and the last words, what it finds at the seam
between the halves, the facts of the script that it finds or misses, how often the subject
phrases occur, every name of the program code, every claim number that the narration reads
aloud, and every sentence that states the result as settled. With OUT.txt it also writes a
timestamped transcript. With --script it tests its own patterns on the beats of the master
script. A passing check here means the wording was found. Reading the transcript against
docs/episode3/video_script.md is still needed for errors.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from episode3_sources import beats, halves  # noqa: E402

# label -> regular expression that should match somewhere in the transcript of the half
FACTS = {
    "a": {
        "closing thought of Part 2": r"hard part (may|might)( now)?( just)? be reading",
        "the reader's map": r"reader'?s map",
        "Lean": r"\blean\b",
        "175,187 files": r"175,?187",
        "836,456 declarations": r"836,?456",
        "800,344 declarations in use": r"800,?344",
        "62,905 repeated statements": r"62,?905",
        "the file Lipschitz Weight And Minimum": r"lipschitz",
        "24 November 2026": r"(24th|24|twenty fourth)( of)? november|november (24|twenty fourth)",
        "Comparator has not finished": r"comparator",
        "six stations": r"six (stations|stops)",
        "the line at one half": r"one half",
        "Dirichlet L-functions": r"l functions?",
        "ceiling on windows": r"windows?",
        "Y to the power three halves": r"three halves|one and a half|1\.5",
        "epsilon": r"epsilon|ε",
        "Landau": r"landau|landow|land ow",
        "the auxiliary field": r"auxiliary (number )?field",
        "two primes q and d": r"\bq and d\b",
        "d plus one divisible by q": r"d plus (one|1)",
        "square-root size": r"square root",
        "at least half of the candidates": r"at least half",
        "truncated prime sum": r"truncated",
        "the coin": r"\bcoins?\b",
        "independent signs": r"independent signs",
        "classes and characters": r"classes",
        "sum over a subgroup": r"subgroup",
        "m lifts": r"\blifts?\b",
        "m copies of the side of the characters": r"m copies",
        "the route is a chain of if-then steps": r"\bif then\b",
        "what the station of the auxiliary field hands on": r"hands? (on|over|off)|passes on",
    },
    "b": {
        "eleven conditions": r"(eleven|11) conditions",
        "lattice": r"lattices?",
        "slope": r"slopes?",
        "height bound": r"height",
        "m times a main term": r"main term",
        "the bridge number": r"bridge number",
        "the average over the further lattices": r"average",
        "unitary groups": r"unitary",
        "rank": r"\branks?\b",
        "theta lifts": r"theta",
        "wins multiplicity m": r"wins multiplicity",
        "top places": r"top places?",
        "weights interlace": r"interlac",
        "Young diagrams": r"young diagrams?",
        "hook product": r"\bhook",
        "allowance": r"allowance",
        "x divided by m": r"x divided by m|x over m",
        "time to take m like the square root of X": r"time to take m",
        "range for m is a premise": r"premise",
        "three premises": r"three premises",
        "four parts joined by one line": r"four parts",
        "108 declarations": r"\b108\b",
        "546 declarations": r"\b546\b",
        "3,488 declarations": r"3,?488",
        "51,775 declarations": r"51,?775",
        "the main inequality": r"main inequality",
        "about 55,000 declarations for the route": r"55,?000|fifty five thousand",
        "about 745,000 declarations for the branches": r"745,?000",
        "cuspidal characters": r"cuspidal",
        "Galois cohomology": r"galois cohomology",
        "Galois representations": r"galois representations",
        "closing sentence 1": r"first reader was a machine",
    },
}
# what the first and the last words of each half should hold, so that the halves join
EDGES = {
    "a": {"first": r"167 years|hard part", "last": r"exceed their main terms"},
    "b": {"first": r"(eleven|11) conditions", "last": r"one station at a time"},
}
# words of a greeting or a farewell that would show at the seam of the joined video
SEAM = {
    "a": ("last", r"next (part|half|video|time)|second half|part two|stay tuned|thanks? (you )?for "
                  r"(watching|joining|listening)|see you|join (us|me)|until then|to be continued"),
    "b": ("first", r"welcome|first half|last time|previous(ly)?|recap|in this (video|half|part)|"
                   r"today|let'?s (dive|pick up|continue)|we left off"),
}
# The narration is one video for the viewer, so any word about halves or about coming back is a fault.
HALVES = [r"\b(first|second|other|previous|next) half\b", r"\bwelcome back\b", r"\bwe left off\b",
          r"\bpick(ing)? up (right )?(where|in)\b"]
SUBJECTS = ["claimed proof", "the proof", "according to the reader's map", "according to the author"]
CODE = [r"according to the code", r"the code calls", r"\bthe host\b", r"\bkernels?\b", r"\bgee ay\b",
        r"\brecord\b", r"\blean code\b"]
SETTLED = [r"\b(has|have) (now )?(been )?(proved|proven|solved)\b", r"\bis (now )?(proved|proven|solved)\b",
           r"\b(proved|solved|cracked) the riemann hypothesis\b", r"\bfinally (proved|solved)\b",
           r"\bconfirmed\b", r"\bwon the (prize|million)\b", r"\bproving (that )?no zero\b"]
CLAIM_NUMBER = r"\bclaims? (number )?\d|\b(row|rows) \d+\.\d|\b\d{1,2}\.\d (to|and) \d{1,2}\.\d"


def stamp(t):
    return f"{int(t // 60):02d}:{int(t % 60):02d}"


def norm(text):
    return re.sub(r"\s+", " ", text.lower().replace("-", " ").replace("’", "'"))


def unloop(text):
    """Whisper can repeat one phrase many times over the silence at the end. Keep it once."""
    return re.sub(r"(\b.{6,80}?)(?:\s+\1){2,}\s*.{0,80}$", r"\1", text.strip())


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in FACTS:
        raise SystemExit(__doc__)
    half = sys.argv[1]
    if sys.argv[2] == "--script":
        part = halves()[1 if half == "a" else 2]
        segs = [{"text": b, "start": 0.0, "end": 0.0} for b in beats(part)]
    else:
        segs = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["segments"]
    text = unloop(" ".join(s["text"].strip() for s in segs))
    low = norm(text)
    total = segs[-1]["end"] if segs else 0
    print(f"half {half}, length {total / 60:.1f} min, {len(text.split())} words")
    print(f"first words: {text[:160]!r}")
    print(f"last words:  {text[-220:]!r}")

    print("\nthe seam")
    first, last = low[:400], low[-400:]
    for edge, chunk in (("first", first), ("last", last)):
        found = re.search(EDGES[half][edge], chunk)
        print(f"  {'found  ' if found else 'MISSING'} the {edge} words of the half as the script gives them")
    edge, pattern = SEAM[half]
    hit = re.search(pattern, first if edge == "first" else last)
    print(f"  {'FOUND ' + repr(hit.group(0)) if hit else 'none found'}, words of a greeting or a farewell at the seam")

    facts = FACTS[half]
    missing = [k for k, pat in facts.items() if not re.search(pat, low)]
    print(f"\nfacts found {len(facts) - len(missing)} of {len(facts)}")
    for k in missing:
        print(f"  MISSING {k}")

    print("\nsubject phrases")
    for p in SUBJECTS:
        print(f"  {low.count(p):3d} x {p}")

    for title, pats in (("words about halves of the video", HALVES),
                        ("names of the program code read aloud", CODE),
                        ("claim numbers read aloud", [CLAIM_NUMBER]),
                        ("sentences that state the result as settled", SETTLED)):
        print(f"\n{title}")
        count = 0
        for s in segs:
            t = s["text"].strip()
            if any(re.search(p, norm(t)) for p in pats):
                count += 1
                print(f"  [{stamp(s['start'])}] {t[:200]}")
        if not count:
            print("  none found")

    if len(sys.argv) > 3:
        out = Path(sys.argv[3])
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            buf, start = [], None
            for s in segs:
                if start is None:
                    start = s["start"]
                buf.append(s["text"].strip())
                if s["end"] - start >= 20:
                    f.write(f"[{stamp(start)}] {' '.join(buf)}\n")
                    buf, start = [], None
            if buf:
                f.write(f"[{stamp(start)}] {' '.join(buf)}\n")
        print(f"\ntranscript written to {out}")


if __name__ == "__main__":
    main()
