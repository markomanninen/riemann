"""Record the camera tours of the proof landscape that the animated Part 2 video uses.

Usage:
  python3 video/episode2_tours.py            # record every tour whose clip is missing or older than its file
  python3 video/episode2_tours.py open close # record the named tours again
  python3 video/episode2_tours.py check      # measure the recorded clips for flicker

The tour files are in docs/episode2/tours/. The landscape and its recorder belong to the proof
explorer of the riemann-hypothesis repository, in verification/explorer, and ANIMATIONS.md there
describes the tour files. This script reaches the explorer through links in work/explorer/, so it
writes nothing into that repository. Set RIEMANN_EXPLORER when the explorer is somewhere else than
../riemann-hypothesis/verification/explorer. The explorer's data has to be built first, as its
README describes.

The clips go to sources/episode2/tours/<name>.mp4, at 1920 by 1080 pixels and 30 frames a second.

The recorder draws several frames between two refreshes of the browser window. The renderer has to
clear its depth buffer for every one of them, and a renderer that leaves the old depths in place
loses part of the dots in some frames, which shows as flicker. The link folder therefore holds a
copy of mountain.js with that one call added whenever the explorer's own file lacks it. After a
recording the script measures every clip for such flicker and names a clip that has it.

On a ride the explorer turns the rider towards the next file within two thirds of a hop, which
looks abrupt. Its field smooth rounds the path of a ride but leaves that turn as it is. The link
folder therefore holds a copy of tour.js in which a ride with smooth faces along its rounded path,
so a turn spreads over several hops. In that copy the field ahead of a ride step gives the number
of hops behind and in front of the rider between which the direction is measured. It is half a hop
when the field is missing, and a larger value turns the rider more slowly. The copy is used while
the explorer's own file lacks this.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import ROOT, SOURCES, need  # noqa: E402

EXPLORER = Path(os.environ.get("RIEMANN_EXPLORER", ROOT.parent / "riemann-hypothesis" / "verification" / "explorer"))
TOURS = ROOT / "docs" / "episode2" / "tours"
MIRROR = ROOT / "work" / "explorer"
CLIPS = SOURCES / "episode2" / "tours"
CRF = 10  # x264 quality of a clip. The scenes read the clips and encode them again, so the clips are kept fine.
CLEAR = "gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT)"
RIDE_POSE = "  const pose = tau => {\n"
RIDE_WAY = "const way = facing(u),"
RIDE_HEADING = ("  // With smooth on a ride the rider faces along the smoothed path, so a turn spreads over several hops.\n"
                "  // The direction is measured from `ahead` hops behind the rider to `ahead` hops in front.\n"
                "  const ahead = step.ahead === undefined ? 0.5 : step.ahead;\n"
                "  const heading = u => { const a = target(u - ahead), b = target(u + ahead); return Math.atan2(b[1] - a[1], b[0] - a[0]); };\n")


def mirror():
    """Link the explorer's page, data and recorder into work/explorer, next to our own tours folder."""
    MIRROR.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "mountain.js", "tour.js", "data", "record_tour.py"):
        link = MIRROR / name
        if link.is_symlink() or link.exists():
            link.unlink()
        link.symlink_to(Path(need(EXPLORER / name)))
    # the depth buffer is cleared only while writing to it is on, see the note at the top
    link = MIRROR / "mountain.js"; code = link.read_text(encoding="utf-8")
    if CLEAR not in code:
        print("mountain.js clears its buffers in another way than expected, so it is used as it is")
    elif not re.search(r"gl\.depthMask\(true\);\s*(gl\.clearColor\([^;]*;\s*)?" + re.escape(CLEAR), code):
        link.unlink(); link.write_text(code.replace(CLEAR, "gl.depthMask(true); " + CLEAR), encoding="utf-8")
        print("recording with a copy of mountain.js that clears the depth buffer for every frame")
    # a ride with the field smooth faces along its smoothed path, see the note at the top
    link = MIRROR / "tour.js"; code = link.read_text(encoding="utf-8")
    if "step.ahead" in code:
        pass  # the explorer's own file already turns the rider along the smoothed path and reads the field ahead
    elif code.count(RIDE_POSE) == 1 and code.count(RIDE_WAY) == 1:
        code = code.replace(RIDE_POSE, RIDE_HEADING + RIDE_POSE).replace(RIDE_WAY, "const way = reach > 0 ? heading(u) : facing(u),")
        link.unlink(); link.write_text(code, encoding="utf-8")
        print("recording with a copy of tour.js in which a smoothed ride faces along its smoothed path")
    else:
        print("tour.js computes the ride in another way than expected, so it is used as it is, and the field ahead of a ride step has no effect")
    link = MIRROR / "tours"
    if link.is_symlink() or link.exists():
        link.unlink()
    link.symlink_to(TOURS)


def flicker(clip):
    """Share of the frames that stand out from the two frames before and the two frames after.

    A camera run changes the picture evenly, so a frame lies among its neighbours. A frame that lost
    part of its dots differs from all four of them, while the four agree with each other. The
    measure is how blue each of sixteen fields of the picture is. A frame counts when one field
    departs from the middle of its four neighbours by more than a quarter of a level and by more
    than three times the range of those neighbours.
    """
    w, h = 320, 180
    raw = subprocess.run(["ffmpeg", "-loglevel", "quiet", "-i", str(clip), "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32)
    blue = (f[..., 2] - f[..., 0]).reshape(len(f), 4, h // 4, 4, w // 4).mean(axis=(2, 4)).reshape(len(f), 16)
    if len(blue) < 5:
        return 0.0
    near = np.stack([blue[:-4], blue[1:-3], blue[3:-1], blue[4:]])
    off = np.abs(blue[2:-2] - np.median(near, axis=0)); spread = near.max(axis=0) - near.min(axis=0)
    return float(((off > 0.25) & (off > 3 * spread)).any(axis=1).mean())


def main():
    args = sys.argv[1:]
    if args[:1] == ["check"]:
        for clip in sorted(CLIPS.glob("*.mp4")):
            print(f"{clip.name}: {flicker(clip) * 100:.1f} % of the frames stand out from their neighbours")
        return
    names = args
    mirror()
    CLIPS.mkdir(parents=True, exist_ok=True)
    for tour in sorted(TOURS.glob("*.json")):
        clip = CLIPS / f"{tour.stem}.mp4"
        wanted = tour.stem in names if names else not clip.exists() or clip.stat().st_mtime < tour.stat().st_mtime
        if not wanted:
            continue
        r = subprocess.run([sys.executable, "-I", str(MIRROR / "record_tour.py"), f"tours/{tour.name}", "--crf", str(CRF), "--out", str(clip)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f"The tour {tour.name} failed.\n{(r.stdout + r.stderr)[-800:]}")
        print(r.stdout.strip().splitlines()[-1])
        share = flicker(clip)
        print(f"{clip.name}: {share * 100:.1f} % of the frames stand out from their neighbours" + (", which is flicker" if share > 0.02 else ""))


if __name__ == "__main__":
    main()
