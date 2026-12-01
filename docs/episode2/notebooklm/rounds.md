# Generation rounds for Part 2

Each round uploads the current scripts to the NotebookLM notebook “Mathematics and the Riemann Hypothesis in the Era of AI”, generates the long audio and the explainer video, and checks both against the script with a Whisper transcript. The ids of every round are in `runs.json`. The downloads, the uploaded texts and the transcripts of each round stay on the local machine in `sources/episode2/notebooklm/<round>/` and `transcripts/episode2/<round>/`.

The check has two parts. `scripts/episode2_check.py` looks for the cue lines, the facts and the status phrases in the transcript. A separate reader then compares the whole audio transcript with the script and lists every deviation. Whisper sometimes drops a few sentences, so a fact that the transcript lacks is confirmed from the audio before it counts as missing.

## Round v1, 21 November 2026

| | Audio | Video |
|---|---|---|
| Length | 47.5 min | 10.4 min |
| Cue lines found | 4 of 4 | 2 of 2 |
| Facts of the script found | 40 of 43 | 28 of 35 |

What the round got right. Both narrations followed the order of the script, said every cue line and kept the quotations of Alpöge, Sutherland, Tao and Pasten intact.

What went wrong in the audio.

- The hosts added facts from outside the script, such as other families of zeta functions, a guess about why the code skips a first inspection, and an invented explanation of theta lifts.
- The hosts stated the result as settled in about fifteen places, for example “completely machine checked” and “absolute certainty”.
- The hosts credited Claude with the chain of theta lifts, while the note credits Claude with the length of the chain.
- The printout of 250,000 pages was mixed up with the 17.4 million lines of code.
- The hosts spoke of “a stack of sources on the desk”.

What went wrong in the video.

- The narration said that Claude suggested replacing the derivative with theta lifts.
- The narration called the code “a 250,000-page proof”.
- The names of the three kernels, the 28 minutes and Mathlib were left out.

Changes for the next round. The script gained a sentence that fixes the facts to the script, a list of sentence subjects such as “the claimed proof says”, a rule that keeps pages and lines apart, a pronunciation list, exact wording for the credit to Claude, and clearer versions of the ceiling, the lattices and the engine.

## Round v2, 21 November 2026

| | Audio | Video |
|---|---|---|
| Length | 41.2 min | 9.0 min |
| Cue lines found | 4 of 4 | 2 of 2 |
| Facts of the script found | 39 of 43 | 31 of 34 |

What improved. The outside facts, the strong overclaims, the wrong credit to Claude, the mix-up of pages and lines, and the talk about sources were gone from the audio. The video named all six results of the first day and kept pages and lines apart.

What was still wrong in the audio.

- The hosts read the step numbers aloud, as in “Step 5.1”.
- The number 1,468,418 and Tao's remark on the second manuscript were left out.
- The second announcement was placed “at the exact same time” as the first, while it came a few hours later.
- Milder overclaims remained, such as “ultimate confirmation” and “astronomically low”.
- The lattices part dropped the sentence that nobody has confirmed the map, and the explanation of vanishing many times over was muddled.

What was still wrong in the video.

- The key sentence of the note was not read aloud.
- The narration said “the square root of a thousand” where the script says that the square root of one million is 1,000.
- The narration said that Claude discovered “the exact length” and added that Claude navigated the chain.
- The sentence about the two mirror-image claims came out as “unread by almost nobody”.

Changes for the next round. The parts of the argument are now named the mirror, the ceiling, the lattices and the engine, and the step numbers are gone. Every sentence of the lattices part starts with “according to the map”. The numbers of the ceiling example, the Clay rule, the second kernel's count, the titles of Vakil and Conrad and Tao's remark on the second manuscript are written as sentences of their own. The mirror-image sentences are simpler.

## Round v3, 21 November 2026

| | Audio | Video |
|---|---|---|
| Length | 38.3 min | 9.0 min |
| Length with the inserts | 40.9 min | 10.9 min |
| Cue lines found | 4 of 4 | 2 of 2 |
| Facts of the script found | 43 of 43 after listening to the two that Whisper misspelled | 34 of 34 |

What improved. Every number, date, name and quotation of the script is in the audio and is correct, including 1,468,418, the Clay rule, the titles of Vakil and Conrad and Tao's remark on the second manuscript. The step numbers are gone. The lattices part says that nobody has confirmed the map and defines the arithmetic size. The engine part defines vanishing many times over in one sentence. The video reads the key sentence of the note, gives the numbers of the ceiling example in the right order and credits Claude with the length of the chain.

What a human edit should still fix in the audio before publishing. Times refer to the narration without the inserts.

