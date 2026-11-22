# Music and sound effects for the animated Part 2 video

This sheet holds the prompts for the background music, made with Suno, and for the sound effects, made with ElevenLabs. The mix script takes every file from `sources/music/`. It uses a new file as soon as the file is there, and it uses the Part 1 sounds in its place until then, so the video builds at every stage.

## Where the files go

Put every finished file into `sources/music/` of this repository. The mix script finds a file by the start of its name, so keep the names that the services give.

- Suno names a download after the song title. Give each song the title in the table, such as `Riemann 4`.
- ElevenLabs names a download after the first twenty characters of the prompt, such as `Deep_airy_whoosh_ris_#1-1794910053908.wav`. Keep the first words of each prompt as they are written here.

Any audio format that ffmpeg reads is fine, such as WAV, MP3 or M4A.

## Music with Suno

Make every track instrumental. Turn the Instrumental switch on, put the title into the title field and the prompt into the style field. A track of two to four minutes is enough, because the mix loops a track with a crossfade when a part of the video runs longer.

The music lies under a narrator at a low level. A good take has these properties.

- The loudness stays even from start to end, with a soft start and a soft ending.
- The melody is sparse and stays in the middle and low registers, so the voice keeps the upper register.
- The track has no drum fill, no drop and no sudden stop.

Generate two or three takes of each track and keep the calmest one.

| Title | Used in | Length in the video | Style prompt |
|---|---|---|---|
| `Riemann 4` | The news at the start, and the reactions and the twist near the end | about 30 s and about 70 s | Instrumental news underscore, soft urgent pulse at 112 bpm, muted synth arpeggio, felt piano stabs, low warm strings, restrained electronic percussion, tense and curious, even loudness, cinematic documentary, D minor |
| `Riemann 5` | Inside the repository, over the flights across the landscape of the proof | about 125 s | Instrumental ambient, vast and awestruck, slow evolving analog pads, distant glassy bell tones, deep soft sub bass, gentle shimmering textures, 70 bpm with a barely felt pulse, sense of flying over an enormous city at night, even loudness, D minor |
| `Riemann 6` | How a machine checks a proof | about 75 s | Instrumental minimal electronica, precise and calm, soft clockwork ticks, plucked muted synth pattern at 100 bpm, clean sine tones, light marimba, patient and exact like a careful machine at work, even loudness, F major |
| `Riemann 7` | The shape of the argument | about 155 s | Instrumental contemplative score, thoughtful and slowly building, felt piano motif of four notes, warm cello line, soft pads, light pulse at 84 bpm, a mathematician thinking through a hard idea, rising gently and settling again, even loudness, D minor |

The recap of Part 1 uses `Riemann 1`, the main theme of Part 1, so the viewer hears where the story comes from. The announcement of the claimed proof uses `Riemann 2`, and the close and the credits use `Riemann 3`. These three files are already in `sources/music/`.

Until a new track is there, the mix uses `Riemann 1` for `Riemann 4`, `Riemann 2` for `Riemann 5` and `Riemann 6`, and `Riemann 3` for `Riemann 7`.

## Sound effects with ElevenLabs

Use the Sound Effects generator. Paste the prompt, set the length, and set the prompt influence to about 0.6. Generate a few takes and keep the softest clean one. Every effect sits under the narration, so a quiet and short sound works best.

The four effects of Part 1 stay in use. They are the whoosh for a change of part, the bell for a key result, the tick for a list item and the chalk for a drawn curve.

| Prompt | Length | Used for | File name starts with |
|---|---|---|---|
| Rolling number counter with fast soft digital ticks, like an odometer spinning up and settling, dry and close | 2 s | The counters of files, lines and theorems | `Rolling_number_count` |
| Soft confirmation chime of two gentle rising notes, clean and short, like a task marked as done | 1 s | Each result of the first day of checks | `Soft_confirmation_ch` |
| Quiet mechanical keyboard typing burst, soft keys, steady rhythm, close and dry, no voice | 3 s | The main file of twelve lines and the quoted sentences as they are written out | `Quiet_mechanical_key` |
| Deep airy whoosh rising slowly like a camera flying forward through open space, smooth, no impact | 3 s | Each flight of the camera to a new place in the landscape | `Deep_airy_whoosh_ris` |
| Gentle shimmer of many tiny glass particles appearing, sparkling softly, airy and light | 3 s | The moment when the 175,187 files appear as dots | `Gentle_shimmer_of_ma` |
| Paper pages riffling quickly like a thick stack being flipped through, dry and close | 2 s | The written-out version of more than 250,000 pages | `Paper_pages_riffling` |
| Low warm computer hum with a soft steady processing tone, calm, even, no beeps | 5 s | The kernel at work and the three runs that were still under way | `Low_warm_computer_hu` |
| Soft low thud like a rubber stamp pressed on paper, single, short, dull | 1 s | The search results of zero for the word sorry and for axioms | `Soft_low_thud_like_a` |

Until a new effect is there, the mix uses the tick of Part 1 for the counter, the chime, the typing and the thud, the whoosh of Part 1 for the camera flights and the pages, and no sound for the shimmer and the hum.

## After adding files

Run the mix again with `python3 video/episode2_build.py mix`. The script lists every sound it used and every one it replaced.
