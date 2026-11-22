"""The narration timeline of the animated Part 2 video.

The animated video keeps the narration of a NotebookLM video and replaces its pictures. The narration
is cut by an edit list, and the reaction inserts are placed at its cue lines. This module turns a
moment of the original narration into a moment of the cut narration, finds the moment at which the
narrator says a phrase, and writes the cut narration as a sound file.

Three clocks are in use:

  narration time   seconds in the NotebookLM narration as it was downloaded
  edit time        seconds in the cut narration, which is the clock of the animated scenes
  final time       seconds in the finished video, which also holds the inserts

Usage:
  python3 video/episode2_timeline.py            # print the pieces and the insert points
  python3 video/episode2_timeline.py narration  # write the cut narration to build/episode2/animated/
"""
import contextlib
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from episode2_assemble import cuts_in_speech, duration, find_span, load_drops, load_words, plan, run  # noqa: E402
from paths import ROOT, SOURCES, build_dir, need  # noqa: E402

NARRATION = SOURCES / "episode2" / "notebooklm" / "v5" / "video.mp4"
WORDS = ROOT / "transcripts" / "episode2" / "v5" / "video.json"
DROPS = ROOT / "docs" / "episode2" / "notebooklm" / "v5_video_drop.txt"
INSERT_PAD = 0.45  # silence after an insert, before the narration returns


class Timeline:
    def __init__(self, narration=NARRATION, words=WORDS, drops=DROPS, quiet=True):
        self.narration = Path(need(narration))
        self.words = load_words(need(words))
        self.total = duration(self.narration)
        with contextlib.redirect_stdout(io.StringIO() if quiet else sys.stdout):
            cut = load_drops(need(drops), self.words, self.narration) if drops else []
            self.pieces = plan("video", self.words, self.total, cut)
        self.cuts = cut
        self.spans, self.inserts, pos = [], [], 0.0
        for piece in self.pieces:
            if piece[0] == "narration":
                _, a, b, pause = piece
                self.spans.append((a, b, pos, pause))
                pos += (b - a) + pause
            else:
                self.inserts.append((piece[1], pos))
        self.length = pos

    def edit(self, t):
        """Edit time of a moment of the narration. A moment inside a cut passage maps to the cut."""
        for a, b, start, _pause in self.spans:
            if t < a:
                return start
            if t <= b:
                return start + (t - a)
        return self.length

    def say(self, phrase, after=0.0, end=False):
        """Narration time at which the narrator starts to say the phrase, or ends it with end=True."""
        words = [w for w in self.words if w[1] >= after]
        start, stop, score = find_span(words, phrase, [])
        if start is None or score < 0.8:
            raise SystemExit(f"The narration lacks the phrase {phrase!r} after {after:.1f} s (best match {score:.2f}).")
        return stop if end else start

    def final(self, t_edit, insert_lengths):
        """Final time of a moment of edit time, given the length of every insert by name."""
        return t_edit + sum(insert_lengths[name] + INSERT_PAD for name, at in self.inserts if at <= t_edit + 1e-6)

    def cuts_in_speech(self):
        """The edges of cuts at which the narration that stays is still speaking. Such a cut is audible."""
        return cuts_in_speech(self.narration, self.cuts)

    def write_narration(self, out):
        """Write the cut narration, without inserts, as 48 kHz stereo sound."""
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            parts = []
            for i, (a, b, _start, pause) in enumerate(self.spans):
                part, d = Path(tmp) / f"p{i:02d}.wav", b - a
                af = f"aresample=48000,afade=t=in:st=0:d=0.02,afade=t=out:st={max(0.0, d - 0.03):.3f}:d=0.03"
                # the piece is padded or trimmed to its exact length, so the sound keeps to the edit clock
                af += f",apad=whole_dur={d + pause:.4f},atrim=0:{d + pause:.4f}"
                run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", str(self.narration),
                     "-vn", "-af", af, "-ac", "2", str(part)])
                parts.append(part)
            lst = Path(tmp) / "list.txt"
            lst.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
            run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                 "-ar", "48000", "-ac", "2", str(out)])
        return out


def main():
    tl = Timeline(quiet=False)
    for a, b, start, pause in tl.spans:
        print(f"narration {a:7.2f} to {b:7.2f} s starts at {start:7.2f} s of edit time" + (f", then {pause} s of silence" if pause else ""))
    for name, at in tl.inserts:
        print(f"insert {name} at {at:7.2f} s of edit time")
    print(f"cut narration {tl.length:.2f} s, original {tl.total:.2f} s")
    faults = tl.cuts_in_speech()
    for line in faults: print(line)
    print(f"{len(tl.cuts)} cuts checked, {len(faults)} edges without a pause")
    if len(sys.argv) > 1 and sys.argv[1] == "narration":
        out = build_dir("episode2/animated") / "narration.wav"
        tl.write_narration(out)
        print(f"wrote {out} ({duration(out):.2f} s)")


if __name__ == "__main__":
    main()
