"""Record the camera tours of the proof landscape that the animated Part 3 video uses.

Usage:
  python3 video/episode3_tours.py            # record every tour whose clip is missing or older than its file
  python3 video/episode3_tours.py route      # record the named tours again
  python3 video/episode3_tours.py check      # measure the recorded clips for flicker

The tour files are in docs/episode3/tours/, and the clips go to sources/episode3/tours/. The
recorder and its checks are those of episode2_tours.py, with a link folder of its own, so a
recording of Part 2 can run at the same time.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import episode2_tours as tours  # noqa: E402
from paths import ROOT, SOURCES  # noqa: E402

tours.TOURS = ROOT / "docs" / "episode3" / "tours"
tours.MIRROR = ROOT / "work" / "explorer3"
tours.CLIPS = SOURCES / "episode3" / "tours"

if __name__ == "__main__":
    tours.main()
