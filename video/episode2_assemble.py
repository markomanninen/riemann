"""Place the reaction inserts into a NotebookLM narration at its spoken cue lines.

Usage:
  python3 video/episode2_assemble.py audio NARRATION.m4a WORDS.json OUT.m4a [DROP.txt]
  python3 video/episode2_assemble.py video NARRATION.mp4 WORDS.json OUT.mp4 [DROP.txt]
  python3 video/episode2_assemble.py check NARRATION WORDS.json DROP.txt

WORDS.json is a Whisper transcript of the narration with word timestamps. The script finds each cue
line in the transcript, cuts the narration right after the cue, and puts the matching insert from
build/episode2/ there. A cue that is missing from the narration is reported and skipped.

DROP.txt is an optional edit list with one spoken phrase per line, written as the transcript has it.
Each phrase is found in the transcript and cut out of the narration, from its first word to its last.
A line of the form  FIRST WORDS ||| LAST WORDS  cuts a longer passage, from the start of the first
phrase to the end of the last one. Lines that start with # are notes. A phrase that the transcript
lacks is reported and skipped.

A cut sounds clean only when the speaker pauses on both sides of it. A cut that starts right after
a word or ends right at the next one clips the word and leaves the melody of the sentence hanging.
The check mode measures the level of the narration that stays, right before and right after every
cut, and names the edges without a pause. The audio and video modes print the same warning. Such a
passage is cut as a whole sentence instead, from pause to pause, or it stays in. Before the check,
the edges of every cut are moved into the pauses next to them, because the word times of a
transcript are off by up to a tenth of a second.
"""
import difflib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import build_dir, need  # noqa: E402

INS = build_dir("episode2")
W, H, FPS = 1280, 720, 30

CUES = {
    "audio": [
        ("here is how the news sounded", "A"),
        ("here is brian greene in his own words", "B"),
        ("here are the voices of caution", "C"),
        ("brian greene summed up the mood in three words", "D"),
    ],
    "video": [
        ("here is how the news sounded", "A"),
        ("here are the voices of caution", "C"),
    ],
}


def norm(text):
    text = text.lower().replace("here's", "here is").replace("’", "'")
    return re.sub(r"[^a-z0-9 ]+", "", text).split()