| Time | Words | Fix |
|---|---|---|
| 01:25 and 21:50 | “this entire deep dive”, “this deep dive” | The show is called “this episode” |
| 02:39 | banking encryption as “the invisible bedrock of your digital life” | Cut, the script makes no claim about encryption |
| 10:12 | “the machine had finished the formalized code, so he released it to the world” | Cut, the note gives no such reason |
| 14:12 | “That is a massive safeguard against cheating.” | Cut |
| 17:58 and 18:40 | two checkers in the same language “might share the same underlying compiler bugs”, “a completely different programming language” | Cut, the script only names Rust for nanoda |
| 18:40 | “No hidden assumptions.” | Cut |
| 24:25 | “an error of 11 is far, far below the square root of 1,000” | The square root of one million is 1,000 |
| 30:05 | “because the AI generated the formal logic so rapidly” | Cut |
| 31:13 to 31:55 | “massive paradigm shift”, “fear of obsolescence”, “everyone was skeptical” | Cut |
| 32:22 | Tao “is considered by many to be the greatest living mathematician” | Cut |
| 35:43 and 36:05 | “absolutely follows”, “It is mathematically rigorous evidence.” | The script says “strong evidence” |

What is imperfect and acceptable in the audio. The hosts add harmless pictures, such as a strict bouncer for the kernel and a zero at 0.3 with its mirror image at 0.7, and they say “part one” to “part four” for the four parts of the argument.

What is still off in the video.

- The narration reads an agenda of six sections aloud near the start.
- The mirror-image sentence says that almost no humans have “checked” the first claimed proof, where the script says that very few people have read it.
- The narration adds one question before the closing words, “What happens when machines understand the universe better than we do?”
- The Comparator sentence speaks of “the final 17.4 millionth line of code”.

State after three rounds. The third round is the closest to the script in both forms. The audio needs the light edit listed above, and the video needs a decision on the added closing question.

Changes for round v4. The reader's comparison showed that most remaining faults were filler that the hosts invented to reach the length. The audio script therefore grew from about 4,600 to about 5,200 words and now supplies its own filler.

- Every reaction, comparison and joke has a place in the script as an aside, such as “That is a small library” for the printout.
- Host B has scripted questions, such as why one checker is not enough.
- Each person has a one-line introduction, so the hosts have an accurate description to use.
- New sourced content fills the length. It covers why only code was published, how the author describes the collaboration, the remark on the timing, the people thanked in the note, the two Lean versions, the memory that the check needs, Chebyshev's device of 1850 and the view count of the Numberphile reaction.
- The ceiling example ends with “Eleven is far below one thousand”, so the phrase “square root” is said once.
- The promise of the cold open and the opening of the argument segment contain the words “this episode”.
- The prompt asks the hosts to fill the time with the beats, quotations, questions and asides of the script, and it has no target length in minutes.
- The video script sends the narration from each scene straight into the next, gives the mirror-image sentences in a simpler form and fixes the two closing sentences as the last words.

## Round v4, 21 November 2026

| | Audio | Video |
|---|---|---|
| Length | 37.2 min | 8.5 min |
| Length with the inserts | 39.8 min | 10.5 min |
| Length with the inserts after the edit list | 38.8 min | 10.1 min |
| Cue lines found | 4 of 4 | 2 of 2 |
| Facts of the script found | 50 of 50 after listening to the four that Whisper misspelled | 34 of 34 |

What improved in the audio. The words “deep dive” are gone and the hosts say “this episode”. The ceiling example is right, “the square root of 1 million is 1,000. 11 is far below 1,000.” The invented technical claims of round v3 are gone, and the hosts use the asides, the scripted questions and the one-line introductions of the script. All the new material is in, including the two quotations from the note, the remark on the timing, the Lean versions and the view count.

What improved in the video. The narration follows the script almost sentence by sentence. The mirror-image sentences, the Comparator sentence and the two closing sentences are as written, and the added closing question of round v3 is gone.

What went wrong in the video. The narrator read the scene headings aloud, as in “Scene 3. What was announced?”, and read the words of the suggested title card. The instruction to show the scene titles on screen caused this.

What went wrong in the audio. The hosts added a passage of about 45 seconds after the voices of caution, which includes the sentence “The Riemann hypothesis is solved.” They also added a few smaller remarks, such as “Six weeks to topple a 167-year-old giant” and a description of Sutherland as “deeply skeptical, almost dismissive”.

The edit lists. `video/episode2_assemble.py` now takes an edit list, a text file with the phrases to cut, and removes them from the narration by their word timestamps.

- `v4_video_drop.txt` removes the seven spoken scene headings. The result is `build/episode2/v4_video_edited.mp4`.
- `v4_audio_drop.txt` removes seven added passages, among them the 45 seconds after the voices of caution. The result is `build/episode2/v4_audio_edited.m4a`.

A Whisper transcript of both edited files confirms that the cut passages are gone and that the sentences on both sides of each cut are complete. Nobody has listened to the joins yet.

