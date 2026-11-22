"""Assemble and mix the animated Part 2 video.

Usage:
  python3 video/episode2_build.py         # join the scenes, the narration and the inserts, then mix
  python3 video/episode2_build.py base    # only join the scenes, the narration and the inserts
  python3 video/episode2_build.py mix     # only make the music and the effects, and the finished file

The scenes come from episode2_render.py, the reaction inserts from episode2_collage.py, and the
music and the effects from sources/music/. docs/episode2/music_and_sfx.md lists the sounds. A sound
that is still missing is replaced by a sound of Part 1, and the script says which ones it replaced.

Everything is written to build/episode2/animated/. The finished file is
build/episode2/Predicting_Primes_Part_2.mp4.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from episode2_assemble import duration, run  # noqa: E402
from episode2_render import CREDITS, FPS2, frames, schedule  # noqa: E402
from episode2_timeline import INSERT_PAD  # noqa: E402
from paths import BUILD, SOURCES, build_dir, need  # noqa: E402

OUT = build_dir("episode2/animated")
SEG = OUT / "seg"
FINAL = BUILD / "episode2" / "Predicting_Primes_Part_2.mp4"
SR = 48000
FADE = 0.5
BG_HEX = "0x101418"
# The one encoding of the picture that reaches the finished file. aq-mode 3 spends more bits on dark, flat
# areas, where the eye sees bands first. Every part is encoded with these settings, so the parts are joined
# and mixed without encoding the picture again.
ENC_V = ["-c:v", "libx264", "-preset", "slow", "-crf", "16", "-x264-params", "aq-mode=3", "-pix_fmt", "yuv420p", "-r", str(FPS2)]
ENC_A = ["-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2"]

# name -> (file pattern in sources/music, peak level in dB, the sound that stands in while the file is missing)
EFFECTS = {
    "tick": ("Single_soft_muted_ti*", -15, None), "chalk": ("Soft_chalk_drawing*", -17, None),
    "whoosh": ("Low_soft_whoosh*", -12, None), "bell": ("Single_soft_glass_be*", -15, None),
    "counter": ("Rolling_number*", -17, ("tick", 0)), "chime": ("Soft_confirmation*", -16, ("tick", -2)),
    "keys": ("Quiet_mechanical*", -21, ("tick", -3)), "thud": ("Soft_low_thud*", -15, ("tick", -3)),
    "fly": ("Deep_airy_whoosh*", -14, ("whoosh", -7)), "pages": ("Paper_pages*", -17, ("whoosh", -9)),
    "shimmer": ("Gentle_shimmer*", -19, None), "hum": ("Low_warm_computer*", -26, None),
}
MUSIC = {"1": None, "2": None, "3": None, "4": "1", "5": "2", "6": "2", "7": "3"}  # track -> stand-in track
MUSIC_DB = -13.0  # level of the music bed under the narration, relative to the level of the Part 1 theme


# ----------------------------------------------------------------------------- joining
def stretches(tl, sched):
    """The runs of scenes between the inserts, as (first scene, last scene, insert that follows or None)."""
    cuts = sorted((at, name) for name, at in tl.inserts)
    out, first = [], 0
    for at, name in cuts:
        last = max(i for i, row in enumerate(sched) if row[1] <= at + 1e-6)
        if abs(sched[last][1] - at) > 1e-3:
            raise SystemExit(f"No scene ends at the insert {name} ({at:.2f} s).")
        out.append((first, last, name)); first = last + 1
    out.append((first, len(sched) - 1, None))
    return out


def base():
    tl, sched = schedule()
    faults = tl.cuts_in_speech()
    if faults:
        raise SystemExit("The edit list cuts where the narrator makes no pause, which is audible. Cut the whole sentence or keep the passage.\n" + "\n".join(faults))
    for i in range(len(sched)):
        need(SEG / f"s{i:03d}.mp4")
    narration = tl.write_narration(OUT / "narration.wav")
    parts, plan, pos = [], [], 0.0
    runs = stretches(tl, sched)
    for k, (i0, i1, insert) in enumerate(runs):
        lst = OUT / f"run{k}.txt"
        lst.write_text("".join(f"file '{SEG / f's{i:03d}.mp4'}'\n" for i in range(i0, i1 + 1)), encoding="utf-8")
        e0, e1 = sched[i0][0], sched[i1][1]
        f0, f1, length = frames(e0, e1)
        fades = []
        if k: fades.append(f"fade=t=in:st=0:d={FADE}:color={BG_HEX}")
        if insert: fades.append(f"fade=t=out:st={length - FADE:.3f}:d={FADE}:color={BG_HEX}")
        if k == len(runs) - 1: fades.append(f"fade=t=out:st={length - 1.5:.3f}:d=1.5:color={BG_HEX}")
        part = OUT / f"part{k}_scenes.mp4"
        said = max(0.0, min(e1, tl.length) - e0)  # the narration that falls into this run
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-ss", f"{e0:.4f}", "-t", f"{said:.4f}",
             "-i", str(narration), "-vf", ",".join(fades) if fades else "null", "-af", f"apad=whole_dur={length:.4f}",
             "-t", f"{length:.4f}", *ENC_V, *ENC_A, str(part)])
        d = duration(part); parts.append(part)
        plan.append(dict(kind="scenes", first=i0, last=i1, edit_start=e0, start=pos, length=d)); pos += d
        if insert:
            ins = OUT / f"part{k}_insert_{insert}.mp4"
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", need(BUILD / "episode2" / f"insert_{insert}.mp4"),
                 "-vf", f"fps={FPS2},tpad=stop_mode=clone:stop_duration={INSERT_PAD}", "-af", f"aresample={SR},apad=pad_dur={INSERT_PAD}",
                 "-shortest", *ENC_V, *ENC_A, str(ins)])
            d = duration(ins); parts.append(ins)
            plan.append(dict(kind="insert", name=insert, start=pos, length=d)); pos += d
    lst = OUT / "parts.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
    out = OUT / "base.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
         "-c:v", "copy", *ENC_A, "-movflags", "+faststart", str(out)])
    (OUT / "timeline.json").write_text(json.dumps(dict(parts=plan, total=duration(out)), indent=1), encoding="utf-8")
    print(f"base video {duration(out) / 60:.2f} min in {len(parts)} parts -> {out}")


# ----------------------------------------------------------------------------- sound
def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def save(path, x):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", str(path)],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)


def find(pattern):
    hits = sorted((SOURCES / "music").glob(pattern))
    return hits[0] if hits else None


def cues(name, at, length, kw):
    """The effects of one scene, as (effect, seconds from the start of the scene, gain in dB)."""
    ev = []
    A = lambda kind, t, gain=0.0: ev.append((kind, t, gain))
    if name == "X_chapter": A("whoosh", -0.15)
    elif name == "X_title": A("bell", 0.5, -3)
    elif name == "X_news":
        for t in at: A("tick", t)
    elif name == "R_stair": A("chalk", 0.3); A("chalk", at[0])
    elif name == "R_strip": A("chalk", at[0]); A("tick", at[1]); A("tick", at[3]); A("bell", at[5], -2)
    elif name == "X_author": A("tick", at[0]); A("pages", at[3])
    elif name == "X_quotes":
        for i in range(0, len(at), 2): A("keys", at[i])
    elif name == "X_numbers":
        for t in at[2:5]: A("counter", t)
        A("tick", at[5]); A("tick", at[6])
    elif name == "X_five": A("tick", at[0]); A("tick", at[2]); A("chime", at[4])
    elif name == "X_pages": A("pages", at[1]); A("thud", at[1] + 1.9)
    elif name == "X_tour":
        for t in at[1:]: A("fly", t - 0.2)
        if kw.get("clip") == "repo-map": A("shimmer", at[2] + 1.0)
    elif name == "X_mainfile": A("keys", 0.3); A("tick", at[0]); A("bell", at[1], -2)
    elif name == "X_search": A("counter", at[1]); A("thud", at[1] + 1.2); A("counter", at[2] + 1.4); A("thud", at[2] + 2.6); A("chime", at[5])
    elif name == "X_buildcost":
        for t in at: A("tick", t)
    elif name == "X_kernel": A("hum", at[0]); A("tick", at[2]); [A("tick", at[3] + 0.6 + i * 0.4, -3) for i in range(4)]
    elif name == "X_checklist":
        if kw.get("running"):
            A("hum", at[0])
            for t in at: A("tick", t, -2)
        else:
            for t in at: A("chime", t + 0.5)
    elif name == "X_comparator": A("tick", at[0]); A("bell", at[1] + 0.6, -3)
    elif name == "X_mirror": A("tick", at[0]); A("whoosh", at[1], -8); A("bell", at[4], -2)
    elif name == "X_ceiling": A("chalk", at[0] + 1.5); A("tick", at[1]); A("chalk", at[2]); A("chalk", at[5])
    elif name == "X_lattice": A("tick", at[0]); [A("tick", at[1] + 0.4 + i * 0.25, -4) for i in range(7)]; A("bell", at[3], -3)
    elif name == "X_engine": A("tick", at[0]); A("chalk", at[1]); A("tick", at[2]); [A("tick", at[3] + i * 0.35, -5) for i in range(8)]; A("bell", at[5], -4)
    elif name == "X_status": A("bell", 0.3, -3)
    elif name == "X_twist": A("whoosh", at[0] - 0.2, -6); A("tick", at[2]); A("tick", at[3])
    elif name == "X_next":
        for t in at: A("tick", t)
    elif name == "X_score":
        for t in at[:4]: A("tick", t)
        A("chime", at[4]); A("bell", at[5], -2)
    elif name in ("X_big", "X_finale") and at:
        A("bell", at[-1], -3)
    return ev


def mix():
    tl, sched = schedule()
    plan = json.loads(Path(need(OUT / "timeline.json")).read_text())
    total = plan["total"]; n = int(total * SR) + SR
    runs = [p for p in plan["parts"] if p["kind"] == "scenes"]; ins = [p for p in plan["parts"] if p["kind"] == "insert"]

    def final(i, t=0.0):
        """Final time of the moment t seconds into scene i."""
        r = next(r for r in runs if r["first"] <= i <= r["last"])
        return r["start"] + (sched[i][0] - r["edit_start"]) + t

    notes = []
    # ---- effects
    sounds = {}
    for kind, (pattern, peak, _) in EFFECTS.items():
        path = find(pattern)
        if path:
            x = load(path); sounds[kind] = x * (10 ** (peak / 20) / max(np.abs(x).max(), 1e-9))
    sfx = np.zeros((n, 2), np.float32); used = {}
    for i, (e0, e1, fn, kw, name) in enumerate(sched):
        for kind, t, gain in cues(fn.__name__, kw.get("at") or [], e1 - e0, kw):
            src, g = kind, gain
            if kind not in sounds:
                stand = EFFECTS[kind][2]
                if not stand:
                    used[kind] = "left out"; continue
                src, g = stand[0], gain + stand[1]; used[kind] = f"replaced by {src}"
            else:
                used.setdefault(kind, "used")
            x = sounds[src] * 10 ** (g / 20); j = int(final(i, t) * SR)
            if 0 <= j < n - len(x): sfx[j:j + len(x)] += x
    for kind in EFFECTS:
        notes.append(f"effect {kind:8s} {used.get(kind, 'has no cue')}")

    # ---- music
    tracks, level = {}, None
    for key, stand in MUSIC.items():
        path = find(f"Riemann {key}.*")
        if path is None and stand:
            path = find(f"Riemann {stand}.*"); notes.append(f"music Riemann {key} replaced by Riemann {stand}")
        elif path:
            notes.append(f"music Riemann {key} used")
        x = load(need(path if path else SOURCES / "music" / f"Riemann {key}.*"))
        rms = float(np.sqrt((x ** 2).mean()))
        level = level or rms  # the first track, the Part 1 theme, sets the level of all tracks
        tracks[key] = x * (level / max(rms, 1e-9))

    def loop(x, length, xf=4.0):
        k = int(xf * SR); out = x.copy(); fo = np.linspace(1, 0, k)[:, None]; fi = 1 - fo
        while len(out) < length:
            out = np.vstack([out[:-k], out[-k:] * fo + x[:k] * fi, x[k:]])
        return out[:length]

    chapter = {kw["num"]: final(i) for i, (_, _, fn, kw, _) in enumerate(sched) if fn.__name__ == "X_chapter"}
    close = final(len(sched) - 1)  # the last scene holds the closing lines and the credits
    a_end = ins[0]["start"] + ins[0]["length"]; c_start = ins[1]["start"]; c_end = c_start + ins[1]["length"]
    order = [(0.0, ins[0]["start"], "4"), (a_end, chapter[3], "1"), (chapter[3], chapter[4], "2"), (chapter[4], chapter[5], "5"),
             (chapter[5], chapter[6], "6"), (chapter[6], chapter[7], "7"), (chapter[7], c_start, "4"), (c_end, close, "4"), (close, total, "3")]
    music = np.zeros((n, 2), np.float32); xf = 3.0
    for a, b, key in order:
        i0 = int(max(0.0, a - xf / 2) * SR); i1 = min(n, int((b + xf / 2) * SR)); seg = loop(tracks[key], i1 - i0).copy(); k = int(xf * SR)
        seg[:k] *= np.linspace(0, 1, k)[:, None]; seg[-k:] *= np.linspace(1, 0, k)[:, None]; music[i0:i1] += seg
    env = np.full(n, 10 ** (MUSIC_DB / 20), np.float32)
    for p in ins:  # the inserts bring their own sound, so the music rests there
        env[int((p["start"] - 0.3) * SR):int((p["start"] + p["length"] - 0.2) * SR)] = 0.0
    k = int(0.8 * SR); env = np.convolve(env, np.ones(k) / k, mode="same")
    music *= env[:, None]; e = int(4 * SR); t_end = int(total * SR)
    music[t_end - e:t_end] *= np.linspace(1, 0, e)[:, None]; music[t_end:] = 0; music[:int(1.5 * SR)] *= np.linspace(0, 1, int(1.5 * SR))[:, None]
    save(OUT / "bed_music.wav", music); save(OUT / "bed_sfx.wav", sfx)
    FINAL.parent.mkdir(parents=True, exist_ok=True); tmp = OUT / "final_tmp.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", need(OUT / "base.mp4"), "-i", str(OUT / "bed_music.wav"), "-i", str(OUT / "bed_sfx.wav"),
         "-filter_complex", "[0:a]aformat=channel_layouts=stereo[n];[n][1:a][2:a]amix=inputs=3:normalize=0,alimiter=limit=0.89:level=disabled[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", *ENC_A, "-shortest", "-movflags", "+faststart", str(tmp)])
    tmp.replace(FINAL)
    for line in notes: print(line)
    print(f"finished video {duration(FINAL) / 60:.2f} min -> {FINAL}")


def main():
    step = sys.argv[1] if len(sys.argv) > 1 else "all"
    if step not in ("all", "base", "mix"):
        raise SystemExit(__doc__)
    if step in ("all", "base"): base()
    if step in ("all", "mix"): mix()


if __name__ == "__main__":
    main()
