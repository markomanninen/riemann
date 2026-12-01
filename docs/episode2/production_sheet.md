# Production sheet for Part 2, clips and assembly (for editing, kept out of NotebookLM)

Part 2 is built from two NotebookLM narrations and four inserts of real voices. The long audio follows `episode_script.md` and the explainer video follows `video_script.md`. The inserts are defined in `inserts.json`, cut by `video/episode2_collage.py` and placed at the spoken cue lines by `video/episode2_assemble.py`.

## How the inserts are marked

Every change of clip is marked for the eye and for the ear, so a listener of the audio episode hears each change as clearly as a viewer sees it.

- An insert with several clips opens with a title card and a whoosh of 1.3 seconds.
- The news collage is a mosaic that fills the screen clip by clip. The first clip plays full screen, and the next eleven clips join it in a grid of 2 by 2, then 3 by 3, then 4 by 4. The thirteenth clip closes the collage on the full screen.
- In the mosaic the newest clip enters with a white flash, carries a red frame and its caption, and has the sound at full level. The earlier clips keep running from their own source videos, a little darker, each with a small name tag.
- In the mosaic every clip keeps its words whole. After its last word the clip drops by 15 decibels within 0.25 seconds and then fades out under the next two clips, so up to two earlier voices lie under the newest one. A soft whoosh marks every change.
- The mosaic speeds up, and the steps of speed grow towards the end. The first clip runs at normal speed, the sixth at 1.2 times, the ninth at 1.5 times and the twelfth at twice normal speed. All tiles on screen run at the speed of the newest clip, and the pitch of the voices stays as it is. The fastest clips serve the rush of the collage, so their words may be hard to follow.
- The twelve tiles fill three rows of the 4 by 4 grid, and the fourth row carries the title of the insert.
- The closing clip starts at the size of a tile in the centre of the mosaic and grows to the full screen within 0.45 seconds. It runs at normal speed. The earlier voices are silent half a second after it starts, and its picture stays for 0.6 seconds after its last word.
- In the closing collage a red band sweeps across a dark card between two clips while a short whoosh plays. The sweep lasts 0.5 seconds.
- A bell over a fading card closes the insert before the narration returns.
- Every clip carries a caption with the speaker and the title of the video, and every clip is brought to the same loudness. In the 4 by 4 grid a tile is 320 by 180 pixels, so its caption gives the speaker only.

## Source videos

All times below refer to these YouTube videos. View counts were read on 21 November 2026.

| Id | Channel | Title | Published | Views |
|---|---|---|---|---|
| eyDKuSdB9Tk | Lektor Lainz | BREAKING: Riemann solved?? | 20 Nov 2026 | 2,004 |
| 74e_cdErfvo | The Pretrained Pod | BREAKING: Claude may have just solved the Riemann hypothesis | 20 Nov 2026 | 7,991 |
| DsDSxUDuXFQ | Zeta Explained | Zeta Explained #125.5: Alpöge (with Claude) Claims Proof of Riemann Hypothesis and GRH | 20 Nov 2026 | 49,736 |
| B6mus94uce4 | Hissera | Riemann Hipotezi Çözüldü mü? , Levent Alpöge ve Claude | 20 Nov 2026 | 24,681 |
| lzXtBlLij_8 | Sitcomexe | An Anthropic mathematician says he and Claude proved the Riemann hypothesis… it's not verified yet | 20 Nov 2026 | 62 |
| MZ_LChGzBSQ | Dylan Bradley | Claude May Have Just Solved Math's Most Famous Problem... | 20 Nov 2026 | 9,427 |
| _FrHwi9ZVtg | Dr. Samuel Allen Alexander | The Riemann Hypothesis has been solved!! Anthropic's Levent Alpöge announces lean verified GRH! | 20 Nov 2026 | 90,543 |
| GXTC-G_oOtQ | World Science Festival | Has AI Solved Math's Pinnacle Problem? , World Science Festival | 20 Nov 2026 | 150,383 |
| sMZMpsHeFKc | Numberphile | The Riemann Hypothesis Falls (reaction) - Numberphile | 20 Nov 2026 | 663,814 |
| V71iiqTfRwg | Oneironaut | It Took 17,000,000 Lines to Test This Hypothesis | 20 Nov 2026 | 214 |
| xjX3jESpZqs | Wes Roth | Claude JUST solved the Riemann Hypothesis... | 21 Nov 2026 | 143,659 |
| p0dPPhzRBm4 | SciencePetr | Did AI Just Prove The Riemann Hypothesis? | 21 Nov 2026 | 42,065 |
| Y8A5L5og_mk | The Math Sorcerer | Riemann Hypothesis Solved by Claude AI? | 20 Nov 2026 | 228,404 |
| P8MJEShDaK4 | Martin Weiss | The Riemann Hypothesis Proof No One Bothered To Read | 20 Nov 2026 | 43,784 |
| j45eJqAi-tw | Dwarkesh Clips | What If AI Proves the Riemann Hypothesis and No One Understands It? – @3blue1brown | 5 Jul 2026 | 42,892 |
| PU1LMVGcyXA | Dwarkesh Clips | Will AI Prove the Riemann Hypothesis Without Understanding It? – Terence Tao | 2 Apr 2026 | 235,844 |