What the slides showed. A Whisper check only hears the narration, so the slides of the round v4 video were also read frame by frame, one frame every twelve seconds. One slide was wrong. Its checklist, on screen from 3:38 to 4:25, listed items that the script lacks, such as “System security audit passed” and “Performance optimization review needed”. `video/episode2_slide_fix.py` draws a corrected checklist over that span from `v4_video_slides.json`, with the six results of the first day and the three runs that were still under way. All other slides of round v4 match the script. The slides of the earlier rounds were only sampled.

What cutting cannot fix in the audio, with times in the narration without the inserts.

| Time | Words | Fix |
|---|---|---|
| 22:50 | “that same reasoning instantly solves the Riemann hypothesis” | The script says that the same reasoning gives the Riemann Hypothesis |
| 26:31 | “We know the shape piece from Chowla and Selberg. Therefore, the prime pieces must also be capped.” | The sentence needs “according to the map” |
| 29:40 | “That ceiling guarantees the right half of the critical strip is completely empty of zeros.” | The sentence needs “according to the code” |
| 34:28 | “incredibly strong evidence” | The script says “strong evidence” |
| 17:25 | The Lean versions sound like “4.3.3.1” and “4.3.6.0” in the transcript | Listen and decide |

Two beats moved or dropped. The hosts left out the sentence that the author presents the argument before mastering all of its mathematics, and they told the Clay rule last in its segment.

State after four rounds. Round v4 with its edit lists is the closest to the script in both forms. The audio has four spoken overstatements left that only a new take or a new round can change.

## New inserts and round v5, 22 November 2026

The inserts were rebuilt after feedback on round v4.

- The news collage now has thirteen takes of one to four seconds from thirteen different videos, where it had six takes of 8 to 15 seconds. It runs 44 seconds.
- The closing collage now has five whole statements of 7 to 23 seconds, where it had five fragments. It runs 71 seconds.
- Every change of clip is marked in the picture and in the sound, with a title card and a whoosh at the start, a red sweep with a short whoosh between clips and a bell at the end.
- The cuts are defined in `docs/episode2/inserts.json`.

The scripts gained a part about the published code itself, called “Inside the repository”. Its numbers were counted from the files of the proof repository or come from the notes of the people who check it. They cover the size of the archive, the seven libraries, the folder and file names, the 12-line main file, the text search for “sorry” and for axioms, the reading of the statements by hand and the cost of the build.

| | Audio | Video |
|---|---|---|
| Length | 41.2 min | 11.0 min |
| Length with the inserts | 43.8 min | 13.0 min |
| Cue lines found | 4 of 4 | 2 of 2 |
| Facts of the script found | 63 of 63 after listening to the five that Whisper misspelled | 42 of 42 |

What the video did. The narration covers the new scene with every number right, reads no scene headings aloud and ends on the two closing sentences. All 23 slides were read as pictures, and none carries words that the script lacks. The narrator said “11%” where the script says 11, left out the question of the video after announcing it, and added a few glosses, such as a sentence about the Langlands program. `v5_video_drop.txt` cuts six such passages. The result is `build/episode2/v5_video_edited.mp4`, 12.7 minutes long.

What the audio did. The new segment has every number and name right. The hosts were looser than in round v4 everywhere else. They stated as fact that the AI built whole theories, read four of the script's instructions aloud, as in “every sentence here must start with, according to the map”, and dropped most of the hedges in the part about the shape of the argument. A reader's comparison listed 36 passages to cut and about fifteen faults that cutting cannot fix.

The joined audio. Round v4 has the better discipline and round v5 has the repository segment, so `video/episode2_splice.py` joins the two. It takes the round v4 narration with its edit list, and it places the repository segment of round v5 before the part about how a machine checks a proof, with six added passages of that segment cut out by `v5_audio_repo_drop.txt`. The recipe is in `hybrid_audio.json`. The result with the inserts is `build/episode2/hybrid_audio_edited.m4a`.

## The news collage as a mosaic, 22 November 2026

The news collage was rebuilt as a mosaic after feedback on the new inserts, and further rounds of feedback added speed, fading voices and a closing clip on the full screen. Its thirteen takes and their order stay the same.

- The first take plays full screen. The next eleven takes join it in a grid of 2 by 2, then 3 by 3, then 4 by 4. Twelve tiles fill three rows of the last grid, and the fourth row carries the title.
- The newest take has the sound at full level, a red frame and a white flash on entry. The earlier takes keep running from their own source videos, a little darker.
- Every take keeps its words whole. After its last word it drops by 15 decibels within 0.25 seconds and fades out under the next two takes, and a soft whoosh marks every change.
- The takes speed up, and the steps of speed grow towards the end. The first take runs at normal speed, the sixth at 1.2 times, the ninth at 1.5 times and the twelfth at twice normal speed, with the pitch of the voices kept.
- The thirteenth take, “It is unconfirmed”, starts at the size of a tile in the centre of the mosaic, grows to the full screen within 0.45 seconds and runs at normal speed. The earlier voices are silent half a second after it starts. An earlier build let it appear alone in the fourth row first, which looked clumsy.
- The insert runs 31 seconds, where the version with sweeps ran 44 seconds.

