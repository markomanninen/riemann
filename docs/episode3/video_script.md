---
title: "VIDEO SCRIPT, Predicting Primes Part 3. A reader's map of the claimed proof"
subtitle: "Outline for one explainer video. The beats fix what each scene says. The final wording is written after the outside check of the claims."
---

# How to use this script

This document is the plan for one explainer video of about fourteen minutes. It is the third part of the series “Predicting Primes”. Part 2 ended with the sentence that the hard part may now be reading a proof, and Part 3 shows what a first reading of the route found. The video gives the picture of the whole route. Later parts go deeper into single stations.

The one question of the video is this. *How does the claimed proof get from the zeros to the exponent one half?*

Every statement of fact about the proof comes from a list of claims, the file `verification/strategy/CLAIMS.md` of the repository at <https://github.com/markomanninen/riemann-hypothesis>. Each scene below names its claims by their numbers in that list. A claim number in a beat is a note for the writer and the editor, and the narration leaves it out.

Three subjects carry every sentence about the proof.

- “According to the code” opens a sentence that states a table row of the list. Such a sentence says what the Lean code states, neither more nor less.
- “According to the reader's map” opens a sentence that states an entry of a list under a table. Such a sentence is an explanation or an interpretation of the reading.
- “According to the author” opens a sentence that comes from the author's four-page note.

The reader's map is a commentary that an AI model wrote by reading the Lean code statement by statement. Further runs of the same model compared it with the code. A check by a model of another maker is under way, and the wording of this script waits for it.

The video presents the strategy of the claimed proof. The question whether the proof is valid belongs to the machine checks and to the people who examine the code, and the video says one sentence about its state in Scene 1.

Names are said as in Part 2. Edmund Landau is said “LAN-dow”, to rhyme with “now”.

---

# Scene 1. From “nobody has read it” to a first reading (about 1.5 minutes)

Beats:

1. Recall the last words of Part 2. For 167 years the hard part was finding a proof, and now the hard part may be reading one.
2. Say what has changed. A first reading of the route of the claimed proof exists as a commentary, the reader's map.
3. Say what the map is. An AI model read the Lean code statement by statement and wrote down what each statement says and which statements it uses.
4. Give the state of the checks in one sentence. This sentence is written on the day the script is locked, from the published reports of that day.
5. State the one question of the video.
6. Give the whole route in one breath, as six stations, one for each of the scenes 2 to 7. A statement about zeros and its window, an auxiliary field, a count of primes in classes, one number between two bounds, a chain of lifts, and the exponent one half.

Claims. 1.4 for the route and its three premises.

Suggested picture. Six stations on one line that light up one by one. The line stays at the top of the frame for the whole video and shows the station of the scene.

# Scene 2. One statement and a window (about 2 minutes)

Beats:

1. According to the code, the five theorems come down to one statement. No Dirichlet L-function has a zero to the right of the line at one half. Part 2 called the step from there to the hypothesis the mirror.
2. According to the code, the proof works with a weighted count of primes minus its main term. This is the difference that Part 2 put under a ceiling.
3. Say the new point. According to the code, the ceiling is needed only on windows. For arbitrarily large Y the difference has to stay below the ceiling for all x from Y to Y to the power three halves. An upper bound is enough, and nothing is asked between the windows.
4. According to the code, the ceiling is x to the power one half plus a constant times ε, for every small ε.
5. According to the reader's map, the reason is an argument of the kind that Edmund Landau used. A zero to the right of the line would leave a wave that grows faster than the ceiling, and the proof measures the difference with a weight that sits on one window.

Claims. 1.1, 1.3, 2.1, 2.2 and 2.3, and the list under step 2 for beat 5.

Suggested picture. The wave under the ceiling of Part 2 on a logarithmic axis. The ceiling is drawn over a few windows only, and a growing wave breaks through the ceiling inside a window.

# Scene 3. An auxiliary field and two primes (about 2.5 minutes)

Beats:

1. According to the code, the proof places the characters it wants among the characters of a larger auxiliary field, which the code calls the host.
2. According to the code, the host depends on two very large primes, q and d, and d plus one is divisible by q.
3. Say the cost of the larger field. According to the code, each unwanted character that remains must have a prime sum of at most square-root size.
4. According to the code, the proof finds the two primes by counting. At least half of the candidates for q work, and for each of them at least half of the candidates for d, and the proof takes one such pair.
5. According to the code, a candidate fails in one of two ways. Its L-function has a zero close to the line at one, or a truncated prime sum is too large.
6. According to the code, the first failure is rare, because few characters have such a zero and the candidates are many. The second is rare, because the squares of the sums, added over all candidates, are small.
7. According to the reader's map, the picture behind the second count is a coin. For a prime drawn from a large set, the values of its quadratic character act like independent signs, and a sum of independent signs has square-root size.

Claims. 3.1 to 3.8, and the list under step 3 for beat 7.

Suggested pictures. A cloud of candidate primes in which most turn green. For one prime, a walk of plus and minus steps that stays inside a funnel of square-root width while a counter of steps runs.

# Scene 4. From characters to primes in classes (about 1 minute)

Beats:

