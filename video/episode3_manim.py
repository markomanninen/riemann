"""Render the Manim scenes of Part 3 and join them with the narration.

Usage:
  python3 video/episode3_manim.py list                     # the scenes, their times and which are rendered
  python3 video/episode3_manim.py render Stations Counting # render the named scenes at 720 lines
  python3 video/episode3_manim.py render all --hd          # render every scene at 1080 lines
  python3 video/episode3_manim.py preview Stations Station1  # join the scenes from the first name to the last with their narration
  python3 video/episode3_manim.py sheet Station2 [300.5 ...] # contact sheets of a scene, at the given moments of the narration or every 4 seconds
  python3 video/episode3_manim.py footage [open ...]       # write the frames of the camera runs that the scenes lay behind their drawings

Every scene is a class in video/manim/, timed by the cut narration of episode3_timeline.py. A scene
starts at its moment of the narration and lasts until the next scene starts, so the rendered files
join without a gap. Before some scenes the video takes a breath, a short scene without narration
that looks at the map of the formal text. The table BREATHS names them, and from the first breath
on a moment of the video lies later than the same moment of the narration. The function
video_time gives the moment of the video for a moment of the narration, and the commands preview
and list and the mix of episode3_mix.py use it. A breath is rendered and shown by its own name,
such as Breath2, and its moments in the command sheet count from its own start. Manim keeps its working files in work/manim on the internal disk, because its
cleanup fails on the external disk. The layout check of the scenes prints its findings while a
scene renders, and this script repeats them at the end.

The camera runs over the landscape of the formal text are recorded by episode3_tours.py. The scenes
read them as single frames from work/footage/NAME, which the command footage writes. Run it again
after a run is recorded again, and then render the scenes that show the run.
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "work" / "manim"
OUT = Path(os.environ.get("EPISODE3_OUT", ROOT / "build" / "episode3"))  # the variable names another folder while the external disk is away
NARRATION = OUT / "animated" / "narration.wav"
# file, scene class, start and end in seconds of the cut narration
SCENES = [("part3_opening", "Opening", 0.0, 142.92), ("part3_stations", "Stations", 142.92, 205.87), ("part3_station1", "Station1", 205.87, 297.39),
          ("part3_station2", "Station2", 297.39, 361.75), ("part3_counting", "Counting", 361.75, 457.95), ("part3_station3", "Station3", 457.95, 544.68),
          ("part3_interlude", "Interlude", 544.68, 550.68), ("part3_station4", "Station4", 550.68, 654.3), ("part3_chain", "Chain", 654.3, 750.77), ("part3_station5", "Station5", 750.77, 836.6), ("part3_young", "Young", 836.6, 899.99),
          ("part3_station6", "Station6", 899.99, 957.3), ("part3_half", "Half", 957.3, 1034.53), ("part3_together", "Together", 1034.53, 1228.05), ("part3_close", "Close", 1228.05, 1253.81)]


# scene -> (file, scene class, seconds) of the breath that is shown before it, without narration
BREATHS = {"Station1": ("part3_breath", "Breath1", 6.5), "Station2": ("part3_breath", "Breath2", 6.5), "Station3": ("part3_breath", "Breath3", 6.5),
           "Station5": ("part3_breath", "Breath5", 6.5), "Station6": ("part3_breath", "Breath6", 6.5), "Together": ("part3_breath", "Breath7", 6.5)}

# name of a camera run in the scenes -> (tour clip, its first second, its last second)
FOOTAGE = {"title": ("p3_title", 0.0, 10.8), "files": ("p3_files", 0.0, 9.0), "file": ("p3_file", 0.0, 18.7), "top": ("p3_top", 0.0, 9.8), "close": ("p3_close", 0.0, 31.0),
           "b1": ("p3_b1", 0.0, 7.1), "b2": ("p3_b2", 0.0, 7.1), "b3": ("p3_b3", 0.0, 7.1), "b4": ("p3_b4", 0.0, 7.1), "b5": ("p3_b5", 0.0, 7.1), "b6": ("p3_b6", 0.0, 7.1), "b7": ("p3_b7", 0.0, 7.1)}
TOURS = ROOT / "sources" / "episode3" / "tours"


sys.path.insert(0, str(ROOT / "video" / "manim"))
from part3_holds import HOLDS, held  # noqa: E402


def spoken(a, b):
    """The stretches of narration of a scene from a to b, as (start, end) in the narration, with the length of the hold that follows each."""
    cuts = sorted(h for h in HOLDS if a - 1e-6 <= h < b - 1e-6); out = []; t = a
    for h in cuts:
        out.append((t, h, HOLDS[h])); t = h
    return out + [(t, b, 0.0)]


def sequence():
    """The clips of the video in order, as (file, scene class, start in the narration, end in the narration, start in the video).

    A breath has no narration. Its start in the narration is None, and its end holds its length in seconds.
    """
    out, at = [], 0.0
    for file, scene, a, b in SCENES:
        if scene in BREATHS:
            f, c, n = BREATHS[scene]; out.append((f, c, None, n, at)); at += n
        out.append((file, scene, a, b, at)); at += b - a + held(a, b)
    return out


def video_time(t, before=False):
    """The moment of the video at which the moment t of the cut narration is heard.

    The first moment of a scene that has a breath before it lies after the breath. With
    before=True it gives the moment at which that breath begins, which is where the scene before it ends.
    """
    shift = sum(BREATHS[scene][2] for _, scene, a, _ in SCENES if scene in BREATHS and (a < t - 1e-6 or (not before and abs(a - t) <= 1e-6)))
    return t + shift + sum(d for h, d in HOLDS.items() if h < t - 1e-6)


def footage(names):
    """Write the frames of the camera runs, at the size of the clips, as JPEG files."""
    for name, (tour, a, b) in FOOTAGE.items():
        if names and name not in names:
            continue
        out = ROOT / "work" / "footage" / name; out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("*.jpg"):
            old.unlink()
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-i", str(TOURS / f"{tour}.mp4"), "-t", f"{b - a:.3f}", "-q:v", "3", str(out / "%05d.jpg")], capture_output=True, text=True)
        n = len(list(out.glob("*.jpg")))
        print(f"{name}: {n} frames from {tour}.mp4" if r.returncode == 0 and n else f"{name}: failed\n{r.stderr[-600:]}")


def clip(file, scene, hd=False):
    return MEDIA / "videos" / file / ("1080p30" if hd else "720p30") / f"{scene}.mp4"


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return float(r.stdout.strip())


def render(names, hd):
    findings = []
    for file, scene, a, b, _ in sequence():
        if a is None:
            a, b = 0.0, b
        if scene not in names and "all" not in names and not (file == "part3_breath" and "breaths" in names):
            continue
        if not (ROOT / "video" / "manim" / f"{file}.py").exists():
            print(f"{scene}: no scene file yet"); continue
        size = ["-r", "1920,1080"] if hd else ["-r", "1280,720"]
        r = subprocess.run(["uvx", "--from", "manim", "manim", *size, "--fps", "30", "--media_dir", str(MEDIA), str(ROOT / "video" / "manim" / f"{file}.py"), scene],
                           capture_output=True, text=True, cwd=ROOT)
        log = r.stdout + r.stderr
        found = [line[line.index("LAYOUT CHECK"):].strip() for line in log.splitlines() if "LAYOUT CHECK" in line]
        if r.returncode != 0 or not clip(file, scene, hd).exists():
            print(f"{scene}: the render failed\n" + "\n".join(log.splitlines()[-25:])); continue
        d = duration(clip(file, scene, hd))
        print(f"{scene}: {d:.2f} s rendered, {b - a + held(a, b):.2f} s wanted, {len(found)} findings of the layout check")
        findings += [f"{scene}: {f}" for f in found]
    print("\n".join(findings) if findings else "the layout check found nothing")


def preview(first, last, hd):
    names = [s[1] for s in SCENES]; i, j = names.index(first), names.index(last)
    wanted = set(names[i:j + 1]) | {BREATHS[n][1] for n in names[i:j + 1] if n in BREATHS}
    parts = [c for c in sequence() if c[1] in wanted]
    missing = [c[1] for c in parts if not clip(c[0], c[1], hd).exists()]
    if missing:
        raise SystemExit(f"not rendered yet: {', '.join(missing)}")
    inputs, chain, joined = [], [], []
    said = [k for k, c in enumerate(parts) if c[2] is not None]; n = len(parts)
    pieces = {k: spoken(parts[k][2], parts[k][3]) for k in said}
    chain.append(f"[{n}:a]asplit={sum(len(p) for p in pieces.values())}" + "".join(f"[n{k}_{i}]" for k in said for i in range(len(pieces[k]))))
    for k, (file, scene, a, b, _) in enumerate(parts):
        length = b if a is None else b - a + held(a, b)
        inputs += ["-i", str(clip(file, scene, hd))]
        chain.append(f"[{k}:v]trim=0:{length:.3f},setpts=PTS-STARTPTS,fps=30[v{k}]")
        if a is None:   # a breath, which has no narration
            chain.append(f"aevalsrc=0:d={length:.3f}:s=48000:c=stereo[s{k}]")
        else:           # every stretch of narration is followed by the silence of its hold, and silence fills a scene to its end
            for i, (p0, p1, d) in enumerate(pieces[k]):
                chain.append(f"[n{k}_{i}]atrim={p0:.3f}:{p1:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={p1 - p0 + d:.3f}[p{k}_{i}]")
            chain.append("".join(f"[p{k}_{i}]" for i in range(len(pieces[k]))) + f"concat=n={len(pieces[k])}:v=0:a=1,apad=whole_dur={length:.3f}[s{k}]")
        joined.append(f"[v{k}][s{k}]")
    chain.append("".join(joined) + f"concat=n={n}:v=1:a=1[v][a]")
    out = OUT / f"preview_{first}_{last}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs, "-i", str(NARRATION), "-filter_complex", ";".join(chain),
           "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(r.stderr[-1500:])
    print(f"wrote {out}, {duration(out):.1f} s, {len(parts)} clips, {len(parts) - len(said)} of them breaths")


def sheet(name, moments, hd):
    """Write contact sheets of six frames each, every frame with its moment of the narration."""
    file, scene, a, b, _ = next(x for x in sequence() if x[1] == name)
    if a is None:  # a breath, whose moments count from its own start
        a, b = 0.0, b
    src = clip(file, scene, hd); out = ROOT / "work" / "sheets"; out.mkdir(parents=True, exist_ok=True)
    moments = moments or [a + 2 + 4 * k for k in range(int((b - a - 2) // 4) + 1)]
    for old in out.glob(f"{name}_*.png"):
        old.unlink()
    for k in range(0, len(moments), 6):
        part = moments[k:k + 6]; inputs, chain = [], []
        for i, t in enumerate(part):
            inputs += ["-ss", f"{max(0.0, min(t - a + held(a, t), b - a + held(a, b) - 0.05)):.3f}", "-i", str(src)]
            label = f"{int(t // 60)}\\:{t % 60:04.1f}"
            chain.append(f"[{i}:v]trim=end_frame=1,scale=800:450,drawtext=text='{label}':x=10:y=10:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6[f{i}]")
        chain.append("".join(f"[f{i}]" for i in range(len(part))) + f"xstack=inputs={len(part)}:layout=" + "|".join(f"{(i % 2) * 800}_{(i // 2) * 450}" for i in range(len(part))) + ":fill=black[v]"
                     if len(part) > 1 else "[f0]copy[v]")
        dst = out / f"{name}_{k // 6 + 1:02d}.png"
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(chain), "-map", "[v]", "-frames:v", "1", str(dst)], capture_output=True, text=True)
        print(dst if r.returncode == 0 else r.stderr[-800:])


def main():
    args = [a for a in sys.argv[1:] if a != "--hd"]; hd = "--hd" in sys.argv
    if not args or args[0] == "list":
        for file, scene, a, b, v in sequence():
            have = clip(file, scene, hd).exists(); code = (ROOT / "video" / "manim" / f"{file}.py").exists(); n = b if a is None else b - a + held(a, b)
            said = "a breath, no narration     " if a is None else f"narration {a:7.2f} to {b:7.2f}"
            print(f"{scene:10s} video {int(v // 60):2d}:{v % 60:05.2f} to {int((v + n) // 60):2d}:{(v + n) % 60:05.2f}  {n:6.1f} s  {said}  " + ("rendered" if have else "scene written" if code else "to do"))
    elif args[0] == "render":
        render(args[1:], hd)
    elif args[0] == "preview":
        preview(args[1], args[2] if len(args) > 2 else args[1], hd)
    elif args[0] == "sheet":
        sheet(args[1], [float(t) for t in args[2:]], hd)
    elif args[0] == "footage":
        footage(args[1:])
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