Three faults turned up in the builds and were fixed. The first build faded every take out inside its last word, which turned “historical” into “historic” in the transcript. At a change of grid some tiles stayed empty for two or three frames, because their source video delivered its first frame late. A tail level of 12 decibels below the words made Whisper hear “the big one” for “a big one”, and at 15 decibels below it heard the words right.

How the speed was chosen. A first version rose in equal steps to a top speed of 1.4. That speed came from a test in which the sound was built at top speeds of 1.2, 1.3, 1.4 and 1.5 and transcribed each time. Eleven of the twelve English takes came out right at every speed. The take of Tony Padilla, “Do you want to know what my reaction was?”, came out right at 1.3 and 1.4 and wrong at 1.2 and 1.5, so Whisper is unsure about this take whenever it is sped up. The rise to 1.4 in equal steps was hard to notice, and the feedback was that a transcriber may miss the fastest words at the end. The final version therefore rises in growing steps to twice normal speed.

What was checked on the final build.

- A Whisper transcript of the finished insert has the words of eleven of the twelve English takes, also of the three fastest ones. The opening words of Tony Padilla came out as “I just wonder what my reaction was”. Whisper also wrote “You're welcome” over the bell at the end, where nobody speaks.
- A script read all 931 frames of the insert and found no frame with an empty tile, and it found the closing clip on the full screen in the 59 frames after its growth.
- The speed of the picture was measured for four tiles by matching two of their frames to the source video. The tiles set to 1.21, 1.53, 1.83 and 2.00 measured 1.20, 1.44, 1.84 and 2.01.
- Frames of the grid stages, of the growth of the closing clip and of the closing view were read as pictures.

Listening to the insert and watching it in motion are still open.

The joined audio and the round v5 video were assembled again with the mosaic. `build/episode2/hybrid_audio_edited.m4a` runs 44.4 minutes and `build/episode2/v5_video_edited.mp4` runs 12.4 minutes. The audio episode uses the sound of the same insert, so its listeners hear the same speed, voices and whooshes.

## The animated video, 22 November 2026

The explainer video got a second form. It keeps the narration of round v5 with its edit list and replaces every picture with scenes in the visual system of Part 1. The finished file is `build/episode2/Predicting_Primes_Part_2.mp4`, 12.7 minutes long, at 1280 by 720 pixels and 30 frames a second.

- The video has 41 scenes in seven chapters. A scene starts at a phrase of the narration, and the parts of its picture appear at further phrases, so the pictures keep to the narrator after every cut.
- Seven scenes fly over the landscape of the published code, drawn by the proof explorer of the `riemann-hypothesis` repository. Every file is a dot, every folder is a ring, and a dot stands higher, the longer the chain of files below it. The flights show the whole map, the largest and the smallest library, four folders that are named after theories, a folder with a generated name, the longest file and a ride down from the top file.
- Several scenes are computed. The recap draws the count of primes and the waves of the zeros. The ceiling scene computes the weighted count of primes of the code, `Sz`, and its main term up to one million, and gets 12,238,306 and 12,238,295, which confirms the difference of about 11 that the script names. The grid of primes marks the primes that end in 7.
- The main file is shown with its twelve lines as they are in the repository.
- The two reaction inserts are the same as in the other form of the video.
- The music and the effects come from Part 1 for now. `music_and_sfx.md` holds the prompts for four new music tracks and eight new effects, and the mix uses each new file as soon as it is in `sources/music/`.

What was checked.

- `video/episode2_audit.py` set every scene at its start, its middle and its end. It found no text outside the safe area, no overlapping texts and no near-empty moment.
- Frames of the finished video were read as pictures at 27 moments, 16 of them just after a cue. Each of those frames shows the part of the picture that belongs to the words spoken at that moment, such as the fourth tick of the checklist after the fourth result.
- A reader who saw only the on-screen texts and the words of the narration compared them scene by scene and recomputed the numbers. The reader confirmed the two values at one million, their difference, the 167 years and the weekday of 20 November 2026.
- The reader's findings led to these changes on screen. The title says “The claimed proof”. The closing label of the news scene says “Read in full by no human”. The recap names the real part of a zero in words. The scene of the five theorems shows one more theorem about the zeta function and three about Dirichlet L-functions. The first claimed proof is described as covering Dirichlet L-functions as well. The values at one million carry the word “computed”.

One fault of the narration came to light. The scripts said that four of the five theorems are about Dirichlet L-functions. The main file has two theorems about the zeta function and three about Dirichlet L-functions. Both scripts are corrected. The narration of the video and the hosts of the audio episode still say “the other four”, and the picture of the animated video shows the right split.

