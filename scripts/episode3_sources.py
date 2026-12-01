"""Write the two NotebookLM sources of Part 3 from the master script.

Usage:
  python3 scripts/episode3_sources.py OUTDIR

The master script docs/episode3/video_script.md holds a shared head, a first half with Scenes 1
to 4, a second half with Scenes 5 to 8, and notes for the editor after them. The narration is
generated in two halves, so each half gets a source of its own, the head followed by that half.
The notes for the editor go to neither source. A source says nothing about halves, because the
first round showed that the narrator then speaks about them. Its first paragraph is written
here, and the heading of the half with the note under it is left out. The script prints the
number of words in the beats of each half.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MASTER = ROOT / "docs/episode3/video_script.md"
MARKS = ("\n# First half.", "\n# Second half.", "\n---\n\n# Pictures from the proof explorer")


# The first paragraph of each source. It replaces the paragraph of the master script that
# describes the two halves and their seam.
INTRO = {
    "a": ("This document is the plan for the narration of Scenes 1 to 4 of one explainer video, the "
          "third part of the series “Predicting Primes”. The narration opens with Scene 1, and its "
          "last words are the last sentence of Scene 4."),
    "b": ("This document is the plan for the narration of Scenes 5 to 8 of one explainer video, the "
          "third part of the series “Predicting Primes”. The narration starts with the first sentence "
          "of Scene 5, and its last words are the two closing sentences of Scene 8."),
}
SUBTITLE = {"a": "Plan for the narration of Scenes 1 to 4. Follow the scenes in order.",
            "b": "Plan for the narration of Scenes 5 to 8. Follow the scenes in order."}
# where the text of each half starts, after its heading and the note for the editor
START = {"a": "\n# Scene 1.", "b": "\n## Words that the narration of Scenes 5 to 8 uses as known"}


def halves():
    """Return the head and the two halves of the master script."""
    text = MASTER.read_text(encoding="utf-8")
    cuts = []
    for mark in MARKS:
        if text.count(mark) != 1:
            raise SystemExit(f"the master script should hold {mark.strip()!r} exactly once")
        cuts.append(text.index(mark))
    head = text[:cuts[0]].rstrip()
    if head.endswith("---"):
        head = head[:-3].rstrip()
    a, b = text[cuts[0]:cuts[1]].strip(), text[cuts[1]:cuts[2]].strip()
    for name, part, own, other in (("first", a, "1234", "5678"), ("second", b, "5678", "1234")):
        for n in own:
            if f"# Scene {n}." not in part:
                raise SystemExit(f"the {name} half lacks Scene {n}")
        for n in other:
            if f"# Scene {n}." in part:
                raise SystemExit(f"the {name} half holds Scene {n}")
    return head, a, b


def source(name):
    """The text of the source of one half, the head with its own first paragraph and then the half."""
    head, a, b = halves()
    part = a if name == "a" else b
    if START[name] not in "\n" + part:
        raise SystemExit(f"half {name} lacks the line {START[name].strip()!r}")
    part = ("\n" + part)[("\n" + part).index(START[name]):].strip()
    # The interlude between the halves is a note for the editor and ends the first half.
    part = part.split("\n# Interlude between the halves")[0].strip()
    first = "This document is the complete plan for one explainer video"
    if head.count(first) != 1:
        raise SystemExit("the head of the master script lacks its first paragraph")
    i = head.index(first)
    head = head[:i] + INTRO[name] + head[head.index("\n\n", i):]
    head = re.sub(r'(?m)^subtitle: ".*"$', f'subtitle: "{SUBTITLE[name]}"', head)
    return head + "\n\n---\n\n" + part + "\n"


def beats(part):
    """The numbered beats of a half, one string per beat."""
    out = []
    for block in re.split(r"\n# Scene ", part)[1:]:
        m = re.search(r"\nBeats:\n\n(.*?)\n\nClaims\.", block, re.S)
        if not m:
            raise SystemExit("a scene has no list of beats before its line Claims")
        out += [re.sub(r"^\d+\.\s+", "", line) for line in m.group(1).split("\n") if line.strip()]
    return out


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    head, a, b = halves()
    for name, part in (("a", a), ("b", b)):
        text = source(name)
        for word in ("first half", "second half", "two halves"):
            if word in text.lower():
                raise SystemExit(f"the source of half {name} speaks of the {word}")
        (out / f"script_{name}.md").write_text(text, encoding="utf-8")
        words = sum(len(x.split()) for x in beats(part))
        print(f"script_{name}.md, {len(beats(part))} beats, {words} words of beats")


if __name__ == "__main__":
    main()