The two Dwarkesh clips were recorded before the announcement. Their captions carry the label “recorded earlier” and the month of publication. Full videos are in `sources/episode2/video/`, and the opening sections of the other videos are in `sources/episode2/heads/`.

## Inserts

Cut points come from Whisper word timestamps and sit just outside the first and last word. Times are positions in the full video.

### Insert A, the news collage, after the cue “Here is how the news sounded.”

Thirteen clips of one to four seconds from thirteen different videos, shown as a mosaic. Clips A1 to A12 take the next free tile in the order of the table, and clip A13 closes the collage on the full screen. The clips are 37 seconds long in their sources and run 28 seconds in the collage because of the speed. The insert runs 31 seconds with its title card and the bell.

| Cut | Source | In | Out | Speaker | Words |
|---|---|---|---|---|---|
| A1 | eyDKuSdB9Tk | 0:01.0 | 0:04.8 | Lektor Lainz | Breaking news! The Riemann hypothesis may have just been proven. |
| A2 | 74e_cdErfvo | 0:11.8 | 0:13.1 | The Pretrained Pod | This is a big one, dude. |
| A3 | DsDSxUDuXFQ | 0:02.0 | 0:03.6 | Zeta Explained | Something remarkable has occurred. |
| A4 | B6mus94uce4 | 0:07.5 | 0:10.0 | Hissera | Riemann hipotezi ispatlandı mı? (Has the Riemann hypothesis been proved?) |
| A5 | lzXtBlLij_8 | 0:00.0 | 0:02.4 | Sitcomexe | We did it! We proved Riemann! |
| A6 | MZ_LChGzBSQ | 0:11.5 | 0:15.3 | Dylan Bradley | I had to run down here. I still have my robe on. |
| A7 | _FrHwi9ZVtg | 1:39.5 | 1:42.3 | Dr. Samuel Allen Alexander | Oh my god, this is historical. |
| A8 | GXTC-G_oOtQ | 0:10.1 | 0:12.4 | Brian Greene | Perhaps one of the greatest breakthroughs of all time. |
| A9 | sMZMpsHeFKc | 1:31.5 | 1:35.8 | Tony Padilla | Do you want to know what my reaction was? Yeah. FFS. |
| A10 | V71iiqTfRwg | 0:07.5 | 0:10.8 | Oneironaut | Four pages, 17 million lines. (sung) |
| A11 | xjX3jESpZqs | 0:21.1 | 0:23.7 | Wes Roth | This can't be real. This has to be fake. |
| A12 | p0dPPhzRBm4 | 5:19.9 | 5:23.7 | SciencePetr | Frankly, I'm having a hard time believing that any of this is real. |
| A13 | Y8A5L5og_mk | 0:15.8 | 0:17.7 | The Math Sorcerer | It is unconfirmed. |

### Insert B, Brian Greene, after the cue “Here is Brian Greene, in his own words.” Audio episode only.

One clip of 37 seconds.

| Cut | Source | In | Out | Speaker | Words |
|---|---|---|---|---|---|
| B1 | GXTC-G_oOtQ | 1:19.0 | 1:56.1 | Brian Greene | The proof is reported to run to something like a quarter of a million pages. So it is not like any human being on planet Earth yet understands it. But my understanding is that the proof has already been run through the automated theorem checker, Lean. And the claim is that the proof has passed. And right now, as I speak, other experts with Lean across the globe, they are doing independent verifications. And who knows? Maybe they will find a problem, a bug. But all vectors seem to be pointing toward the AI proof being correct. |

### Insert C, the voices of caution, after the cue “Here are the voices of caution.”

Five longer statements of 7 to 23 seconds. The clips run 67 seconds and the insert runs 71 seconds.