Listening to the mix and watching the video in motion were still open when this was written. The next section has what the first viewing found.

## Corrections after the first viewing, 22 November 2026

Marko watched the animated video and reported eight faults. Each one is listed here with its cause, the correction and the check that now guards it.

**A label stuck out of its chart.** The last tick label of the ceiling chart, 1,000,000, is centred on the right end of the axis, and the card ended closer than half the width of the label. The chart got more room on the right. `video/episode2_audit.py` now reports every text that crosses the border of a card. On its first run it found two more such texts, a kicker in the scene of the five theorems and a line in the engine scene, and both are corrected.

**The voice had a strange cut at 9:05.** The edit list cut the gloss “that allows mathematicians to move a problem from one space into a simpler one” out of the middle of a sentence. The cut started right after the word “theory”, where the narrator makes no pause, so the word was clipped and the melody of the sentence stayed hanging. Two more cuts of the list were of the same kind, “which acts as a strict mathematical speed limit” and the single word “undeniably”. The list now cuts the whole sentence about theta lifts, from pause to pause, and leaves the other two glosses in. The engine scene shows the sentence “A theta lift is a construction from number theory.” on screen in place of the spoken one. `video/episode2_assemble.py` moves the edges of every cut into the pause next to them, because the word times of a transcript are off by up to a tenth of a second, and its mode `check` names every cut at which the speaker makes no pause. The list of the video went from six cuts with five such edges to four cuts with none. The build of the animated video stops on such an edge.

**The landscape flickered when the camera moved.** In every tour clip roughly every third frame had lost part of its dots, so the towers lost colour in those frames. The cause is in the renderer of the proof explorer. It clears its buffers while writing to the depth buffer is switched off, so the depths of the previous frame stay. The browser clears them between two refreshes of the window, which hides the fault in the page. The recorder draws several frames between two refreshes, and in those frames dots fail the depth test against the old depths. `video/episode2_tours.py` now records with a copy of `mountain.js` that switches the depth writing on before the clear, as long as the explorer's own file lacks this. The explorer's session was told. The script measures every clip for frames that differ from the two frames before and the two after while those four agree. On an uncompressed test stretch that measure counts 27.3 % of the frames before the correction and none after it. The eight clips of the video measure between 0.0 % and 0.9 %, and the frames that remain show dots that pass close to the camera.

**The dark background showed bands behind the clips.** A clip was faded out towards the text with a veil in the background colour of the scenes. The clip's own background is a slightly different dark colour, so the veil made a gradient of about ten levels over half the width of the picture, and the encoder turned it into steps. A clip is now laid over the flat background of the scenes, and only what it draws on its own background is shown. The mean level of the background of a chapter card, measured in sixteen columns across the width, ran from 20.4 to 24.9 in steps before and lies between 22.2 and 22.7 now. The picture is also encoded only once on its way to the finished file, where it was encoded three times before. The scene files are kept nearly free of loss (crf 10), the build encodes each part once (preset slow, crf 16, more bits for dark areas), and joining and mixing copy the picture. The tour clips are recorded at crf 10 in place of 18.

**The text of the search scene mixed with the ride behind it.** The panel let 18 % of the ride through, and the folder names of the landscape stood next to the lecture text at full brightness. The panel is now solid, the ride shows at 40 % of its brightness and it is recorded without folder names. The same fault stood in other scenes in a milder form, so every scene with a clip was read as a picture. In the title, the news scene and the closing lines the landscape reached under the text, and the opening and closing tours now keep it in the right third of the frame, between 62 % and 99 % of the width, while the text ends at 57 %. The chapter cards move their still picture to the right. A tour scene takes the clip away in the lower left corner, where its caption stands, and every clip fades out fully below the chapter line.

**The ride turned abruptly.** The explorer turns the rider towards the next file within two thirds of a hop. The tour file now sets `smooth` to 2.5 and a hop of 1.9 seconds over the first twelve files, and the rider faces along the rounded path, which a copy of `tour.js` adds for a smoothed ride. The sideways shift of the picture, measured per frame at a width of 320 pixels, fell from a mean of 5.2 to 0.9 pixels, and the frames with 8 pixels or more fell from 232 to 9.

**A chapter card needs no camera move.** The six chapter cards last between three and nine seconds. Each one now shows one still frame of the landscape.

**A speaker flashed before a page of text.** The cut of SciencePetr in the closing collage starts 0.38 seconds before his video changes from his face to the page of the New York Times, and it ends on a frame of his face. A cut can now name the part of its range whose picture is shown, and the first and last frames of that part are held over the rest. The cut shows the page from start to end, with a darker caption strip. A scan of every cut for a change of shot near its edges found one more, three frames of another speaker at the end of Tony Padilla's cut, and that cut holds its last frame of him.

