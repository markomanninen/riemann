#!/bin/bash
# One NotebookLM round for episode 3. The narration is generated in two halves, a for Scenes 1 to
# 4 and b for Scenes 5 to 8. The round writes the two sources from the master script, uploads
# them, generates one explainer video for each half, waits, downloads, transcribes with Whisper,
# checks each transcript against the script and joins the two videos into one preview.
#
# Usage: scripts/episode3_run.sh VERSION          for example  scripts/episode3_run.sh v1
#        scripts/episode3_run.sh VERSION finish   skip upload and generation, and continue a round
#                                                 whose ids are already in runs.json
#        HALVES=a scripts/episode3_run.sh VERSION one half alone, for a further take of it. The
#                                                 narrator's voice differs from take to take, so a
#                                                 round may need several takes of one half.
#
# Whisper runs with its default settings. With the settings that skip silence it drops words at
# the start of some sentences, and the check already ignores a phrase that it repeats at the end.
#
# Reads   docs/episode3/video_script.md and notebooklm/video_focus_a.md, video_focus_b.md
# Writes  sources/episode3/notebooklm/VERSION/   the downloads, the joined preview and a copy of
#                                                the uploaded texts
#         transcripts/episode3/VERSION/          the Whisper transcripts and the check reports
#         docs/episode3/notebooklm/runs.json     notebook, source and artifact ids of every round
set -euo pipefail
V="${1:?version name, for example v1}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
NB="7672caa9-e12e-4761-9f49-d73d14226f73"
NLM="uvx -q --from notebooklm-mcp-cli nlm"
DOC="docs/episode3"
RUNS="$DOC/notebooklm/runs.json"
OUT="sources/episode3/notebooklm/$V"
TR="transcripts/episode3/$V"
mkdir -p "$OUT" "$TR"
HALVES="${HALVES:-a b}"

# The id is read from the line that names it, because the same output also prints the notebook id.
id_of() { grep -E "(Source|Artifact) ID" | grep -Eo '[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}' | tail -1; }

# record HALF KEY VALUE writes one id of this round into runs.json.
record() { python3 - "$V" "$NB" "$RUNS" "$1" "$2" "$3" <<'PY'
import json, sys, datetime
from pathlib import Path
v, nb, runs_path, half, key, value = sys.argv[1:]
p = Path(runs_path)
runs = json.loads(p.read_text()) if p.exists() else {"notebook_id": nb, "runs": []}
run = next((r for r in runs["runs"] if r["version"] == v), None)
if run is None:
    run = {"version": v, "started": datetime.datetime.now().isoformat(timespec="minutes")}
    runs["runs"].append(run)
run.setdefault("video_" + half, {"format": "explainer"})[key] = value
p.write_text(json.dumps(runs, indent=1) + "\n")
PY
}

# recorded HALF KEY prints one id of this round from runs.json, or nothing.
recorded() { python3 - "$V" "$RUNS" "$1" "$2" <<'PY'
import json, sys
from pathlib import Path
v, runs_path, half, key = sys.argv[1:]
p = Path(runs_path)
runs = json.loads(p.read_text())["runs"] if p.exists() else []
run = next((r for r in runs if r["version"] == v), {})
print(run.get("video_" + half, {}).get(key, ""))
PY
}