def load_words(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    words = []
    for seg in data["segments"]:
        for w in seg.get("words", []):
            for token in norm(w["word"]):
                words.append((token, float(w["start"]), float(w["end"])))
    return words


def find_cue(words, cue, after=0.0):
    """Return (cut_time, score) for the best match of the cue that starts after the given time."""
    target = norm(cue)
    n = len(target)
    best = (None, 0.0)
    tokens = [w[0] for w in words]
    for i in range(len(words) - n + 1):
        if words[i][1] < after:
            continue
        for m in (n - 1, n, n + 1):
            window = tokens[i:i + m]
            if len(window) < m or m <= 0:
                continue
            score = difflib.SequenceMatcher(None, " ".join(window), " ".join(target)).ratio()
            if score > best[1]:
                end = words[i + m - 1][2]
                nxt = words[i + m][1] if i + m < len(words) else end + 1.0
                cut = end + min(0.25, max(0.03, (nxt - end) / 2))
                best = (cut, score)
    return best


def find_span(words, phrase, used):
    """Return (start_time, end_time, score) of the best match of the phrase outside the used spans."""
    target = norm(phrase)
    n = len(target)
    tokens = [w[0] for w in words]
    best = (None, None, 0.0)
    goal = " ".join(target)
    for i in range(len(words) - n + 1):
        if any(a <= words[i][1] < b for a, b in used):
            continue
        for m in (n - 1, n, n + 1):
            if m <= 0 or i + m > len(words):
                continue
            score = difflib.SequenceMatcher(None, " ".join(tokens[i:i + m]), goal).ratio()
            if score > best[2]:
                prev_end = words[i - 1][2] if i > 0 else 0.0
                nxt = words[i + m][1] if i + m < len(words) else words[i + m - 1][2] + 0.5
                start = words[i][1] - min(0.08, max(0.0, (words[i][1] - prev_end) / 2))
                end = words[i + m - 1][2] + min(0.10, max(0.0, (nxt - words[i + m - 1][2]) / 2))
                best = (start, end, score)
    return best


def load_drops(path, words, src=None):
    """Read the edit list and return the time spans to cut, in time order.

    With the narration given as src, the edges of every cut are moved into the pauses next to them.
    """
    spans = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        phrase = line.strip()
        if not phrase or phrase.startswith("#"):
            continue
        if "|||" in phrase:
            first, last = (part.strip() for part in phrase.split("|||", 1))
            a, _, s1 = find_span(words, first, spans)
            later = [w for w in words if a is not None and w[1] >= a]
            _, b, s2 = find_span(later, last, spans) if later else (None, None, 0.0)
            score = min(s1, s2)
        else:
            a, b, score = find_span(words, phrase, spans)
        if a is None or b is None or score < 0.85:
            print(f"drop phrase missing or unclear ({score:.2f}): {phrase[:70]!r}")
            continue
        print(f"drop {int(a // 60):02d}:{a % 60:05.2f} to {int(b // 60):02d}:{b % 60:05.2f} "
              f"({b - a:.1f} s, match {score:.2f}): {phrase[:60]!r}")
        spans.append((a, b))
    spans = sorted(spans)
    return settle(src, spans, words) if src and spans else spans


QUIET_EDGE = 25.0  # dB below the speech that both edges of a silenced passage have to reach, the level of a pause in settle()


def load_mutes(path, words, src):
    """Read the mute list and return its passages of the narration, as (start, end, words, level).

    A line holds a phrase of the narration with the words to silence in square brackets, such as
    the other [four] say the same thing. The words outside the brackets only place the passage. A
    silenced passage keeps its length, so every later moment of the narration stays where it was.
    Word times of a transcript are off by up to a tenth of a second, so each edge moves to the
    quietest moment near it, between the last sound that stays and the first sound that goes.

    level is the louder of the two edges, in dB below the level of the speech. A passage works as
    sound only when the narrator is quiet at both edges. Where one word runs into the next, an
    edge would cut a sound in half, and the caller leaves such a passage audible (see QUIET_EDGE).
    """
    lv, speech = levels(src, hop=0.005); tokens = [w[0] for w in words]; out = []
    at = lambda t: float(lv[max(0, int(t / 0.005) - 1):int(t / 0.005) + 2].max())  # the loudest of three steps of 5 ms around a moment
    quietest = lambda t0, t1: (int(t0 / 0.005) + int(np.argmin(lv[int(t0 / 0.005):max(int(t0 / 0.005) + 1, int(t1 / 0.005))]))) * 0.005 + 0.0025
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip(); m = re.match(r"^(.*?)\[(.+?)\](.*)$", line)
        if not line or line.startswith("#"):
            continue
        if not m:
            raise SystemExit(f"The mute list line {line!r} marks no words with square brackets.")
        before, gone, after = (norm(part) for part in m.groups()); goal = before + gone + after
        best = max(range(len(words) - len(goal) + 1), key=lambda i: difflib.SequenceMatcher(None, " ".join(tokens[i:i + len(goal)]), " ".join(goal)).ratio())
        score = difflib.SequenceMatcher(None, " ".join(tokens[best:best + len(goal)]), " ".join(goal)).ratio()
        if score < 0.85:
            raise SystemExit(f"The narration lacks the passage {line!r} of the mute list (best match {score:.2f}).")
        # the transcript may split or join a word of the line, so the words to silence are looked up by themselves inside the passage
        first = next((k for k in range(max(0, best - 2), best + len(goal) + 3) if tokens[k:k + len(gone)] == gone), None)
        if first is None:
            raise SystemExit(f"The words {' '.join(gone)!r} of the mute list are not in the narration at the passage {line!r}.")
        last = first + len(gone) - 1
        prev_end = words[first - 1][2] if first else 0.0; next_start = words[last + 1][1] if last + 1 < len(words) else words[last][2] + 0.5
        a = quietest(max(prev_end - 0.08, words[first][1] - 0.12), words[first][1] + 0.05)
        b = quietest(words[last][2] - 0.05, min(next_start + 0.08, words[last][2] + 0.25))
        out.append((a, b, " ".join(tokens[first:last + 1]), speech - max(at(a), at(b))))
    return sorted(out)


def levels(src, hop=0.01):
    """Level of a narration in dB for every hundredth of a second, and the level of its speech.

    The speech level is the level that one tenth of the narration exceeds.
    """
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; k = int(16000 * hop); n = len(x) // k
    lv = 20 * np.log10(np.maximum(1e-6, np.sqrt((x[:n * k].reshape(n, k) ** 2).mean(axis=1))))
    return lv, float(np.percentile(lv, 90))


def mean_db(lv, t0, t1, hop=0.01):
    part = lv[max(0, int(round(t0 / hop))):max(0, int(round(t1 / hop)))]
    return 10 * float(np.log10(np.mean(10 ** (part / 10)))) if len(part) else -120.0


def settle(src, spans, words=None, quiet=25.0, least=0.12, air=0.06, reach=0.30, hop=0.01):
    """Move the edges of the cuts into the pauses of the speaker next to them.

    Word times of a transcript are off by up to a tenth of a second, so an edge placed by them can
    clip the tail of a word or keep the first sound of a word that goes. A pause is a stretch of at
    least 0.12 s in which the narration lies 25 dB below its speech. An edge inside a pause keeps
    0.06 s of air to the word that stays. An edge next to a pause moves into it when the pause lies
    on the side of the sound that stays, at most 0.3 s away, and the sound between the two is only
    a tail or an onset, 12 dB or more below the speech. An edge without such a pause is left where
    it is, and cuts_in_speech names it.
    """
    lv, speech = levels(src, hop); calm = lv <= speech - quiet; pauses = []; i = 0
    while i < len(calm):
        if calm[i]:
            j = i
            while j < len(calm) and calm[j]: j += 1
            if (j - i) * hop >= least: pauses.append((i * hop, j * hop))
            i = j
        else:
            i += 1
    faint = lambda t0, t1: mean_db(lv, t0, t1, hop) <= speech - 12

    out = []
    for a, b in spans:
        inside = [q for q in pauses if q[0] <= a <= q[1]]
        earlier = [q for q in pauses if q[1] < a <= q[1] + reach and faint(q[1], a)]   # the pause ends just before the edge
        if inside: a = min(max(a, inside[0][0] + air), inside[0][1] - 0.03)
        elif earlier: a = max(earlier[-1][0] + air, earlier[-1][1] - 0.03)
        inside = [q for q in pauses if q[0] <= b <= q[1]]
        later = [q for q in pauses if q[0] - reach <= b < q[0] and faint(b, q[0])]      # the pause starts just after the edge
        if inside: b = max(min(b, inside[0][1] - air), inside[0][0] + 0.03)
        elif later: b = min(later[0][0] + 0.03, later[0][1] - air)
        out.append((a, b))
    return out


def cut_levels(src, spans, span=0.08):
    """Level of the narration that stays, right before and right after every cut, in dB, and the level of its speech.

    Returns (speech, rows) with one row (start, end, level before the start, level after the end) per cut.
    """
    lv, speech = levels(src)
    return speech, [(a, b, mean_db(lv, a - span, a), mean_db(lv, b, b + span)) for a, b in spans]


def cuts_in_speech(src, spans, margin=20.0):
    """The edges of cuts at which the narration that stays is still speaking, as readable lines.

    The speaker pauses at a clean edge, so the sound that stays next to it lies at least 20 dB
    below the level of the speech.
    """
    speech, rows = cut_levels(src, spans)
    out = []
    for a, b, la, lb in rows:
        for name, level in (("starts right after a word, with no pause", la), ("ends right at the next word, with no pause", lb)):
            if level > speech - margin:
                out.append(f"the cut from {int(a // 60):02d}:{a % 60:05.2f} to {int(b // 60):02d}:{b % 60:05.2f} {name} "
                           f"({level:.0f} dB there, speech at {speech:.0f} dB)")
    return out


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("ffmpeg failed:\n" + " ".join(map(str, cmd)) + "\n" + r.stderr[-1500:])


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def plan(kind, words, total, drops=()):
    """Return the pieces in order, each ('narration', start, end, pause) or ('insert', name).

    The pause is the silence added after a narration piece. It is used before an insert and is zero
    where a dropped phrase was cut out, so the speech closes up there.
    """
    events, after = [], 0.0
    for cue, name in CUES[kind]:
        cut, score = find_cue(words, cue, after=after)
        if cut is None or score < 0.8:
            print(f"cue missing or unclear ({score:.2f}): {cue!r}")
            continue
        print(f"cue {name} at {int(cut // 60):02d}:{cut % 60:05.2f} (match {score:.2f}): {cue!r}")
        events.append((cut, "insert", name))
        after = cut
    events += [(a, "drop", b) for a, b in drops]
    pieces, pos = [], 0.0
    for t, kind_, value in sorted(events, key=lambda e: e[0]):
        if t < pos:
            continue
        if kind_ == "insert":
            pieces += [("narration", pos, t, 0.35), ("insert", value)]
            pos = t
        else:
            if t - pos > 0.05:
                pieces.append(("narration", pos, t, 0.0))
            pos = value
    pieces.append(("narration", pos, total, 0.0))
    return pieces


def assemble_audio(src, pieces, out):
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, piece in enumerate(pieces):
            part = Path(tmp) / f"p{i:02d}.wav"
            if piece[0] == "narration":
                _, a, b, pause = piece
                d = b - a
                af = f"aresample=48000,afade=t=in:st=0:d=0.02,afade=t=out:st={max(0.0, d - 0.03):.3f}:d=0.03"
                if pause:
                    af += f",apad=pad_dur={pause}"
                run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", str(src),
                     "-af", af, "-ac", "2", str(part)])
            else:
                run(["ffmpeg", "-y", "-loglevel", "error", "-i", need(INS / f"insert_{piece[1]}.wav"),
                     "-af", "aresample=48000,apad=pad_dur=0.45", "-ac", "2", str(part)])
            parts.append(part)
        lst = Path(tmp) / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(out)])