The audio episode had the same kind of cut in two places. The word “unequivocally” was cut out of the middle of a sentence and stays in now. A cut that started right after the interjection “Oh wow” now starts before it. Two cuts of the audio lists still start 12 and 16 dB below the level of the speech, where the check asks for 20. Both stand at the end of a sentence, one on a breath and one on the decaying end of a word.

What was checked after the corrections.

- The finished file `build/episode2/Predicting_Primes_Part_2.mp4` runs 12.7 minutes and has 113 MB.
- `video/episode2_audit.py` found no text outside the safe area, no overlapping texts, no text across a card border and no near-empty moment in the 41 scenes.
- The flicker measure, run on the finished file, counts 0.0 % of the frames in the title and news scenes, in the four tours of chapter 4, in the search scene and in the closing scenes.
- The background of a chapter card in the finished file lies between 22.0 and 22.5 in all sixteen columns. The right half of the card changes by at most 0.009 levels from frame to frame, so the landscape stands still.
- The cut narration was transcribed again. Around each of the four cuts the transcript has the words that stay, in order and whole, and the level at each join lies 45 dB or more below the speech. The join after “a chain of theta lifts” leaves a pause of 0.9 seconds.
- Frames of the finished file were read as pictures at the ceiling chart, the engine scene, the search scene, a chapter card, the title, the news scene, a tour, the closing lines, the credits and the start of SciencePetr's cut. The tick label lies inside its card, the search panel is solid over a faint ride without names, the card shows a still landscape on a flat background, the landscape stands clear of the text in the title, the news scene and the closing lines, and the cut opens on the page of text.
- The first form of the video, `build/episode2/v5_video_edited.mp4`, was assembled again with the corrected list and runs 12.4 minutes.
- The audio episode was joined again with its corrected lists, transcribed and assembled, and runs 44.4 minutes. Its transcript has “unequivocally” back in its sentence and goes from “gives up” straight to “Beyond searching for text”.

Nobody has listened to the result or watched it in motion since the corrections.

## Corrections after the second viewing, 22 November 2026

Marko watched the second cut and called it nearly perfect. He asked for three changes, and a comment of his in the decision queue settled a fourth point.

**The panel of the search scene was closed.** After the first viewing the panel was solid, and he asked for the background under the text to be slightly transparent. The panel now lets 18 % of the picture behind it through. The ride behind it shows at 40 % of its brightness, so about 7 % of the ride's brightness reaches the area under the text. At 22 % the small grey lines of the panel fell just below the contrast limit of the new check described below, and at 18 % the lowest contrast in the scene is 4.6 to 1.

**The ride showed the slow start of a long run.** The longest chain of imports has 199 files. The ride covered the first twelve, high above the landscape, and during its first ten seconds the rider hardly moved. Marko asked for a later part of the run with more interesting motion. A ride over the whole chain was recorded at three frames a second, and its path was computed from the positions of the files. A hop takes a fixed time, so the rider's speed varies about sixtyfold along the chain. Where the chain goes back and forth between two folders, the path nearly stands still and the rider's direction swings by more than 100 degrees a second. The tour now rides the files 99 to 129 of the chain, and the scene shows the seconds 19.8 to 42.5 of the clip, from about the 108th to the 120th file. There the rider passes through a tower of files at heights 90 to 78 of 198. The tour file sets `smooth` to 6 and a new field `ahead` to 2.5, which a copy of `tour.js` reads. The rider then faces from two and a half hops behind to two and a half hops in front on the rounded path, where the direction was measured over half a hop before. Computed from the path, the speed in the shown stretch stays between 0.014 and 0.041 of the landscape's radius a second, and the largest turn is 13 degrees a second. Measured on the clip at a width of 320 pixels, the sideways shift of the picture has a mean of 0.31 pixels a frame, against 0.88 in the second cut, and its largest value is 1 pixel. Between 31 % and 64 % of the picture is lit throughout.

**The landscape shrank at the end.** Behind the closing lines the camera pulled back. Marko asked for the landscape to grow until it fills the screen, and to stay faded in the background of the credits. The closing lines and the credits are now one scene and one shot. The camera starts with the landscape in the right third of the frame and moves in within 10.4 seconds until the landscape spans the width of the screen, and it then turns slowly and moves a little closer for 18 seconds. The landscape fades towards the left, where the lines stand. When the narration ends, the lines and the chapter line leave within 0.7 seconds, the landscape fades within two seconds until a fifth of its brightness is left, and the credits appear over it. The small lines of the credits are lighter than in the second cut, because they now stand over the landscape. The schedule has 40 scenes in place of 41.

