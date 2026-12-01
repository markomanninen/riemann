"""The narration timeline of the animated Part 3 video.

The narration of Part 3 comes from two NotebookLM generations, Scenes 1 to 4 and Scenes 5 to 8.
This module joins the two downloads into one narration with one list of words, cuts the passages
of the edit list, leaves out the silence at the end of the first half and places the interlude at
the seam. It gives the same clocks and the same functions as episode2_timeline.py, so the scenes
are scheduled by the phrases of the narrator.

Usage:
  python3 video/episode3_timeline.py            # print the pieces and the place of the interlude
  python3 video/episode3_timeline.py narration  # write the cut narration to build/episode3/animated/
"""
import contextlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import episode2_timeline as base  # noqa: E402
from episode2_assemble import cuts_in_speech, duration, find_span, load_drops, load_words, run  # noqa: E402
from paths import ROOT, SOURCES, build_dir, need  # noqa: E402

HALVES = [(SOURCES / "episode3" / "notebooklm" / "v3" / "video_a.mp4", ROOT / "transcripts" / "episode3" / "v3" / "video_a.json"),
          (SOURCES / "episode3" / "notebooklm" / "v4b1" / "video_b.mp4", ROOT / "transcripts" / "episode3" / "v4b1" / "video_b.json")]
JOINED = SOURCES / "episode3" / "narration" / "joined.wav"
WORDS = ROOT / "transcripts" / "episode3" / "final" / "joined.json"
DROPS = ROOT / "docs" / "episode3" / "notebooklm" / "final_drop.txt"
SEAM = "exceed their main terms"   # the last words of the first half
CLOSE = "people who check that reading one station at a time"  # the last words of the second half
INTERLUDE = 6.0                    # seconds of the interlude between the halves


def join():
    """Write the two halves as one sound file and one list of words, the second shifted by the first."""
    JOINED.parent.mkdir(parents=True, exist_ok=True); WORDS.parent.mkdir(parents=True, exist_ok=True)
    first = duration(need(HALVES[0][0]))
    if not JOINED.exists():
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(HALVES[0][0]), "-i", str(need(HALVES[1][0])), "-filter_complex",
             "[0:a]aresample=48000,aformat=channel_layouts=stereo[a];[1:a]aresample=48000,aformat=channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1",
             str(JOINED)])
    segs = []
    for (_, words), shift in zip(HALVES, (0.0, first)):
        for s in json.loads(Path(need(words)).read_text(encoding="utf-8"))["segments"]:
            segs.append({"start": s["start"] + shift, "end": s["end"] + shift, "text": s["text"],
                         "words": [{"word": w["word"], "start": w["start"] + shift, "end": w["end"] + shift} for w in s.get("words", [])]})
    WORDS.write_text(json.dumps({"segments": segs, "first_half": first}), encoding="utf-8")
    return first


class Timeline(base.Timeline):
    def __init__(self, quiet=True):
        first = join()
        self.narration = JOINED
        self.words = load_words(WORDS)
        self.total = duration(JOINED)
        plan_file = build_dir("episode3/animated") / "drops.json"
        stamp = [WORDS.stat().st_mtime, DROPS.stat().st_mtime]
        kept = json.loads(plan_file.read_text()) if plan_file.exists() else {}
        if kept.get("stamp") == stamp and quiet:
            cut = [tuple(c) for c in kept["cut"]]
        else:
            with contextlib.redirect_stdout(io.StringIO() if quiet else sys.stdout):
                cut = load_drops(DROPS, self.words, self.narration)
            plan_file.write_text(json.dumps({"stamp": stamp, "cut": cut}))
        a_end = find_span([w for w in self.words if w[1] < first], SEAM, [])[1] + 0.35
        closing = [w for w in self.words if w[1] >= first]
        b_end = max(w[2] for w in closing[-400:] if w[0] == "time" and w[2] < self.total - 2.0) + 0.6
        # Whisper repeats phrases over the silence at the end, so the last real word is found by the closing words
        spans = [s for s in [find_span([w for w in closing if w[1] > self.total - 90], CLOSE, [])] if s[0] is not None]
        if spans:
            b_end = spans[0][1] + 0.6
        self.seam = (a_end, first)
        self.cuts = cut
        events = sorted([(a, b, 0.0) for a, b in cut] + [(a_end, first, INTERLUDE)])
        self.spans, self.inserts, pos, at = [], [("interlude", None)], 0.0, 0.0
        for a, b, gap in events:
            self.spans.append((at, a, pos, gap))
            pos += (a - at) + gap
            if gap:
                self.inserts = [("interlude", pos - gap)]
            at = b
        self.spans.append((at, b_end, pos, 0.0))
        self.length = pos + (b_end - at)
        self.mutes, self.audible = [], []
        self.pieces = self.spans

    def cuts_in_speech(self):
        return cuts_in_speech(self.narration, self.cuts)

    def say(self, phrase, after=0.0, end=False):
        """As in Part 2, with the answers kept in a file, because a search through the words of twenty minutes is slow."""
        cache = build_dir("episode3/animated") / "say.json"
        if not hasattr(self, "_say"):
            stamp = WORDS.stat().st_mtime
            data = json.loads(cache.read_text()) if cache.exists() else {}
            self._say = data if data.get("stamp") == stamp else {"stamp": stamp}
        key = f"{phrase}|{after:.2f}|{int(end)}"
        if key not in self._say:
            self._say[key] = super().say(phrase, after, end)
            cache.write_text(json.dumps(self._say))
        return self._say[key]


def main():
    tl = Timeline(quiet=False)
    for a, b, start, pause in tl.spans:
        print(f"narration {a:8.2f} to {b:8.2f} s starts at {start:8.2f} s of edit time" + (f", then {pause} s for the interlude" if pause else ""))
    print(f"interlude at {tl.inserts[0][1]:.2f} s of edit time")
    print(f"cut narration {tl.length:.2f} s, the two downloads {tl.total:.2f} s")
    faults = tl.cuts_in_speech()
    for line in faults: print(line)
    print(f"{len(tl.cuts)} cuts checked, {len(faults)} edges without a pause")
    if len(sys.argv) > 1 and sys.argv[1] == "narration":
        out = build_dir("episode3/animated") / "narration.wav"
        tl.write_narration(out)
        print(f"wrote {out} ({duration(out):.2f} s)")


if __name__ == "__main__":
    main()