def assemble_video(src, pieces, out):
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=black,"
              f"setsar=1,fps={FPS}")
        for i, piece in enumerate(pieces):
            part = Path(tmp) / f"p{i:02d}.mp4"
            if piece[0] == "narration":
                _, a, b, _pause = piece
                d = b - a
                af = (f"aresample=48000,afade=t=in:st=0:d=0.02,afade=t=out:st={max(0.0, d - 0.03):.3f}:d=0.03,"
                      "volume=1.0")
                run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", str(src),
                     "-vf", vf, "-af", af, "-ac", "2",
                     "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(part)])
            else:
                part = Path(need(INS / f"insert_{piece[1]}.mp4"))
            parts.append(part)
        lst = Path(tmp) / "list.txt"
        lst.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(out)])


def main():
    if len(sys.argv) == 5 and sys.argv[1] == "check":
        src = Path(need(sys.argv[2])); spans = load_drops(need(sys.argv[4]), load_words(need(sys.argv[3])), src)
        faults = cuts_in_speech(src, spans)
        for line in faults: print(line)
        speech, rows = cut_levels(src, spans)
        for a, b, la, lb in rows:
            print(f"cut {int(a // 60):02d}:{a % 60:05.2f} to {int(b // 60):02d}:{b % 60:05.2f}  {la:5.0f} dB before, {lb:5.0f} dB after")
        print(f"{len(spans)} cuts checked, {len(faults)} edges without a pause, speech at {speech:.0f} dB")
        return
    if len(sys.argv) not in (5, 6) or sys.argv[1] not in CUES:
        raise SystemExit(__doc__)
    kind, src, words_path, out = sys.argv[1], Path(need(sys.argv[2])), need(sys.argv[3]), Path(sys.argv[4])
    out.parent.mkdir(parents=True, exist_ok=True)
    words = load_words(words_path)
    drops = load_drops(need(sys.argv[5]), words, src) if len(sys.argv) == 6 else []
    for line in cuts_in_speech(src, drops):
        print("warning,", line)
    pieces = plan(kind, words, duration(src), drops)
    (assemble_audio if kind == "audio" else assemble_video)(src, pieces, out)
    print(f"wrote {out} ({duration(out) / 60:.1f} min)")


if __name__ == "__main__":
    main()