**The narrator says four where the code has three.** The narration says that the other four theorems are about Dirichlet L-functions, and the main file has one more theorem about the zeta function and three about Dirichlet L-functions. Marko wrote in the decision queue that the audio stays as it is when the picture is right, with at most a note on the picture. The scene of the five theorems already showed the split of the main file. It now also carries the note “The narrator says four here. The code has one and three.”, which appears when the narrator says “the other four”.

**A new check for text over a clip.** Text over a moving clip has now been reported twice, once as too mixed with the clip and once as too closed off from it. `video/episode2_audit.py` therefore measures it. In every scene with a tour clip it draws the picture without its texts every two seconds and compares the colour of each text with the brightest hundredth of the picture behind that text. It reports a contrast below 4.5 to 1, or below 3 to 1 for a text of 24 points or more. On its first run it named one line of the search panel at 4.4 and nine lines of the credits between 4.2 and 4.5.

What was checked after these corrections.

- The finished file `build/episode2/Predicting_Primes_Part_2.mp4` runs 12.7 minutes and has 146 MB. The ride through the tower takes more bits than the earlier ride.
- `video/episode2_audit.py` found no text outside the safe area, no overlapping texts, no text across a card border, no near-empty moment and no text with low contrast in the 40 scenes. The lowest contrast of a text over a clip is 4.6 in the search scene and 5.3 or more in the thirteen other scenes with a clip.
- The cut check reports four cuts and no edge without a pause, as before.
- The flicker measure, run on the finished file, counts 0.0 % of the frames in the search scene and in the last scene.
- Through the change from the closing lines to the credits the mean level of the right half of the picture falls evenly from 30 to 23.5 within two seconds.
- Frames of the finished file were read as pictures at the note of the five theorems, at three moments of the search scene, at four moments of the closing lines and at four moments of the credits. The note stands between the first theorem and the other four, the panel shows the ride faintly behind its text, the landscape spans the screen when the second closing line has been read, and the credits stand over the faint landscape.

Nobody has listened to the result or watched it in motion since these corrections.

## Unlisted upload and the explorer page, 22 November 2026

Marko asked for the third cut on YouTube as an unlisted video with its metadata. He also asked for the explorer of the code landscape to be published on his fork and named in the description.

- `scripts/youtube_upload.py` uploaded `build/episode2/Predicting_Primes_Part_2.mp4` with `docs/episode2/youtube_metadata.json` and the thumbnail `build/thumbnails/thumb_part2.jpg`. YouTube reports the video as unlisted, processed in HD, 12 minutes 44 seconds long, not made for kids, in the category Education and in English. The description on YouTube equals the file. `python3 scripts/youtube_metadata.py --recent` lists the video with its id.
- The chapter times of the description were computed from the timeline of this build.
- The upload carries the sound of the third cut. Four of the seven music tracks of `docs/episode2/music_and_sfx.md` are stand-ins, and eight of the twelve effects are stand-ins or left out. YouTube gives every uploaded file its own address, so a cut with the new sounds is a new upload.
- The explorer is served by GitHub Pages at <https://markomanninen.github.io/riemann-hypothesis/>, from the branch `gh-pages` of the fork `markomanninen/riemann-hypothesis`. The branch holds a copy of `verification/explorer` at commit `05f729f3c` together with its built data of 129 MB. Twelve files of the live page were compared with the copy and are equal. The page was opened as a phone of 390 points in headless Chrome. It loads without an error in the console, has no sideways overflow and shows buttons 44 points high.

Nobody has watched the uploaded video yet.

## The page count and the two corrections of the narration, 22 November 2026

Marko asked what the claim of 250,000 pages is and whether it is true. The author's note was read again. Its main text says “It being obviously inappropriate to attempt to post some massive unreadable travesty of "slop", I decided to only present Lean.” The footnote on the word slop says “I of course amused myself, and hit 250,000+ pages. Claude cutely called it the GRH … "book" — I looked at Theorem 1 and it began by noting that because the reals are totally ordered if σ ≠ 1/2 then σ > 1/2 or σ < 1/2.”

The number is the author's own statement, and nobody else has seen that text. The scripts went beyond the note. They said that he kept a printout to himself and that nobody has checked it, and the narrator repeated it as “He kept that colossal printout all to himself, and literally nobody has checked it.” The note says neither. The two scripts and the two generation prompts now say what the note says.

Marko decided that the narration is not generated again. A wrong passage is silenced when that works as sound, and otherwise the picture corrects it in text. He also asked for both corrections to stand out more, for the picture to say nothing about silencing, and he named the sentence about keeping the text as the fault, and the word “printed” as no fault.