| Cut | Source | In | Out | Speaker | Words |
|---|---|---|---|---|---|
| C1 | P8MJEShDaK4 | 7:55.7 and 8:30.8 | 7:59.9 and 8:34.1 | Martin Weiss | So in his own account, the proof exists, but we don't understand it. If it compiles and no person read it, is it proved? |
| C2 | p0dPPhzRBm4 | 6:06.6 | 6:21.1 | SciencePetr | I'd be 98 or 99% certain. Lean is a robust proof checker, Dr. Maynard said, but added, you have to be a little bit careful about making sure that a Lean verification is proving the thing you want it to be proving. |
| C3 | j45eJqAi-tw | 2:14.3 | 2:26.4 | Grant Sanderson, recorded earlier | And then if the nature of the progress was just like raw hustle, right? It's just this super long thing, no new theories, but it's just a long, long, long chain of reasoning. Then you would have that worry of, okay, there's this whole digestion process. |
| C4 | PU1LMVGcyXA | 5:56.6 | 6:19.2 | Terence Tao, recorded earlier | Once you actually have one proof, we actually have a lot of tools now to deconstruct it and interpret it. It's a very nascent area of science or mathematics. But I'm not as worried about, you know, so some people are concerned, what if the Riemann hypothesis is proved with a completely incomprehensible proof? I think once you have the artifact of a proof, we can do a lot of analysis on it. |
| C5 | sMZMpsHeFKc | 10:06.1 | 10:16.0 | Tony Padilla | Now we're entering a new age. What are going to be the things that we need to dream about? Is it even going to be us that are dreaming about them? Or is it just the AI that dreams about them? |

The words decide where a cut starts and ends, and the source can change shot a few frames inside a cut. Two cuts therefore show the picture of a part of their range only, set by `picture` in `inserts.json`. C2 shows the page of the New York Times from its first frame to its last, without the frames of the speaker before and after it, and its caption strip is darker so that the page stays behind the caption (`strip`). C5 holds its last frame of Tony Padilla over the three frames of the next shot.

### Insert D, the closing sting, after the cue “Brian Greene summed up the mood in three words.” Audio episode only.

One clip of 3 seconds.

| Cut | Source | In | Out | Speaker | Words |
|---|---|---|---|---|---|
| D1 | GXTC-G_oOtQ | 2:50.8 | 2:53.8 | Brian Greene | Exciting and terrifying. |

## Notes for the edit

- The same video may appear in the news collage and in the closing collage, and it does so with different passages. Numberphile and SciencePetr are in both.
- The Numberphile picture is 640 by 360 and is scaled up, because YouTube refused the larger formats on the day of the download. The opening sections of the further videos have the same size.
- Cut A4 is in Turkish, and its caption gives the English meaning.
- Cut A10 is a sung line from a song about the proof.
- In cut A7 the speaker says “solved” as a plain fact, and the hosts hedge the status right after the collage.
- In cut C2 the speaker reads words of James Maynard from the New York Times, and the caption says so.
- Brian Greene says “a quarter of a million pages” in insert B. The hosts explain after the clip that this number belongs to a written-out version of the argument, which they call printable, and that the published code has about 17.4 million lines.
- The World Science Festival clips keep the festival's own logo visible in the corner.

## Assembly

1. Put the source videos into `sources/episode2/video/` and the opening sections into `sources/episode2/heads/`, each as `<id>.mp4`.
2. Run `python3 video/episode2_collage.py` to cut and caption the inserts into `build/episode2/`. An insert with `"mosaic": true` in `inserts.json` is built as a mosaic of up to 16 tiles with one time range per clip. The header of the script lists the fields that set its speeds, the tails of the voices, the closing clip and the whoosh.
3. Run `scripts/episode2_run.sh v6` to upload the scripts, generate both narrations, download them, transcribe them with Whisper, check them and place the inserts. The round name is free to choose.
4. Read the check reports in `transcripts/episode2/<round>/` and the transcripts next to them before using a round.
5. Read the slides of the video as pictures as well, because the transcript only covers the narration. `video/episode2_slide_fix.py` replaces a wrong slide.
6. Put passages to cut into an edit list and pass it to `video/episode2_assemble.py` as its last argument. The lists of each round are in `docs/episode2/notebooklm/`.

## The animated video

The animated video keeps the narration of the NotebookLM video and replaces every picture. Its scenes use the theme of Part 1, and eight of them show camera tours over the landscape of the published code.

