# Generation rounds for Part 3

The narration of Part 3 is generated in two halves, Scenes 1 to 4 and Scenes 5 to 8, which are joined into one video. Each round writes the two sources from `docs/episode3/video_script.md`, uploads them to the NotebookLM notebook “Mathematics and the Riemann Hypothesis in the Era of AI”, generates one explainer video for each half and checks both against the script with a Whisper transcript. The ids of every round are in `runs.json`. The downloads, the uploaded texts and the transcripts of each round stay on the local machine in `sources/episode3/notebooklm/` and `transcripts/episode3/`.

The check has two parts. `scripts/episode3_check.py` looks in the transcript for the facts, the first and the last words of the half, words about halves, names of the program code and sentences that state the result as settled. A reader then compares the whole transcript with the script and lists every deviation.

## Round v1, 24 November 2026

| | Scenes 1 to 4 | Scenes 5 to 8 |
|---|---|---|
| Length | 6.5 min | 9.3 min |
| Words of beats in the script | 1,469 | 1,743 |
| Words in the narration | 1,306 | 1,827 |
| Facts of the script found | 29 of 29 | 26 of 26 |
| First words as the script gives them | yes | yes |
| Last words as the script gives them | yes | yes |
| Names of the program code read aloud | none | none |
| Median pitch of the narrator | 115 Hz | 186 Hz |

What the round got right. Both narrations follow the order of the scenes and keep every figure of the formal text. The first narration opens with the closing thought of Part 2 and ends on the last sentence of Scene 4, with 3.8 seconds of silence after it. The second narration ends on the two closing sentences. Neither names program code, and the chain of Scene 5 is spoken step by step.

What went wrong at the seam.

- The two halves have different narrators. The first has a low voice and the second a high voice. The narration of Part 2 as published has the high voice, at the same 186 Hz. The command that asks for a video has no setting for the voice.
- The second narration says the first sentence of Scene 5 and then greets the viewer for 19 seconds, from 0:05 to 0:24. It says “Welcome back as we continue our explainer”, repeats the words “in the same breath” of the generation prompt and recalls two stations. The prompt and the source described the two halves, and the narrator spoke that description.

What went wrong in Scenes 1 to 4.

- The narration says that file names like Lipschitz Weight And Minimum “say absolutely nothing about what's actually inside them”. The script says that a file name does not always say what the file holds and gives one example.
- The narrator reads three short scene titles aloud.
- “The difference” and “that chain” are used after the sentences that introduce them were left out.
- “Each unwanted character” stands where the script has each of a set of unwanted characters.

What went wrong in Scenes 5 to 8.

- “You might recall from the first half” stands where the script says that Part 2 said it.
- “This beautifully shows that the rest of what a lift adds is bounded by an error term” makes an inference that the script does not make.
- The sentence on the hook product ends with “handling the middle rows”, which joins two beats and loses the words “according to the reader's map” of the second.
- The sentence that names the unwanted characters on the side of the characters is left out, so “those unwanted characters” points at nothing.
- The step takes four further statements as given, and the narration leaves that out.
- The range for m is called “a window or range”, and the window is the word for the stretches of x.
- “Proving no zero lies to the right of the line” stands where the script says that no zero lies there by the first station.

The Whisper transcript repeats one phrase many times over the silence at the end of each video. The check now keeps such a phrase once, and the run script asks Whisper to skip silence.

What changed for round v2.

- The sources and the prompts say nothing about halves. The source of Scenes 5 to 8 starts with a glossary of the words that Scenes 1 to 4 introduced.
- The prompts ask for the same narrator as in the previous video.
- Beats carry their own antecedents inside one sentence, for example the chain of theta lifts of Part 2 and the unwanted characters that did not cancel.
- The script says “the previous video” where the narrator confused Part 2 with the first half.
- The second beat of the hook product opens with its own words “according to the reader's map”, and the prompt asks for separate sentences.

## Round v2, 24 November 2026

| | Scenes 1 to 4 | Scenes 5 to 8 |
|---|---|---|
| Length | 4.3 min | 9.6 min |
| Words of beats in the script | 1,458 | 1,751 |
| Words in the narration | 722 | 1,875 |
| Facts of the script found | 28 of 29 | 26 of 26 |
| First and last words as the script gives them | yes | yes |
| Words about halves | none | none |
| Median pitch of the narrator | 119 Hz | 182 Hz |

What the round got right. The second narration starts with the two sentences that the prompt names and goes straight on, with no greeting and no recap. It says “the previous video” where round v1 said “the first half”, keeps the two beats on the rows of the Young diagram apart, says both sentences on the unwanted characters and ends with the words that the claimed proof concludes. It is close to the script sentence by sentence.

What went wrong.

- The two halves again have different narrators, the low voice in the first and the high voice in the second. The request for the narrator of the previous video in the prompt changed nothing.
- The first narration shrank to half of the script and lost the small number ε, the two kinds of failure in their order and most reasons. It says “we give the file named Lipschitz one example of why” and invents the words “looking back at our earlier station for the chain of lifts”. The first narration of round v1 is the better one.
- Both narrations read section numbers aloud, such as “Section 1. Slope between two bounds”.
- The second narration leaves out the step of the chain that uses the first condition, so m times the main term is never said in the chain. A second listening to that passage with Whisper's default settings confirmed it.
- Whisper dropped the first words of some sentences with the settings that skip silence, so the run script went back to the default settings.

