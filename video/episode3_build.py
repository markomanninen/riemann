"""Join the rendered scenes of Part 3 with the cut narration into one video file.

Usage:
  python3 video/episode3_build.py

The scenes come from episode3_render.py and the narration from episode3_timeline.py. This first
build has the narration alone as its sound. Music and effects are added in a later build, as in
Part 2. The picture is encoded once here, with more bits for dark areas.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from episode3_render import CREDITS, schedule  # noqa: E402
from paths import BUILD, build_dir  # noqa: E402

OUT = build_dir("episode3/animated")
FINAL = BUILD / "episode3" / "Predicting_Primes_Part_3.mp4"


def main():
    tl, sched = schedule()
    narration = OUT / "narration.wav"
    if not narration.exists():
        tl.write_narration(narration)
    missing = [i for i in range(len(sched)) if not (OUT / "seg" / f"s{i:03d}.mp4").exists()]
    if missing:
        raise SystemExit(f"Scenes {missing} are not rendered yet. Run episode3_render.py render all first.")
    lst = OUT / "segments.txt"
    lst.write_text("".join(f"file '{OUT / 'seg' / f's{i:03d}.mp4'}'\n" for i in range(len(sched))), encoding="utf-8")
    total = tl.length + CREDITS
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(narration),
           "-filter_complex", f"[1:a]apad=whole_dur={total:.3f}[a]", "-map", "0:v", "-map", "[a]",
           "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-x264-params", "aq-mode=3", "-pix_fmt", "yuv420p", "-r", "30",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{total:.3f}", "-movflags", "+faststart", str(FINAL)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("ffmpeg failed:\n" + r.stderr[-1500:])
    print(f"wrote {FINAL}, {total / 60:.1f} minutes")


if __name__ == "__main__":
    main()