1. According to the code, the sum over the characters equals a count of primes in certain classes minus its main term. This is the finite form of the waves of Part 1, with classes on one side and characters on the other.
2. According to the code, a sum over a subgroup removes the characters that are nontrivial on it.
3. According to the code, the same term appears once for each of m lifts, so the sum multiplies it by m. Say that m is a number of repetitions that Scene 6 explains.
4. The question about zeros has now become a question about one count of primes.

Claims. 4.1 to 4.4.

Suggested picture. Classes on the left and characters on the right, joined by the arrows of a Fourier transform, with one count marked on the left.

# Scene 5. One number between two bounds (about 2 minutes)

Beats:

1. According to the code, the bound on that count follows from conditions on real numbers, and two of the conditions carry the idea.
2. Explain a lattice and its slope. A lattice is a regular grid of points in many dimensions. Its slope is minus the logarithm of the volume of one cell, divided by the dimension.
3. According to the code, one of the numbers is the slope of a lattice.
4. According to the code, the first condition bounds that slope from above. The slope, together with a bound for a height, is at most m times a main term plus errors.
5. According to the code, the second condition bounds the same slope from below, by an average of the slopes of further lattices. Each of them comes with a map into the first lattice.
6. The two conditions together bound the average, and the count of primes is bounded through it.
7. According to the code, the lower bound holds when the family has many words, each of small dimension, and when three bounds on the matrices of the maps hold. According to the reader's map, those bounds say that each map nearly keeps lengths and that the images of the maps fill the lattice evenly.

Claims. 5.1 to 5.4, 6.1 to 6.3 and 8.1 to 8.5, and the list under step 8 for the second sentence of beat 7.

Suggested pictures. A lattice that grows from one point by two repeated steps, with one cell shaded. One number on a vertical axis, with a ceiling that comes down on it and a floor that comes up.

# Scene 6. The chain of lifts (about 2 minutes)

Beats:

1. According to the code, each word of the family has a pairing that runs through a chain of m kernels. The spaces of the chain carry unitary groups, and the rank grows by the same amount at every step.
2. According to the reader's map, these kernels are the theta lifts of the author's note, the engine of Part 2. The names in the code say theta.
3. According to the author, the chain of lifts “wins multiplicity m”.
4. According to the code, each lift adds one main term at each top place. With the top weight a of the place, the term is a times the logarithm of a, minus a, minus a times a constant of the field.
5. According to the code, the rest of a lift is bounded by an error term. The bound uses a fact about Young diagrams, that the factorials of the row lengths are at most the hook product, and it takes interlacing weights as a premise.
6. According to the reader's map, the proof pairs each lower row of a lift with a row under the hook product, and the top row stays without a partner. That row gives the main term.

Claims. 6.4, 6.5 and 7.1 to 7.4, and the lists under steps 6 and 7 for beats 2 and 6.

Suggested pictures. A chain of boxes whose sizes grow by one fixed step. A Young diagram with one hook marked. Two stacks of rows that pair off from the bottom, with the top row left over.

# Scene 7. Why one half (about 2 minutes)

Beats:

1. According to the code, the total error is a sum of parts, and two of them decide the result. One part carries no factor m. The other is m times an allowance for one lift, and the code defines that allowance as a multiple of m.
2. According to the code, the proof divides the error by a multiple of m.
3. According to the reader's map, the first part then falls like x divided by m, and the second grows like m. More lifts thin out the first part and thicken the second.
4. The two are equal when m is the square root of x. According to the author, whose note says “Time to take m like √X”, this is the length of the chain.
5. According to the code, the proof assumes that m lies in a window around the square root of x. The code states the window as a premise and makes no choice of m.
6. According to the code, the result is the exponent one half plus a constant times ε. That is the ceiling of Scene 2, and by Scene 2 no zero lies to the right of the line.

Claims. 9.1 to 9.4, and the list under step 9 for beats 3 and 4.

Suggested picture. Two curves over m, one falling like x divided by m and one rising like m, that cross at the square root of x, with the window of m shaded.

# Scene 8. What the next parts open (about 1 minute)

Beats:

1. This part followed one route. According to the code, the route takes three premises, and large branches of the code supply them.
2. Name the three. A parametrisation of characters of finite general linear groups, a bound on lengths of Galois cohomology groups that comes from Galois representations, and a record that holds the chains of lifts.
3. Say that the next parts go deeper, one station or one branch at a time, and name the first one when it is decided.
4. Close with two sentences that answer the last words of Part 2. They are written with the final wording.

Claims. 1.4, 10.1 and 10.2.

Suggested picture. The line of six stations, with three branches that hang below it and stay dark.

---

# Open before the final wording

- The outside check of the list of claims by a model of another maker. A row that the check changes is changed in the list first and in this script after it.
- The sentence on the state of the machine checks in Scene 1.
- The choice of the first deepening part, which Scene 8 names.
- Whether the video uses clips of real people, as Part 2 did. This outline has none.
- Whether the video takes framing from the independent note by Robin Zhang, such as the reason why periods enter the proof at all. Such a sentence is first compared with the Lean text, then enters the list of claims, and the narration names the note as its source.
