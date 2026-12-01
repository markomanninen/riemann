# Plan of the deepening parts of Predicting Primes

Part 3 gave a first reading of the whole route of the claimed proof, in six stations. Marko approved on 29 November 2026 that five deepening parts follow, one or two stations each in the order of the route, and that the last of them also sums up. A separate closing part is decided after Part 7, and it is made only if it has matter of its own, such as the three premises, the result of the machine checks or the judgement of mathematicians.

The sources of every part are in the repository riemann-hypothesis. They are the commentary `verification/strategy/README.md`, the list of claims `verification/strategy/CLAIMS.md` and the search of the literature `verification/novelty/SEARCH.md`.

## Which text the parts describe

The parts follow the condensed edition of the formal text, which its authors published on 25 November 2026, in its dated state on the day each part is scripted. Marko set this in chat on 1 December 2026, and the decision `rh-tarkentavat-osat-kumpi-laitos` records it. The parts make no reference to the earlier text. The check `verification/strategy/new-edition/route.md` found that the six stations and their order describe the condensed edition, so the frame of Part 3 stays.

The section on Part 4 below is written from the condensed edition. The sections on Parts 5 to 8 still list the chains and unread places of the earlier text, and each is rewritten from the condensed edition at the start of its deep reading.

In the condensed edition 640 of the 802 files carry a section Relation to the literature, in which its authors say what is a known result and where it was published. A part can quote that section beside the search of the literature.

## What a deepening part does

Marko set these rules with the approval.

- A part gives a whole presentation of its stations with no gap. Every statement that the picture or the narrator uses is either derived in the part, or named as given with the place it comes from.
- Formulas are derived on the screen. Part 3 named results, and a deepening part shows the steps that lead to them.
- The framework of Part 3 stays in every part. The six stations keep their numbers, pictograms and colours, and the route map stays in the corner. The names of the stations and the terms come from the condensed edition, and a term keeps one word through all the parts once a part has given it.
- A part brings out what the search of the literature found to be new at its stations, and says what is known and where it was published.
- A part speaks about its own stations. It refers to a later part only where a viewer would otherwise lose the thread, since Part 3 has already told what comes.

## The parts

| Part | Stations | Steps of the commentary | Rows of the list of claims |
|---|---|---|---|
| 4 | 1, zeros from a one-sided bound | 1 and 2 | 1.1 to 2.3 |
| 5 | 2, an auxiliary field built on one prime, and 3, from the places of the field to primes in one class | 3 and 4 | 3.1 to 4.4 |
| 6 | 4, one covolume between two bounds | 5 and 8, with the lattices and maps of 6 | 5.1 to 5.5, 6.1 to 6.3, 8.1 to 8.5 |
| 7 | 5, a chain of lifts | 6 and 7 | 6.4, 6.5, 7.1 to 7.4 |
| 8 | 6, the exponent one half, and the summing up | 9, with the supply of the premises | 9.1 to 9.4, 10.1, 10.2 |

The sizes are estimates from Part 3. A part that grows past about fifteen minutes is cut in two, and stations 2 and 3 are parted if they do not fit together. In the condensed edition station 4 holds Theorems B and C, which are 209 of the 303 files of the argument, so Part 6 is likely to need two parts.

## The form of a part

1. The place on the route, with the route map, and what the station takes as given and what it claims. Part 4 starts with a dated overall picture of the condensed edition. It names the edition and its size on the day of scripting, shows the six stations with their names in this edition, and shows where the weight of the argument lies, with the lower bound of station 4 as the largest part of the text. Its matter is in `docs/episode4/overall_picture.md`.
2. The argument with its concepts and formulas, derived step by step, and with a small computed example that is marked as one.
3. What is new and what is known at the station.
4. What the part leaves untold and which branch of the formal text holds it.
5. The day and the edition of the formal text that the part describes.

## What each part needs for a presentation without a gap

The commentary lists what its readings left unread. The points below are the unread places that lie inside each part, so the deep reading of a part starts from them. The classes of the search of the literature are K for a published result, A for a published technique in a new place, G for bookkeeping and N for no precedent found.

### Part 4, zeros from a one-sided bound

- The chain to derive is this. The five theorems follow from `grh`, the statement that no Dirichlet L-function vanishes to the right of the line re s = 1/2. `grh` follows by Landau's lemma and a choice of the prime d from a one-sided bound for the remainder R(x) of a weighted sum over the prime powers of one residue class, for all large x and every prime d of one class.
- The deep reading is `verification/strategy/new-edition/station-1.md`, made at the upstream commit 506a1650003 and checked by a cold reader and by Codex. Upstream has since changed five of its files (`PrimeError`, `PrimeNumberTheorem`, `EntireLFunction`, `QuadraticTwist` and `OneSidedBound`), so the reading is checked against the upstream main of the day of scripting.
- The search of the literature classed the units of this station on the earlier text. Its rows 1.1 to 1.3, the zero-free half-plane, the reflection of zeros by the functional equation and the reduction to primitive characters, are class K and hold here too. The form of the criterion is checked again against the condensed edition and its sections Relation to the literature before the part states what is known and what is new.

### Part 5, the auxiliary field and the passage to primes in classes