- `docs/episode2/notebooklm/v5_video_mute.txt` lists passages with the words to silence in square brackets. A passage is silenced in place and keeps its length, so no scene and no chapter time moves. It is silenced only when the narration lies 25 dB or more below its speech at both edges. The sentence about keeping the text meets this with 45 dB and is silenced for 4.55 seconds. The word “four” lies 3 dB below the speech at one edge, because it runs into the next word, so it stays audible.
- A shared box states the fact on the picture. It has an orange border and a label, it measures its lines and stops the render when a line does not fit, and the audit now treats it as a card. The first version of the box had two lines that crossed its right border, which Marko saw in the still.
- The scene of the five theorems shows the box “Correction of the narration” with the lines “Three of them are about Dirichlet L-functions, not four.” and “One more is about the zeta function, as the cards show.”
- The scene of the two numbers shows, during the silenced seconds, the box “What the note says” with the lines “He decided to present the Lean code alone.” and “A massive text would be unreadable, he writes.” Its other texts speak of a written-out version that he did not post.

What was checked.

- The audit found no fault in the 40 scenes, and the cut check reports four cuts and no edge without a pause.
- The sound of the finished file was transcribed from 3:10 to 3:52. It has “the other four say the same thing”, then “The author says that a printed, human-style version of this proof ran past 250,000 pages.”, and then “So, let's take a look inside the repository that actually was published.” The silenced sentence is absent, and the words on both sides of it are whole.
- During the silenced seconds the finished sound lies between 33 and 39 dB below full level, which is the music, and the speech before and after lies around 20 dB below it.
- Frames of the finished file were read as pictures at both scenes. Both boxes appear at their moments with their lines inside the borders.

The corrected file was uploaded to YouTube as an unlisted video with the same metadata and thumbnail, and the first upload was deleted. Nobody has listened to the result yet.

## The silence replaced by a cut, 22 November 2026

Marko listened to the upload and objected to the five seconds of silence where the sentence had been silenced. A silenced sentence keeps its length, so the viewer has to wait through it.

- The sentence “He kept that colossal printout all to himself, and literally nobody has checked it.” is now cut whole through the edit list. The cut runs from pause to pause, and the cut check reports five cuts and no edge without a pause. The narration is 4.5 seconds shorter.
- The scene of the two numbers now lasts 10.5 seconds and ends half a second after the count is spoken. Its count starts when the narrator begins the sentence about the count, the two chips follow 1.9 seconds later and the box “What the note says” 2.4 seconds later, so the box stays for more than four seconds while the narrator speaks.
- The mute list keeps one entry, the word “four”, which stays audible. No passage of this video is silenced.
- Three scene files were rendered again, the scene of the two numbers and two tours whose frame counts changed by one frame.
- The chapter times after 3:39 moved 4.5 seconds earlier, and the description on YouTube has the new times.

## The pictures of the geometry and the engine, 22 November 2026

Marko asked what the two small pictures in chapter 6 are for, the grid of dots in the geometry scene and the curve with a row of dots in the engine scene. Both moved while the narrator spoke, and neither showed what the narrator said. More caption text would only have named their parts, so both pictures now show the mechanism.

The geometry scene has these steps:

- One point appears with two orange arrows, the two steps of the lattice.
- The grid grows outward from that point as the steps are repeated, under the caption “two steps, repeated, reach every point”.
- When the narrator says that the size has one piece for the shape of the lattice, the cell between the two steps is filled in purple, the colour of the shape piece on the right, and the caption changes to “the cell between the steps shows its shape”.
- The two steps then skew and turn slowly, so the cell changes its shape while the grid stays regular.

The engine scene has these steps:

- The touch of the curve on zero flattens while a counter under it runs from “vanishes 2 times over” to “vanishes 8 times over”, under the caption “a flatter touch on zero vanishes more times over”.
- A short orange line rides over one arch of the curve as its tangent, and the tilt of the tangent is the derivative that the narrator names.
- The same orange line rocks freely through one dot of the row of whole numbers, above the caption “whole numbers are separate points with no slope”.
- Two chains of rings stand for the theta lifts, one with 10 links next to “x = 100” and one with 20 links next to “x = 400”, above the sentence that the chain is about √x lifts long.

Marko saw both pictures as stills at six moments each and asked for the render, the build and a new upload.

What was checked.

- The audit found no fault in the 40 scenes. It reports 0 texts outside, 0 overlaps, 0 texts across a card border, 0 near-empty moments and 0 texts with low contrast.
- Both scenes kept their lengths of 30.3 and 35.6 seconds, so the chapter times of the description hold.
- Frames of the finished file were read as pictures at six moments of each scene. They show the steps listed above at the moments at which the narrator speaks of them.
- The sound of the finished file was transcribed from 8:00 to 9:42. The narration of both scenes and of the half minute after them is whole.
- The finished file is 12.65 minutes long, as before, and it decodes without an error.

The file was uploaded to YouTube as an unlisted video with the same metadata and thumbnail. YouTube reports it as processed in HD, 12 minutes 39 seconds long and not made for kids, with the title and the description of the metadata file. The previous upload was deleted after that. Nobody has watched the new upload in full yet.