A listener of round v1 said that the video does not show how the steps relate, whether the parts are examined in a chain or gathered at the end. The script had no such passage.

What changed for round v3.

- The script says how the stations fit together. Scene 1 says that the route is a chain of two if-then steps with two parts that supply it, told backwards from the goal. Scenes 3, 4, 5 and 6 say what they hand on, Scene 7 says that the video turns round, and Scene 8 gives the four parts that one line of the formal text joins, with 108, 546, 3,488 and 51,775 declarations. The exact graph of declarations confirms the place of each station in the four parts, and row 1.5 of the list of claims carries it. A cold viewer read the passage and made eight findings, which are worked in.
- The chain of Scene 5 stands in four short beats, one for each condition that it uses.
- The prompts ask for 10 to 12 minutes at a calm pace, and for headings and section numbers on the slides only.
- The round takes the first half three times, since the voice differs from take to take.
- Scene 8 names the next part, the window, after the decision on the order of the deepening parts. The plan allows picture excerpts of online material.

## Round v3, 24 November 2026

The round took the first half three times and the second half once.

| | Scenes 1 to 4, take 1 | Scenes 1 to 4, take 2 | Scenes 1 to 4, take 3 | Scenes 5 to 8 |
|---|---|---|---|---|
| Folder of the round | `v3` | `v3t2` | `v3t3` | `v3` |
| Length | 9.3 min | 9.9 min | 5.2 min | 9.8 min |
| Words of beats in the script | 1,709 | 1,709 | 1,709 | 2,320 |
| Words in the narration | 1,849 | 1,926 | 926 | 1,925 |
| Facts of the script found | 30 of 31 | 31 of 31 | 29 of 31 | 32 of 32 |
| First and last words as the script gives them | yes | yes | yes | yes |
| Median pitch of the narrator | 114 Hz | 114 Hz | 193 Hz | 184 Hz |

What the round got right. Take 1 of the first half and the second half follow the script almost sentence by sentence. The synthesis is spoken in full in Scene 1, and the one fact that the check misses in take 1 is there in other words, since the narrator says what the station of the auxiliary field hands on without the word hands. The chain of Scene 5 has all four of its steps, with m times the main term. Scene 7 opens with the turn of the video, and Scene 8 tells the four parts with their four counts of declarations.

What went wrong.

- The voices still differ. The two full takes of the first half have the low voice, and the second half has the high voice, as in every round so far. The one take of the first half with the high voice is the short one, with half of the script.
- Take 1 of the first half reads the instruction for the slides aloud for ten seconds, from 2:38 to 2:48, with the words “we'll keep that line right at the top of the frame”. It also reads three scene titles.
- The second half adds an agenda of eleven seconds after its first two sentences, from 0:14 to 0:25, and reads two section headings.
- The second half shortens beats 3, 5 and 6 of Scene 8. It leaves out which premise feeds which part, the statements that single steps took as given, and beat 7 on the next video.
- Takes 2 and 3 of the first half greet the viewer after the first sentence. That is the opening of the whole video, so it is no fault of the seam.

`sources/episode3/notebooklm/v3/video_joined_trimmed.mp4` joins take 1 of the first half with the second half. It ends the first half 0.4 seconds after its last word, leaves out the ten seconds of the slide instruction and the eleven seconds of the agenda, and runs 18.7 minutes. The seam is at 9:04, and the voice changes there.

What changed for round v4. The prompts put the line of stations and any overview on the slides in a sentence of their own. The round takes each half twice more, to find a pair with one voice.

## Round v4, 24 November 2026

The round asked for two further takes of each half. NotebookLM refused the second request of each, so one take of each half came back.

| | Scenes 1 to 4 | Scenes 5 to 8 |
|---|---|---|
| Folder of the round | `v4a1` | `v4b1` |
| Length | 9.4 min | 11.8 min |
| Words in the narration | 1,714 | 2,389 |
| Facts of the script found | 30 of 31 | 32 of 32 |
| Median pitch of the narrator | 184 Hz | 114 Hz |

The voices came out the other way round this time, the high voice in the first half and the low voice in the second. That gives two pairs with one voice each.

- The low voice. The first half of round v3 with the second half of this round. Both follow the script sentence by sentence, and this second half says Scene 8 in full, with the premise that feeds each part and with the next video. `sources/episode3/notebooklm/part3_one_voice_preview.mp4` joins the two and runs 20.1 minutes, with the slide instruction of the first half and the agenda of the second half left out. The seam is at 9:04.
- The high voice, which is the voice of Part 2. The first half of this round with the second half of round v3. The first half says “about 1.6 million declarations” where the script has 1.06 million, which a second listening confirmed, and it opens with an agenda. The second half shortens Scene 8.

The fact that the check misses in the first half of this round, the power three halves, is spoken. Whisper dropped 35 seconds of that passage, and a second listening found it.