1. Record the tours with `python3 video/episode2_tours.py`. The tour files are in `docs/episode2/tours/`, and the proof explorer of the `riemann-hypothesis` repository draws them. Its file `ANIMATIONS.md` describes the tour format. The script measures every recorded clip for flicker, and `python3 video/episode2_tours.py check` repeats the measurement.
2. Print the schedule with `python3 video/episode2_render.py list`. A scene starts at a phrase of the narration, and the parts of its picture appear at further phrases. `video/episode2_timeline.py` finds the phrases in the Whisper transcript and applies the edit list, so the pictures follow the narrator after a cut as well.
3. Check the cuts of the edit list with `python3 video/episode2_timeline.py`. It names every cut at which the narrator makes no pause. The build stops on such a cut.
4. Render the scenes with `python3 video/episode2_render.py render all 6`, and look at single scenes with the `still` mode first.
5. Run `python3 video/episode2_audit.py`. It reports text outside the safe area, overlapping texts, texts that cross the border of a card and near-empty frames. In a scene with a tour clip it also reports a text whose colour stands out too little from the picture behind it.
6. Build the video with `python3 video/episode2_build.py`. The script joins the scenes with the narration, places the two inserts at their cue lines and mixes the music and the effects.
7. Read the on-screen texts next to the narration before using a build. The narration has one known fault that the pictures correct. It says that four of the five theorems are about Dirichlet L-functions, and the main file shows one more theorem about the zeta function and three about Dirichlet L-functions. The word “four” stays audible, because it runs into the words around it. The scene of the five theorems shows the split of the main file and states it in a box with the label “Correction of the narration”. The narration has a second fault. After the number of pages it says that the author kept the text to himself and that nobody has checked it. The author's note says neither. It says that he found a massive unreadable text inappropriate to post and decided to present Lean alone. That sentence is cut whole from the narration by the edit list, and the scene of the two numbers shows a box with the label “What the note says” while the narrator speaks the sentence about the count.

These rules hold for the pictures and the sound of the animated video:

- A cut of the narration runs from one pause of the narrator to the next. A cut inside a sentence clips a word and leaves the melody of the sentence hanging, so a gloss inside a sentence stays in, or its whole sentence goes.
- A tour clip is laid over the flat background of the scenes. Only what the clip draws shows, namely the dots, the rings and the names, so a fade of the clip makes no gradient between two dark colours. An encoder turns such a gradient into visible bands.
- A scene of a few seconds, such as a chapter card, shows one still frame of the landscape.
- Text stands on the flat background, or over a part of a clip that is faint enough for the text to lead. The opening tour keeps the landscape in the right third of the frame, a chapter card moves its still picture to the right, a tour scene takes the clip away under its caption, and every clip fades out below the chapter line.
- The last scene is one shot. Behind the two closing lines the landscape grows from the right third of the frame until it fills the screen, and it fades towards the left, where the lines stand. When the narration ends the lines leave, a fifth of the landscape's brightness stays, and the credits appear over it while the camera keeps turning slowly.
- A clip behind lecture text is faint, and the text stands on a panel that lets a little of the clip through. The ride behind the search scene shows at 40 % of its brightness, the panel lets 22 % of that through, and the ride carries no folder names.
- The ride moves steadily and turns slowly. The longest chain of imports has 199 files, and a ride over all of it stands nearly still in some stretches and swings round in others. The scene shows the stretch from about the 108th to the 120th file, at half the height of the landscape, where the rider passes through a tower of files. Its tour file sets `smooth` to 6 and `ahead` to 2.5, so the rider faces along the rounded path, from two and a half hops behind to two and a half hops in front.
- A statement of the narrator that the sources do not support is corrected on the picture, in an orange-bordered box that states the fact. The box says what is true and never mentions the sound.
- A wrong sentence is cut whole through the edit list, from pause to pause, and its scene is timed again so that the texts appear while the narrator still speaks. The narration keeps no silence of several seconds, because a viewer hears it as a gap. A wrong word that cannot be cut as a whole sentence may be silenced through `docs/episode2/notebooklm/v5_video_mute.txt`, with the word in square brackets, when the narrator is quiet on both sides of it. `python3 video/episode2_timeline.py` tells for each such word whether it is silenced or stays audible. A word inside running speech stays audible, because silencing it would cut the sounds next to it, and the box alone corrects it.
- A picture next to a spoken explanation shows the mechanism that the narrator describes, and a caption names what moves. In the geometry scene the lattice grows from one point as two steps are repeated, and the cell between the two steps is filled in the colour of the shape piece when the narrator comes to the shape of a lattice. In the engine scene the touch of the curve on zero flattens while a counter runs from 2 to 8 times over, a tangent rides over one arch of the curve, the same line rocks freely through one whole number, and two chains of 10 and 20 links stand for a prime count up to 100 and up to 400.
- The picture is encoded once. The scene files are kept nearly free of loss, the build encodes each part once with more bits for dark areas, and joining and mixing copy the picture.

The music and the effects are listed in `music_and_sfx.md`. A sound that is still missing is replaced by a sound of Part 1.

## Credits lines

Reaction excerpts come from the YouTube videos listed above and are used for commentary and education. All rights remain with their makers. The narration was made with NotebookLM from an original script.