- The chain to derive is this. The wanted characters lie among the characters of the auxiliary field, a sum over a subgroup removes the characters that are nontrivial on it, each remaining unwanted character has a prime sum of square-root size for at least half of the candidates for q and then for d, and finite Fourier inversion turns the sum over all characters into the weighted sum over primes in classes minus its main term.
- Unread are the proofs under `pair_share`, namely `zero_density_box`, `count_a`, `tailK`, `kappaC`, `finite_splitting_of_group`, `abs_pair_sum_eq` and most of `twistK`, the three statements behind `litThin`, and the proofs of `ch_balance`, `proposition_size_bound` and `sigA_le`.
- One point needs care. The proof of `pair_share` reaches Siegel's theorem, whose textbook proofs give no value for its constant, and the commentary has not yet read whether a threshold of the proof depends on that constant.
- New in their place by the search are the selection of the two primes in two stages with a count of zeros and a mean square bound (rows 3.4 to 3.6, class A, nearest sources Lamzouri and Bombieri), the pairing of quadratic characters through reciprocity (rows 3.7 and 3.8) and the weight (a/p^i − w)₊ of the sum over primes (row 4.1, nearest source Ihara 2006).

### Part 6, one slope between two bounds

- The chain to derive is this. The slope of the first lattice is bounded from above by the divisibility inequality and from below by a mean over the further lattices, the bridge number lies below the slope of every further lattice, and the m weighted sums are at most the bridge number plus the loss. Part 3 told four of the eleven conditions, and this part says what the other seven are.
- Unread are the proofs of `linkDIVt_of_bridge_kernel`, of `slope_bounds` and of the four other propositions that `boundsMu` uses, and for the lower bound the proofs of `frame_theorem_sharp`, `compressTraceSquareBound`, `compressDiagDefectBound`, `data_SlopeIneq` and of the theorems that supply `DesignExists`, together with what the numbers `Dstar` and `Dall` are.
- Known by the search are the slope of a lattice in the sense of Arakelov geometry (row 6.2, class K, Bost and Künnemann 2010) and Bost's slope inequality for one map (entry T13 of the note, class K, Bost 2001).
- New by the search is the joined estimate of row 5.3. It bounds the mean slope of one target lattice from many maps at once and controls the maps together through bounds of the kind that the literature on frames calls frame bounds. The search found the inequality for one map and the papers on frame potentials (Massey 2009), and no source for the two together. Row 8.5 joins it with a bound on Gram matrices of Bessel periods (nearest source Michel, Ramakrishnan and Yang 2023).

### Part 7, the chain of lifts

- The chain to derive is this. The pairing of each word factors through a chain of m kernels between spaces with unitary groups, each lift adds one main term a·log a − a − a·logOm for each top place, and interlacing weights with a hook product bound the sum over the weights of one lift by a·log a − a plus an error.
- Unread are the proof of `rowsU_of_colPins_alt` below its top, the conditions `ThHyp`, `AnaStep` and `FamilyLaws`, which say that each lift is a theta lift, the statement `LastSide`, and the proofs of `stepE_num` and `numFacts_rec`. The commentary does not yet record how the pairing is tied to the map.
- Known by the search is the lower bound for the hook product of a Young diagram (row 7.2, class K, Frame, Robinson and Thrall 1954). Interlacing as the rule of branching for unitary groups has the nearest source He 2017 (row 7.3).
- New by the search is the lower bound for the divisibility of period values along a chain of theta lifts (entry T10 of the note, class N). The search found papers on a single lift and none on a chain. This is one of the two units of the whole search with no precedent found, and the other is the conclusion itself.

### Part 8, the exponent one half and the summing up

- The chain to derive is this. After the division by a multiple of m the two bounds leave error terms of about x/m and about m and a term of about √x without m. With m between x^(1/2 − ε) and x^(1/2 + ε/2) every term is at most 4·x^(1/2 + 13ε/8), which gives the exponent 1/2 + cε and with it the ceiling of station 1.
- Unread are the reason why the errors of the m lifts fit m times the allowance, the formula `hExpl6` for the number h of a word, and the supply branches below their first call.
- The technique of comparing divisibility with size and dividing by the multiplicity has the nearest sources Stepanov 1969 (row 9.3) and, for the use with slopes, Calegari, Dimitrov and Tang 2025 (row 9.1).
- The summing up returns to the four parts of the route and the three premises as Part 3 drew them, and says for each station what its deepening part derived and what stayed as given.

## What the novelty statements may claim

One language model made the search of the literature in one run, no second model has classed the same units and no mathematician has read the answers. A part therefore says that a search found no source, and leaves the word new to the judgement of specialists. Class A, which holds 41 of the 64 units, does not separate a routine use of a technique from a use that needed a new idea, so a part quotes the difference that the answer gives between the unit and its nearest source.

## The order of work for one part

1. The deep reading closes the unread places of the part in the commentary, on the condensed edition of the formal text.
2. A model of another maker checks the new passages against the formal text.
3. The script is written, with the derivations and the statements on novelty.
4. The picture script and a pilot of one scene follow, then the narration, the pictures with Manim and the check by cold viewers.

The route view of the proof explorer is due before Part 4, by Marko's decision of 24 November 2026.
