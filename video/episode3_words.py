"""Print the words of the cut narration of Part 3 between two moments, a new line at every pause.

Usage:
  python3 video/episode3_words.py 457.9 544.7

Each line starts with the moment of the cut narration at which its first word is spoken, which is
the moment that the scenes of video/manim/ use.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from episode3_timeline import Timeline  # noqa: E402


def main():
    a, b = float(sys.argv[1]), float(sys.argv[2])
    tl = Timeline()
    def edit(t):
        for start, end, pos, gap in tl.spans:
            if start <= t < end:
                return pos + (t - start)
        return None
    line, t0, last = [], None, None
    for word, start, end in [(w[0], w[1], w[2]) for w in tl.words]:
        e = edit(start)
        if e is None or e < a or e > b:
            continue
        if line and (start - last >= 0.28 or len(line) >= 14):  # the transcript has no full stops, so a pause ends a line
            print(f"{t0:7.1f}  {' '.join(line)}"); line, t0 = [], None
        if t0 is None:
            t0 = e
        line.append(word); last = end
    if line:
        print(f"{t0:7.1f}  {' '.join(line)}")


if __name__ == "__main__":
    main()
