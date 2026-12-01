"""Add the music and the sound effects to the joined Manim scenes of Part 3.

Usage:
  python3 video/episode3_mix.py          # mix the sound and write the video with it
  python3 video/episode3_mix.py cues     # print the plan of the music and every effect with its moment

The picture comes from the preview that episode3_manim.py joins from all scenes, and the narration
from the cut narration of episode3_timeline.py. The music and the effects are the files of the
series in sources/music/, found by the start of their names, as docs/episode2/music_and_sfx.md
describes. A track or an effect that is missing is replaced by the one of Part 1 that the tables
below name, so the video builds with the three tracks and the four effects of Part 1, and it uses
a new file as soon as the file is there. The script lists what it used and what it replaced.

Every moment below is a moment of the cut narration in seconds. The video takes a breath of a
few seconds without narration before some scenes, so from the first breath on the video runs
behind the narration. The function video_time of episode3_manim.py gives the moment of the video,
and the mix lays the narration, the music and every effect at that moment. During a breath the
music rises as it does in the other pauses, a soft whoosh starts the flight of the camera, and a
tick marks the moment at which the file of the coming station is lit.

The music changes with the parts of the video. The opening and the last scene carry the main
theme of the series. The stations alternate between the track of the argument and the two calmer
tracks. The track of the result enters where the two parts of the error meet at the square root
of x, and it returns for the close. The music lies 13 decibels under its own level beneath the
narrator, and it rises in the pause between the two halves and under the credits, where nobody
speaks.
"""
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from episode3_manim import sequence, spoken, video_time  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(os.environ.get("EPISODE3_OUT", ROOT / "build" / "episode3"))  # the variables name other folders while the external disk is away
PICTURE = OUT / "preview_Opening_Close.mp4"
NARRATION = OUT / "animated" / "narration.wav"
FINAL = OUT / "Predicting_Primes_Part_3.mp4"
MUSIC_DIR = Path(os.environ.get("EPISODE3_MUSIC", ROOT / "sources" / "music"))
SR = 48000
NARRATION_DB = 4.5   # brings the narration from -20.5 to about -16 LUFS, the level of Parts 1 and 2
MUSIC_DB = -13.0     # level of the music under the narrator, relative to the level of the main theme
PAUSE_DB = 7.0       # how far the music rises where nobody speaks

# effect -> (file pattern in sources/music, peak level in dB, the effect that stands in while the file is missing)
EFFECTS = {
    "tick": ("Single_soft_muted_ti*", -15, None), "chalk": ("Soft_chalk_drawing*", -17, None),
    "whoosh": ("Low_soft_whoosh*", -12, None), "bell": ("Single_soft_glass_be*", -9, None),
    "counter": ("Rolling_number*", -17, ("tick", 0)), "chime": ("Soft_confirmation*", -16, ("tick", -2)),
    "fly": ("Deep_airy_whoosh*", -14, ("whoosh", -7)), "shimmer": ("Gentle_shimmer*", -19, None),
}
TRACKS = {"1": None, "2": None, "3": None, "5": "2", "6": "2", "7": "3"}  # track -> the track that stands in for it

# first moment, last moment, track
MUSIC = [
    (0.0, 205.87, "1"),       # the opening and the plan of the six stations, the main theme
    (205.87, 297.39, "7"),    # station 1, one statement and a window
    (297.39, 457.95, "6"),    # station 2, the auxiliary field and the count of its primes
    (457.95, 550.68, "7"),    # station 3, primes in classes, and the pause before the second half
    (550.68, 750.77, "5"),    # station 4, the lattices and the chain of four conditions
    (750.77, 899.99, "7"),    # station 5, the chain of lifts and the Young diagram
    (899.99, 968.9, "2"),     # station 6, two parts of the error against each other
    (968.9, 1034.53, "3"),    # the two parts meet at the square root of x
    (1034.53, 1228.05, "1"),  # how the stations fit together, the main theme again
    (1228.05, None, "3"),     # the close and the credits
]
PAUSES = [(544.9, 550.5), (1238.4, None)]  # nobody speaks, so the music rises