state() { $NLM studio status "$NB" 2>/dev/null | python3 -c "
import json, sys
try:
    hit = [a.get('status') for a in json.load(sys.stdin) if a.get('artifact_id') == sys.argv[1]]
    print(hit[0] if hit else 'missing')
except Exception:
    print('error')
" "$1"; }

# create HALF asks for the video of one half and records its artifact id. It returns 1 when the
# request gave no id, which happens when NotebookLM refuses a second generation at the same time.
create() {
  local h="$1" sid aid
  sid=$(recorded "$h" source_id)
  aid=$($NLM video create "$NB" --format explainer --language en --focus "$(cat "$DOC/notebooklm/video_focus_$h.md")" --source-ids "$sid" --confirm 2>&1 | id_of)
  [ -n "$aid" ] || return 1
  record "$h" artifact_id "$aid"
  echo "artifact video_$h=$aid"
}

# fetch HALF waits for the video of one half and downloads it.
fetch() {
  local h="$1" aid s last=""
  aid=$(recorded "$h" artifact_id)
  [ -n "$aid" ] && [ "$aid" != "$NB" ] || { echo "the artifact id of half $h for $V is missing in runs.json"; exit 1; }
  for i in $(seq 1 90); do
    [ -s "$OUT/video_$h.mp4" ] && break
    s=$(state "$aid")
    [ "$s" != "$last" ] && echo "$(date +%H:%M:%S) video_$h=$s" && last="$s"
    if [ "$s" = "completed" ]; then
      $NLM download video "$NB" --id "$aid" -o "$OUT/video_$h.mp4" >/dev/null 2>&1 && echo "video_$h downloaded"
    fi
    [ "$s" = "failed" ] && { echo "the generation of half $h failed"; exit 1; }
    [ -s "$OUT/video_$h.mp4" ] || sleep 60
  done
  [ -s "$OUT/video_$h.mp4" ] || { echo "timeout on half $h"; exit 1; }
}

if [ "${2:-}" != "finish" ]; then
  python3 scripts/episode3_sources.py "$OUT"
  for h in $HALVES; do
    f="$DOC/notebooklm/video_focus_$h.md"
    [ "$(wc -c < "$f")" -lt 5000 ] || { echo "$f is over 5000 characters"; exit 1; }
    if grep -n -i -E "do not|don't|never|must not|forbidden" "$f"; then echo "$f has a negative instruction"; exit 1; fi
    cp "$f" "$OUT/"
  done

  $NLM login --check >/dev/null 2>&1 || $NLM login < /dev/null >/dev/null 2>&1

  for h in $HALVES; do
    sid=$($NLM source add "$NB" --text "$(cat "$OUT/script_$h.md")" --title "episode3_video_script_$h" --wait 2>&1 | id_of)
    [ -n "$sid" ] || { echo "the upload of the script of half $h returned no source id"; exit 1; }
    record "$h" source_id "$sid"
    echo "source video_$h=$sid"
  done

  first=""
  for h in $HALVES; do
    if ! create "$h"; then
      [ -n "$first" ] || { echo "the video request of half $h returned no artifact id"; exit 1; }
      echo "the request of half $h was refused while half $first runs, so it waits for half $first"
      fetch "$first"
      create "$h" || { echo "the video request of half $h returned no artifact id"; exit 1; }
    fi
    first="${first:-$h}"
  done
fi

for h in $HALVES; do
  fetch "$h"
  ffmpeg -y -loglevel error -i "$OUT/video_$h.mp4" -vn -ar 16000 -ac 1 "$TR/video_$h.wav"
  uvx -q --from mlx-whisper mlx_whisper "$TR/video_$h.wav" --model mlx-community/whisper-large-v3-turbo --language en \
    --word-timestamps True --output-format json --output-dir "$TR" --verbose False >/dev/null 2>&1
  rm -f "$TR/video_$h.wav"
  python3 scripts/episode3_check.py "$h" "$TR/video_$h.json" "$TR/video_$h.txt" | tee "$TR/video_${h}_check.txt"
done

# A preview of the joined video. The finished video gets its own pictures, so this file only
# shows how the two narrations meet at the seam.
[ -s "$OUT/video_a.mp4" ] && [ -s "$OUT/video_b.mp4" ] || { echo "round $V done, one half alone"; exit 0; }
ffmpeg -y -loglevel error -i "$OUT/video_a.mp4" -i "$OUT/video_b.mp4" \
  -filter_complex "[0:v:0]scale=1280:720,setsar=1,fps=30[v0];[1:v:0]scale=1280:720,setsar=1,fps=30[v1];[v0][0:a:0][v1][1:a:0]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" "$OUT/video_joined.mp4" && echo "joined preview written to $OUT/video_joined.mp4" \
  || echo "the joined preview could not be written"
echo "round $V done"
