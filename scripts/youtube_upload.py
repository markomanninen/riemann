"""Upload a video file to YouTube with the metadata of a JSON file.

Usage:
  python3 scripts/youtube_upload.py VIDEO METADATA.json                      # upload as private
  python3 scripts/youtube_upload.py VIDEO METADATA.json --privacy unlisted   # private, unlisted or public
  python3 scripts/youtube_upload.py VIDEO METADATA.json --thumbnail IMG      # set the custom thumbnail after the upload

The JSON file holds title, description, tags, categoryId, defaultLanguage and defaultAudioLanguage,
as scripts/youtube_metadata.py reads them. The video is marked as not made for kids and as holding
no altered or synthetic content, which fits a video whose pictures of real people are unaltered
excerpts. The script prints the id and the address of the video. YouTube gives an uploaded file its
own address, so a corrected file is a new upload, and scripts/youtube_metadata.py changes the texts
of a video that is already there.
Credentials come from ~/.config/youtube-upload/token.json (the same login the other upload scripts use).
"""
import argparse, json
from pathlib import Path
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

TOKEN = Path.home() / ".config" / "youtube-upload" / "token.json"
FIELDS = ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage")

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("metadata")
ap.add_argument("--privacy", default="private", choices=("private", "unlisted", "public")); ap.add_argument("--thumbnail", metavar="IMG")
a = ap.parse_args()

meta = json.loads(Path(a.metadata).read_text())
unknown = set(meta) - set(FIELDS)
if unknown: raise SystemExit(f"Unknown fields: {sorted(unknown)}")
if not Path(a.video).is_file(): raise SystemExit(f"No file {a.video}")

creds = Credentials.from_authorized_user_file(str(TOKEN))
if creds.expired and creds.refresh_token:
    creds.refresh(Request()); TOKEN.write_text(creds.to_json())
yt = build("youtube", "v3", credentials=creds)

body = {"snippet": meta, "status": {"privacyStatus": a.privacy, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}}
req = yt.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(a.video, chunksize=8 * 1024 * 1024, resumable=True))
done = None
while done is None:
    status, done = req.next_chunk()
    if status: print(f"{int(status.progress() * 100)} % uploaded", flush=True)
vid = done["id"]
print(f"uploaded as {done['status']['privacyStatus']}: https://youtu.be/{vid}")
if a.thumbnail:
    r = yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(a.thumbnail)).execute()
    print("thumbnail set:", r["items"][0]["maxres" if "maxres" in r["items"][0] else "high"]["url"])