# moment, effect, gain in dB
CUES = (
    # a new part of the video
    [(t - 0.15, "whoosh", -2) for t in (142.92, 205.87, 297.39, 457.95, 544.68, 750.77, 899.99, 1034.53, 1228.05)] + [(361.6, "whoosh", -6)]
    # the camera sets off over the landscape of the formal text
    + [(t, "fly", 0) for t in (107.2, 1034.9, 1229.5)]
    # the click that selects the file
    + [(110.95, "tick", 3)]
    # a result
    + [(288.4, "bell", 0), (359.0, "bell", -3), (537.4, "bell", -3), (718.0, "bell", -2), (974.1, "bell", 0), (1028.7, "bell", -2), (1235.4, "bell", -3)]
    # a curve is drawn
    + [(t, "chalk", 0) for t in (219.4, 342.7, 375.8, 439.0, 475.1, 962.0)]
    # a number runs
    + [(t, "counter", 0) for t in (52.4, 60.6, 71.6, 75.9, 85.2, 1052.9, 1083.4, 1126.4, 1145.2)]
    # the items of a list appear one by one
    + [(14.0 + 0.36 * i, "tick", -5) for i in range(9)]                      # the nine steps of the route
    + [(37.9 + 0.75 * i, "chime", -4) for i in range(6)]                     # the second model checks card after card
    + [(t, "tick", 0) for t in (148.2, 149.8, 151.4, 153.4, 154.5, 156.0)]   # the six stations
    + [(545.95 + 0.27 * i, "chime", -2) for i in range(3)]                   # three stations done
    + [(1168.8 + 0.42 * i, "tick", -2) for i in range(3)]                    # the three premises
    + [(1221.8 + 0.33 * i, "tick", -5) for i in range(6)]                    # the six parts to come
)


BREATH_CLICK = 2.7  # the second of a breath at which the file of the coming station is lit


def plan():
    """The music, the pauses and the effects at their moments of the video."""
    breaths = [(v, v + n) for _, _, a, n, v in sequence() if a is None]
    music = [(video_time(a, before=True), None if b is None else video_time(b, before=True), key) for a, b, key in MUSIC]
    pauses = [(video_time(a), None if b is None else video_time(b)) for a, b in PAUSES] + [(a + 0.3, b - 0.3) for a, b in breaths]
    cues = [(video_time(t), kind, gain) for t, kind, gain in CUES]
    for a, b in breaths:
        cues += [(a + 0.1, "fly", 0), (a + BREATH_CLICK, "tick", 3)]
    return music, sorted(pauses, key=lambda x: x[0]), sorted(cues)


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode != 0:
        raise SystemExit((r.stderr if isinstance(r.stderr, str) else r.stderr.decode(errors="replace"))[-1500:])
    return r


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], text=True).stdout.strip())


def load(path):
    raw = run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def save(path, x):
    # the beds are kept as floating-point samples, so a peak above full level reaches the limiter of the mix whole
    run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_f32le", str(path)], input=x.astype(np.float32).tobytes())


def find(pattern):
    hits = sorted(p for p in MUSIC_DIR.glob(pattern) if not p.name.startswith("._"))
    return hits[0] if hits else None


def clock(t):
    return f"{int(t // 60):2d}:{t % 60:05.2f}"


def cues():
    music, pauses, effects = plan()
    for a, b, key in music:
        print(f"music   {clock(a)} to {clock(b) if b else '  end  '}  Riemann {key}")
    for a, b in pauses:
        print(f"louder  {clock(a)} to {clock(b) if b else '  end  '}")
    for t, kind, gain in effects:
        print(f"effect  {clock(t)}  {kind:8s} {gain:+d} dB")
    print(f"{len(effects)} effects, at moments of the video")


def mix():
    for path in (PICTURE, NARRATION):
        if not path.exists():
            raise SystemExit(f"{path} is missing. Run episode3_manim.py preview Opening Close first.")
    total = duration(PICTURE); n = int(total * SR) + SR; notes = []
    MUSIC_, PAUSES_, CUES_ = plan()
    # ---- the narration, every scene at its moment of the video, with silence under the breaths
    voice = np.zeros((n, 2), np.float32); x = load(NARRATION) * 10 ** (NARRATION_DB / 20)
    for _, _, a, b, v in sequence():
        if a is not None:
            for p0, p1, d in spoken(a, b):  # the stretches of narration between the holds of the scene
                piece = x[int(p0 * SR):int(p1 * SR)]; j = int(v * SR); piece = piece[:max(0, n - j)]
                voice[j:j + len(piece)] = piece; v += p1 - p0 + d
    # ---- the effects
    sounds = {}
    for kind, (pattern, peak, _) in EFFECTS.items():
        path = find(pattern)
        if path:
            x = load(path); sounds[kind] = x * (10 ** (peak / 20) / max(float(np.abs(x).max()), 1e-9))
    sfx = np.zeros((n, 2), np.float32); used = {}
    for t, kind, gain in CUES_:
        src, g = kind, gain
        if kind not in sounds:
            stand = EFFECTS[kind][2]
            if not stand:
                used[kind] = "left out, its file is missing"; continue
            src, g = stand[0], gain + stand[1]; used[kind] = f"replaced by {src}"
        else:
            used.setdefault(kind, "used")
        x = sounds[src] * 10 ** (g / 20); j = int(t * SR)
        if 0 <= j < n - len(x):
            sfx[j:j + len(x)] += x
    notes += [f"effect {kind:8s} {used.get(kind, 'has no cue')}" for kind in EFFECTS]
    # ---- the music
    # A track that swells would rise over the narrator in its loud passages, so the loudness of every track is evened out first.
    def loud(x, sec=2.0):
        w = int(sec * SR); p = (x ** 2).mean(axis=1)
        return np.sqrt(np.convolve(np.pad(p, w, mode="edge"), np.ones(w) / w, mode="same")[w:-w] + 1e-12)

    def swing(x):
        e = loud(x)[SR * 3:-SR * 3:SR // 2]; return float(20 * np.log10(np.percentile(e, 97) / np.percentile(e, 10)))

    def even(x, share=0.75):
        """Bring the loudness of a track towards its median by the given share of the distance in dB, within 9 dB down and 6 dB up."""
        e = loud(x); ref = float(np.median(e)); g = np.clip((ref / e) ** share, 10 ** (-9 / 20), 10 ** (6 / 20))
        return (x * g[:, None]).astype(np.float32)

    tracks, level = {}, None
    for key, stand in TRACKS.items():
        path = find(f"Riemann {key}.*")
        if path is None and stand:
            path = find(f"Riemann {stand}.*"); notes.append(f"music  Riemann {key} replaced by Riemann {stand}")
        elif path:
            notes.append(f"music  Riemann {key} used")
        if path is None:
            raise SystemExit(f"sources/music has no file Riemann {key}.")
        x = load(path); before = swing(x); x = even(x); notes.append(f"music  Riemann {key} loudness over 2 s windows spans {before:.1f} dB, evened to {swing(x):.1f} dB")
        rms = float(np.sqrt((x ** 2).mean()))
        level = level or rms  # the first track, the main theme, sets the level of all tracks
        tracks[key] = x * (level / max(rms, 1e-9))

    def loop(x, length, xf=4.0):
        k = int(xf * SR); out = x.copy(); fo = np.linspace(1, 0, k)[:, None]; fi = 1 - fo
        while len(out) < length:
            out = np.vstack([out[:-k], out[-k:] * fo + x[:k] * fi, x[k:]])
        return out[:length]

    music = np.zeros((n, 2), np.float32); xf = 3.0; k = int(xf * SR)
    for a, b, key in MUSIC_:
        b = total if b is None else b
        i0 = int(max(0.0, a - xf / 2) * SR); i1 = min(n, int((b + xf / 2) * SR)); seg = loop(tracks[key], i1 - i0).copy()
        seg[:k] *= np.linspace(0, 1, k)[:, None]; seg[-k:] *= np.linspace(1, 0, k)[:, None]; music[i0:i1] += seg
    env = np.full(n, 10 ** (MUSIC_DB / 20), np.float32)
    for a, b in PAUSES_:
        env[int(a * SR):int((total if b is None else b) * SR)] = 10 ** ((MUSIC_DB + PAUSE_DB) / 20)
    w = int(1.2 * SR); env = np.convolve(np.pad(env, w, mode="edge"), np.ones(w) / w, mode="same")[w:-w]
    music *= env[:, None]; e = int(4 * SR); end = int(total * SR)
    music[end - e:end] *= np.linspace(1, 0, e)[:, None]; music[end:] = 0; music[:int(1.5 * SR)] *= np.linspace(0, 1, int(1.5 * SR))[:, None]
    beds = OUT / "animated"
    save(beds / "bed_voice.wav", voice); save(beds / "bed_music.wav", music); save(beds / "bed_sfx.wav", sfx)
    tmp = OUT / "final_tmp.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(PICTURE), "-i", str(beds / "bed_voice.wav"), "-i", str(beds / "bed_music.wav"), "-i", str(beds / "bed_sfx.wav"),
         "-filter_complex", "[1:a][2:a][3:a]amix=inputs=3:normalize=0,alimiter=limit=0.84:level=disabled[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-t", f"{total:.3f}", "-movflags", "+faststart", str(tmp)])
    tmp.replace(FINAL)
    for line in notes:
        print(line)
    lines_ = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=height", "-of", "csv=p=0", str(FINAL)], text=True).stdout.strip()
    print(f"wrote {FINAL}, {duration(FINAL) / 60:.2f} min at {lines_} lines, {len(CUES_)} effects")


if __name__ == "__main__":
    if sys.argv[1:] == ["cues"]:
        cues()
    elif not sys.argv[1:]:
        mix()
    else:
        raise SystemExit(__doc__)
