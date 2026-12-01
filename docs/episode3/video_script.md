---
title: "VIDEO SCRIPT, Predicting Primes Part 3. A reader's map of the claimed proof"
subtitle: "Plan for one explainer video whose narration is generated in two halves. Follow the scenes in order. It contains every fact needed for the video."
---

# How to use this script

This document is the complete plan for one explainer video of about 20 minutes, the third part of the series “Predicting Primes”. Its narration is generated in two halves, and the two halves are joined into one video. The first half holds Scenes 1 to 4 and the second half holds Scenes 5 to 8. The video has one opening, at the start of the first half, and one closing, at the end of the second half. The first half ends on the last sentence of Scene 4, and the second half begins with the first sentence of Scene 5, so the joined narration passes the seam as it passes from any scene to the next.

Part 2 ended with the sentence that the hard part may now be reading a proof, and Part 3 shows what a first reading of the route found. The video gives the picture of the whole route. Later parts go deeper into single stations. The narration follows the scenes in order and covers every beat, and it goes from the last beat of one scene straight to the first beat of the next. Scene numbers, scene titles and the lines that begin with the words Claims, On screen or Suggested picture are notes for the writer and the editor.

The one question of the video is this. *How does the claimed proof get from the zeros to the exponent one half?*

The narration speaks about mathematical objects, such as primes, characters, lattices and maps, and about the relations between them. It gives each object a plain name and one plain sentence of explanation, and it leaves the names of the program code to the editor. The lines On screen give the same relations as formulas, which the editor shows while the narrator says them in words.

Every statement of fact about the proof comes from a list of claims, the file `verification/strategy/CLAIMS.md` of the repository at <https://github.com/markomanninen/riemann-hypothesis>. The list ties each plain name of this script to the statements of the formal text. Each scene below names its claims by their numbers in that list. A claim number is a note for the writer and the editor, and the narration leaves it out.

Three subjects carry every sentence about the proof.

- A sentence whose subject is the proof, such as “The proof asks” or “In the proof”, states a table row of the list. It says in ordinary mathematical words what the formal text states, neither more nor less.
- “According to the reader's map” opens a sentence that states an entry of a list under a table. Such a sentence is an explanation or an interpretation of the reading.
- “According to the author” opens a sentence that comes from the author's four-page note.

The reader's map is a commentary that an AI model wrote by reading the formal text statement by statement. Further runs of the same model compared it with the text. A model of another maker then checked the list of claims against the text, and the list carries the findings that held. This plan follows the list as it stands after that check.

The video presents the strategy of the claimed proof, and it calls the result a claimed proof every time. The question whether the proof is valid belongs to the machine checks and to the people who examine the formal text, and the video says one sentence about its state in Scene 1.

Names are said as in Part 2. Edmund Landau is said “LAN-dow”, to rhyme with “now”. Lean is said like the English word “lean”.

The narration uses one name for the central quantity, the weighted sum over primes. It names an earlier scene by its station, such as the station of the auxiliary field. Every new term gets the one plain sentence that the beat gives it, at the moment the term first appears.

---

# First half. Scenes 1 to 4 (about 10 minutes)

The first half opens the video and ends in the middle of the story. Its last words are the last sentence of Scene 4, and the second half continues from that sentence. This paragraph stays with the editor.

# Scene 1. From “nobody has read it” to a first reading (about 2.5 minutes)

Beats:

1. Recall the last words of Part 2. For 167 years the hard part was finding a proof, and now the hard part may be reading one.
2. Say what has changed. Part 2 quoted a reader's map for one step of the claimed proof. The map now gives a first reading of the whole route.
3. Say what the map is. The claimed proof exists as a formal text, written for the proof checker Lean. An AI model read that text statement by statement and wrote down in ordinary mathematical language what each statement says and which statements it uses. A second AI model, built by a different company from the first, then checked the claims of the map against the formal text, and this video uses the claims as they stand after that check.
4. Say how the text has changed since Part 2. On the day it was published the formal text had 175,187 files and about 17.4 million lines. The people who check it have since deleted files that the proof does not use and shortened proofs, and the text now has about 149,000 files and about 15 million lines. Part 2 counted the theorems alone. Theorems and definitions together are called declarations. There were about 1.06 million declarations on the first day, and there are 836,456 now.
5. Say how much of the text the result uses. A count from the compiled text shows that the five theorems of the claimed proof use 800,344 of the 836,456 declarations, which is about 96 percent. The text also repeats itself. A comparison made by Lean itself found 62,905 theorems that state exactly what another theorem already states. The map follows which statement uses which, and one example shows why. The step that produces the exponent one half of the ceiling of Part 2 sits in a file named Lipschitz Weight And Minimum, and that name says nothing about an exponent.
6. Give the state of the machine checks in one sentence. On 24 November 2026 the notes of the people who check the formal text say that the end-to-end run with the tool Comparator has not finished, and that its result will be added when it has.
7. State the one question of the video.
8. Give the whole route in one breath, as six stations, one for each of the scenes 2 to 7. A statement about zeros with a window for the ceiling, an auxiliary field, a sum over primes in classes, one slope between two bounds, a chain of lifts, and the exponent one half.
9. Say how the stations hang together. The route is a chain of two if-then steps, and two further parts supply what the chain asks for. This video walks the chain backwards from the goal. The first step is the first station. No zero lies to the right of the line if a ceiling holds. The second step takes three stations, those of the primes in classes, of the slope and of the exponent. The ceiling holds if two things are given, an auxiliary field with a property that its own station explains, and certain grids of points, called lattices, that satisfy a list of conditions. The other two stations belong to the supplies. The station of the auxiliary field tells where the field comes from, and the station of the chain of lifts belongs to the part that proves the conditions on the lattices. The last scene puts the four parts together, the two steps and the two supplies.

Claims. 1.4 for the route and its three premises, 1.5 for beat 9, and the section of the list on the check by a model of another maker for beat 3. The figures of beats 4 and 5 come from the notes of the checkers and from the counts of the declaration graph and of the repeated statements, which the same repository holds under `verification`.

On screen:

- 175,187 files and about 17.4 million lines on 20 November 2026, about 149,000 files and about 15 million lines now.
- About 1.06 million declarations then, 836,456 now.
- The five theorems use 800,344 of 836,456 declarations, 95.7 %. A stamp on the picture gives the day of the figures, 24 November 2026.
- 62,905 theorems state what another theorem states.

Suggested picture. The landscape of the formal text from the proof explorer, seen whole, and then the route drawn on it as a line from the summit through one file of each station. Six stations on one line light up one by one. The line stays at the top of the frame for the whole video and shows the station of the scene.

# Scene 2. One statement and a window (about 2 minutes)

Beats:

1. The five theorems of the claimed proof come down to one statement. No Dirichlet L-function has a zero to the right of the line at one half. Part 2 called the step from there to the hypothesis the mirror.
2. The proof works with a weighted sum over the primes up to a number x, minus its main term, and this video calls that quantity the difference, as Part 2 did when it put it under a ceiling.
3. Say the new point. The proof needs the ceiling only on certain stretches of x. A stretch starts at a number Y and ends at Y to the power three halves, and this video calls it a window. The proof asks for windows whose starting points Y pass every given size, and it asks nothing between them. The ceiling is a bound from above only, so the proof sets no floor, and inside a window the difference may sink as far below zero as it likes.
4. The ceiling is x raised to an exponent a little above one half, as in Part 2. The exponent is one half plus a constant times a small positive number ε, for every such ε.
5. According to the reader's map, windows are enough because of an argument of the kind that the mathematician Edmund Landau used. A zero to the right of the line would leave a wave that grows faster than the ceiling. The proof measures the difference with a weight that is concentrated on one window, so what it measures is what happens inside that window. A wave that outgrows the ceiling would show there, so a ceiling on the windows alone rules out such a zero. The proof reaches the ceiling under conditions, and the rest of the route is about those conditions.

Claims. 1.1, 1.3, 2.1, 2.2 and 2.3, and the list under step 2 for beat 5. The formal statement of beat 1 sets aside the trivial character at the point s = 1, where the zeta function has its pole, and the narration may leave that out.

On screen:

- L(s, χ) ≠ 0 for Re s > 1/2, where s is the complex variable of the L-function of the character χ.
- S(x) = Σ Λ(n)·(x/n − 1) over the whole numbers n ≤ x, where Λ(n) is log p when n is a power of a prime p and 0 otherwise, so only the powers of primes add to the sum.
- G(x) = S(x) − x·log x + (1 + γ)·x, with Euler's constant γ. For a character χ the sum has the further factor χ(n), and x·L′(1, χ)/L(1, χ) is added in place of the two main terms.
- G(x) ≤ x^(1/2 + c·ε) for Y ≤ x ≤ Y^(3/2), with a constant c and with Y as large as one likes.

Suggested picture. The wave under the ceiling of Part 2 on a logarithmic axis. The ceiling is drawn over a few windows only, and a growing wave breaks through the ceiling inside a window.

# Scene 3. An auxiliary field and two primes (about 3.5 minutes)

Beats:

1. Explain a character. Each Dirichlet L-function is built from a rule that gives every whole number a value according to its class, and such a rule is called a character. The proof places the characters it wants among the characters of an auxiliary number field. A number field is a system of numbers with the four operations of arithmetic, and the auxiliary field has a collection of characters of its own. According to the reader's map, the reason for the field is the next station, which works with all characters of such a field at once.
2. The auxiliary field comes with two very large primes, q and d, and d plus one is divisible by q.
3. Say the cost of the auxiliary field. It also has characters that the proof does not want. The prime sum of a character is the weighted sum over primes that belongs to that one character, and the weighted sum of the first station is made of the prime sums of the wanted characters. One condition of the proof asks that each of a set of unwanted characters has a prime sum of at most x to the power one half plus ε. This video calls that square-root size.
4. The proof finds the two primes by counting. A candidate works when it avoids two failures, which come next. At least half of the candidates for q work, and for each of them at least half of the candidates for d, and the proof takes one such pair. For such a pair the characters built from q and d have prime sums of square-root size, and under a further condition a step of the proof carries that bound to the unwanted characters of the auxiliary field.
5. In the proof the candidates that fail are a share as small as one asks for, once the numbers are large, so fewer than half of them fail. A candidate fails in one of two ways. An L-function that belongs to it has a zero close to the line at one, or a truncated prime sum, which is a prime sum cut off at a fixed length, is too large.
6. In the proof the first failure is rare, because few characters can have such a zero and the candidates are many. The second is rare, because the squares of the truncated sums, averaged over all candidates, are about as large as the length of the sum. A typical sum is then about the square root of its length, and only a small share of the candidates can lie far above an average.
7. According to the reader's map, the picture behind the second count is a coin. The characters built from a prime take the values plus one and minus one. For a prime drawn from a large set those values act like independent signs, as separate tosses of a coin do, and a sum of n tosses has a size of about the square root of n.
8. Say what this station hands on. The wanted characters sit among the characters of the auxiliary field, and under the conditions of this station the unwanted characters of a certain set have prime sums of square-root size. The station of the exponent uses that bound at its last step.

Claims. 3.1 to 3.8, the list under step 3 for beat 7, and 4.2 for the last sentence of beat 1.

On screen:

- q ≡ 3 (mod 8), d ≡ 7 (mod 16), and q divides d + 1.
- The prime sum of an unwanted character χ satisfies |G_χ(x)| ≤ x^(1/2 + ε).
- At most C·Q^(1/4) primitive characters of modulus up to Q have a zero with real part above 1 − 1/400 and height up to Q, for a constant C, and the candidates number at least U^(9/10), where U is the upper end of their range.
- The squares |T_p(y)|² of the truncated sums of length y, added over the candidate primes p, are at most a constant times y·log y times the number of candidates.

Suggested pictures. A cloud of candidate primes in which most turn green. For one prime, a walk of plus and minus steps that stays inside a funnel of square-root width while a counter of steps runs.

# Scene 4. From characters to primes in classes (about 2 minutes)

Beats:

1. The station of the auxiliary field gave each character a prime sum. In the proof these prime sums, combined over all characters of the auxiliary field, equal one weighted sum over the primes of certain classes, minus its main term. Each prime enters with a weight that never falls below zero, so the sum adds weights where a count would add ones. This is an exact identity with finitely many terms, classes of primes on one side and characters on the other.
2. The proof then adds this up over a subgroup, which is a part of the collection of classes that is closed under combining its members. A character that takes more than one value on that part cancels in the total, and the characters with a single value on that part stay on the side of the characters. Some unwanted characters stay there beside the wanted ones, and the station of the exponent deals with them.
3. From here on m is the number of lifts in the chain of theta lifts that Part 2 spoke of. The proof has one weighted sum over primes for each lift, each with its own weights and its own main term, while the side of the characters is the same for every lift. In the proof the m sums together, minus their m main terms, are at least m times the side of the characters, up to a small term. A bound from above on the m sums is therefore a bound from above on m copies of the side of the characters.
4. The question about zeros has now become the question how far these m weighted sums over primes can exceed their main terms.

Claims. 4.1 to 4.4.

On screen:

- A = Σ 2·log p · Σ max(a/p^i − w, 0) is the weighted sum over primes. It runs over the primes p of certain classes and their powers p^i, and each term max(a/p^i − w, 0) is a weight that never falls below zero. The proof supplies the numbers a > 0 and w > 0, and w depends on the class of p^i.
- M = a·(log a − 1 − γ + R − W) is its main term, where R is a number that the proof supplies and W is the mean of log w over the classes that A leaves out.
- A − M equals a finite sum of prime sums G_ψ(a/w) over the characters ψ, each with a coefficient built from the value of ψ at a class.
- The side of the characters, written K, is the same for every lift. For each lift j it satisfies K ≤ A_j − M_j + 2b/x, so m·K ≤ (A_1 − M_1) + … + (A_m − M_m) + 2·m·b/x. Here b is a scale of the proof, the number exp(x^ε).

Suggested picture. Classes on the left and characters on the right, joined by the arrows of a Fourier transform, with one sum marked on the left.

# Interlude between the halves (about 6 seconds, no narration)

The interlude is a pause for breath between the two generations of the narration, and it tells the viewer where the route stands. It stays with the editor and goes to neither source. When the two halves have different narrators, the new voice begins after it.

- The picture is the line of six stations. The first three stops are lit as done, and the fourth lights up.
- A card reads “The fourth station. One slope between two bounds.” Under it stands the question that the first half ended on, “How far can the m weighted sums over primes exceed their main terms?”
- The sound is the bell and the music of the chapter cards of Part 2, with no voice.
- The narration goes on after the card with the first sentence of Scene 5. That sentence and the next one say the word four three times, for four further statements and four of the eleven conditions, so the card names the station and its number before them.

# Second half. Scenes 5 to 8 (about 10 minutes)

The second half continues the first half without a greeting or a recap, and it closes the video. Its first words are the first sentence of Scene 5. The list below goes to the source of the second half, and this paragraph stays with the editor.

## Words that the narration of Scenes 5 to 8 uses as known

The viewer comes to Scene 5 straight from Scene 4 and knows these words. The narration uses them in this wording and explains none of them again.

- The route. The video follows a claimed proof of the Riemann Hypothesis along a route of six stations. They are a statement about zeros with a window for the ceiling, an auxiliary field, a sum over primes in classes, one slope between two bounds, a chain of lifts, and the exponent one half. Scenes 5 to 7 are the last three stations.
- The first station. It asks for a ceiling on a weighted sum over the primes up to a number x, minus its main term. The ceiling is x to the power one half plus a constant times a small positive number ε. It is needed only on windows, which are the stretches of x from a number Y to Y to the power three halves.
- The station of the auxiliary field. A character is a rule that gives every whole number a value according to its class. The proof places the characters it wants among the characters of an auxiliary number field, which comes with two large primes q and d. The auxiliary field also has unwanted characters. One condition of the proof asks that each of a set of unwanted characters has a prime sum of square-root size, which is x to the power one half plus ε, and the proof reaches that bound for a suitable pair of primes under a further condition.
- The station of the primes in classes. The prime sum of a character is the weighted sum over primes that belongs to that one character. The side of the characters is the combination of prime sums that an exact identity sets equal to a weighted sum over the primes of certain classes, minus its main term. The proof added the identity up over a subgroup of the classes. A character that takes more than one value on the subgroup cancelled, and the characters with a single value on it stayed on the side of the characters.
- The number m. It is the number of lifts in a chain of theta lifts. There is one weighted sum over primes for each lift, each with its own main term. The m sums together, minus their m main terms, are at least m times the side of the characters, up to a small term.
- The shape of the route. The route is a chain of two if-then steps, and two further parts supply what the chain asks for. The first step is the first station. The second step takes the stations of the primes in classes, of the slope and of the exponent. The stations of the auxiliary field and of the chain of lifts belong to the supplies. The video walks the chain backwards from the goal until Scene 7.
- Declarations. The theorems and definitions of the formal text are counted together as declarations. The text has 836,456 of them, and the five theorems of the claimed proof use 800,344.
- That excess. Scene 4 ends with the sentence that the question about zeros has become the question how far these m weighted sums over primes can exceed their main terms. The first sentence of Scene 5 continues from it.

# Scene 5. One slope between two bounds (about 4 minutes)

Beats:

1. In the proof, a bound on that excess follows from eleven conditions on a list of real numbers, together with four further statements that the step takes as given. Of the eleven conditions, four carry the idea, and this station tells those four.
2. Explain a lattice and its slope. A lattice is a regular grid of points in many dimensions. Its slope is minus the logarithm of the volume of one cell, divided by the dimension, so a lattice with smaller cells has a larger slope.
3. One of the numbers of the list is the slope of a lattice. Call that lattice the first lattice. The list also holds one slope for each of a number of further lattices. Each further lattice comes with a map, which is a rule that sends every point of it to a point of the first lattice. The height of a map measures, on a logarithmic scale, how much the map can stretch a length. For each further lattice the list also holds a bound for the height of its map, and this video calls that number the height bound.
4. The first condition bounds the slope of the first lattice from above, once for each further lattice. That slope plus the height bound of the further lattice is at most m times a main term plus errors.
5. The second condition bounds the same slope from below. Take for each further lattice its slope minus its height bound, and average over the further lattices. That average, minus the logarithm of the number of further lattices and minus some corrections, is at most the slope of the first lattice.
6. Two more of the eleven conditions connect the lattices to the m weighted sums over primes. One says that a certain number lies below the slope of every further lattice, and this video calls it the bridge number. The other says that the m weighted sums over primes together are at most the bridge number plus a loss.
7. The four conditions form a chain, and it starts at the bridge number. The bridge number lies below the slope of every further lattice. Take the height bound of that lattice off both sides and average over the further lattices. The bridge number minus the average height bound then lies below the average of slope minus height bound.
8. By the second condition that average is at most the slope of the first lattice with the logarithm and the corrections added. The bridge number is therefore at most the slope of the first lattice plus the average height bound, with the logarithm and the corrections added.
9. By the first condition the slope of the first lattice plus any one height bound is at most m times the main term plus errors, and the same holds with the average height bound. The bridge number is therefore at most m times the main term plus errors, the logarithm and the corrections.
10. By the last of the four conditions the m weighted sums over primes together are at most that plus the loss. In the proof the bound of this station amounts to the m main terms of the station before plus a total error, and a later video of this series shows how the main terms match. The m weighted sums over primes therefore exceed their main terms by at most that total error, which holds the errors, the logarithm, the corrections and the loss.
11. The proof also derives the second condition. It holds when the further lattices are many, each of small dimension, and when three bounds on matrices of the maps hold. According to the reader's map, those bounds say that the maps nearly keep lengths in the mean and that the images of the maps fill the first lattice evenly. The first condition comes from the chains of lifts, which the next station tells.

Claims. 5.1 to 5.5, 6.1 to 6.3 and 8.1 to 8.5, and the list under step 8 for the sentence of beat 11 that names the reader's map. Beats 7 to 9 follow the proof of 5.4, and beat 10 states 5.1 with the identity of 5.5.

On screen:

- slope of a lattice = −log(volume of one cell) / dimension.
- Write μ₀ for the slope of the first lattice, μ_u and h_u for the slope and the height bound of the further lattice u, J for the number of further lattices, β for the bridge number and A_1, …, A_m for the m weighted sums over primes.
- First condition. μ₀ + h_u ≤ m·(main term) + errors, for every u.
- Second condition. mean of (μ_u − h_u) − log J − corrections ≤ μ₀.
- Third condition. β ≤ μ_u, for every u.
- Fourth condition. A_1 + … + A_m ≤ β + loss.
- The chain. β − mean of h_u ≤ mean of (μ_u − h_u) ≤ μ₀ + log J + corrections, and μ₀ + mean of h_u ≤ m·(main term) + errors, so β ≤ m·(main term) + errors + log J + corrections. By the fourth condition A_1 + … + A_m ≤ m·(main term) + errors + log J + corrections + loss.

Suggested pictures. For beat 1, two groups that stay apart on the screen, because the narrator says the word four for both. The narration keeps both, and the picture follows the words.

- At the words “eleven conditions” a list of eleven rows appears on the left, in one colour.
- At the words “four further statements” a separate box appears on the right, in a second colour, with the label “taken as given” and four rows in it. The list on the left stays as it is.
- At the words “four carry the idea” four of the eleven rows on the left light up, and the box on the right dims.
- At the words “those four” the four lit rows get the numbers one to four, which are the first condition, the second condition and the two conditions with the bridge number of the beats that follow.
- The box on the right returns in its colour in Scene 8, at the words “the four of the station of the slope”, so the viewer meets the same four statements again.

A lattice that grows from one point by two repeated steps, with one cell shaded. One vertical axis with three marks under a ceiling of m times the main term. The lowest mark is the bridge number minus the average height bound, the middle mark is the average of slope minus height bound over the further lattices, and the top mark is the slope of the first lattice. An arrow of the length of the average height bound lifts the lowest and the top mark, and the lifted top mark stays under the ceiling.

# Scene 6. The chain of lifts (about 3 minutes)

Beats:

1. In the proof each further lattice comes with a chain of m links, and every such chain has the same number m of links. The chain passes through a row of spaces. Each space has a group of symmetries, called a unitary group, and a number called the rank gives the size of that group. The rank grows by the same amount from one space to the next, except at the last space, whose rank is one below the pattern.
2. According to the reader's map, these links are the theta lifts of the author's note, the engine of the previous video. From here on this video calls a link a lift, and the number m of the earlier stations counts the lifts of one chain.
3. According to the author, the chain of lifts “wins multiplicity m”. Multiplicity is the number of times that a function vanishes at a point, and the previous video said that the method of Stepanov needs a function that vanishes many times over at each point.
4. In the proof each lift adds one main term to the right side of the first condition of the station of the slope. That main term has one piece for each member of a finite set. This video calls the members top places, and the one thing it uses about a top place is a number that the place carries. The piece of a top place is that number times its logarithm, minus the number, minus the number times a constant of the auxiliary field. A chain of m lifts adds that main term m times, and that is the m times a main term of the station of the slope.
5. A second statement of the proof bounds the rest of what a lift adds by an error term. That bound holds under size conditions, and one of them says that two rows of numbers that belong to the lift alternate in size, which is called interlacing.
6. According to the reader's map, the proof of that bound sets rows of numbers that belong to a lift beside the rows of a Young diagram, and for that it uses a fact about such diagrams. A Young diagram is a stack of rows of boxes in which no row is longer than the row above it. The hook of a box is the box itself with the boxes to its right and the boxes below it, and the hook product multiplies the sizes of all hooks. The proof shows that the product of the factorials of the row lengths is at most the hook product.
7. According to the reader's map, the proof of the bound matches rows. At a top place each middle row of the lift is matched with one row of the diagram, and the top row of the lift is handled apart and gives the main term.
8. Say what this station hands on. It hands the station of the slope the right side of its first condition, which is the main term m times and an error term for each lift, and the next station weighs those errors.

Claims. 6.4, 6.5 and 7.1 to 7.4, and the lists under steps 6 and 7 for beats 2, 6 and 7. Row 6.4 states the rank of the last space, one below the pattern of beat 1.

On screen:

- The spaces number 0 to m − 1 have the ranks k, k + (t + 1), k + 2·(t + 1), …, k + (m − 1)·(t + 1), for two whole numbers k and t. The last space has the rank k + m·(t + 1) − 1, one below the pattern.
- The piece of a top place is a·log a − a − a·ω, where a is the number that the top place carries and ω = γ + log(π/v) − Re L′(1, χ_d)/L(1, χ_d). Here χ_d is the quadratic character modulo d and v is a number of the auxiliary field.
- For one lift at a top place, Σ (y·log y − y) − log H ≤ a·log a − a + error, where y runs over the numbers of the lift and H is a hook product. The top places are some of a finite set of places, and at a place that is not a top place the right side is the error alone. This bound gives the part a·log a − a of the piece, and the part −a·ω stands in the main term of the first condition.
- For a Young diagram with rows of lengths λ_1, …, λ_r, λ_1!·λ_2!·…·λ_r! ≤ product of the hook lengths.

Suggested pictures. A chain of boxes whose sizes grow by one fixed step. A Young diagram with one hook marked. Two stacks of rows whose middle rows pair off, with the top row left over.

# Scene 7. Why one half (about 3 minutes)

Beats:

1. Here the video turns round and walks forwards to the goal. In the proof the total error of the station of the slope is a sum of parts, and two of them decide the result. One part carries no factor m. The other is m times an allowance, which is the amount of error that the proof grants one lift, and the allowance is itself a multiple of m.
2. According to the reader's map, in suitable units the first part is about x, the number of the first station up to which the primes run, and the second is about m times m.
3. The bound so far is for m copies of the side of the characters, by the station of the primes in classes. The proof divides the error by a multiple of m, and that gives the bound for one copy.
4. According to the reader's map, the first part is then about x divided by m, and the second is about m. More lifts thin out the first part and thicken the second. The remaining parts of the error stay at about the square root of x or below, whatever m is.
5. The larger of the two parts decides the size of the error. One part falls and the other grows as m grows, so the larger part is smallest where the two are equal. They are equal when m is the square root of x, and each of them is then about the square root of x. The square root of x is x to the power one half, and that is where the exponent comes from. According to the author, whose note says “Time to take m like √X”, this is the length of the chain.
6. This step of the proof takes as given that m lies in a range around the square root of x, and it makes no choice of m. A statement that a step takes as given is called a premise. The number m is given together with the lattices and the chains of the route, and the end of this video says where those come from.
7. In the proof the bound for one copy becomes a ceiling for the wanted characters once the prime sums of some unwanted characters are added to it. They are the unwanted characters that did not cancel at the station of the primes in classes, and the station of the auxiliary field bounded their prime sums. The exponent of the ceiling is one half plus a constant times ε, the small number of the first station. This is the ceiling that the first station asked for on its windows, and from it the claimed proof concludes, as at the first station, that no zero lies to the right of the line.

Claims. 9.1 to 9.4, 4.3 for beat 3, and the list under step 9 for beats 2, 4 and 5.

On screen:

- total error ≤ x^(C·ε)·[n_T·a_E + n_T·a_E·m²/k + m·B + m·N], for a constant C. The first term is the part without a factor m. B = 2·n·m·b·x^ε bounds the allowance, and b is the scale exp(x^ε). The letters n_T, a_E, k, n and N stand for further numbers of the proof, and premises of this step bound them.
- The division by n_T·m·b turns the four terms, in this order, into at most 2x/m, 2, 4·m·x^(9ε/8) and 2·x^(1/2 + 9ε/8), under the premises of the step, for example a_E ≤ 2·x·b and x·m ≤ k. This line is the arithmetic of the reader's map.
- x/m = m exactly when m = √x.
- The range of the premise is x^(1/2 − ε) ≤ m ≤ x^(1/2 + ε/2).
- The result is a ceiling x^(1/2 + (C + 3)·ε), with the constant C of the first line.

Suggested picture. Two curves over m, one falling like x divided by m and one rising like m, that cross at the square root of x, with the range of m shaded.

# Scene 8. How the stations fit together, and what the next parts open (about 3 minutes)

Beats:

1. Put the stations together. At the goal of the route the formal text has one single line of text, and it joins four parts.
2. Two of the four parts form the chain of two if-then steps. The first is the step of the first station. If the ceiling holds on windows, no zero lies to the right of the line. This part uses 108 declarations, which are the theorems and definitions of the formal text. The second is a step that this video calls the main inequality. If the lattices of the route and the auxiliary field meet two requirements, the ceiling holds. One requirement is on the lattices and contains the eleven conditions. The other is on the characters of the auxiliary field, and it asks among other things for the square-root size of a set of unwanted characters. The stations of the primes in classes, of the slope and of the exponent told how this goes, and the part uses 546 declarations.
3. Inside the main inequality the proof runs forwards, in another order than this video told it. At the station of the slope the conditions squeeze the slope and bound the m weighted sums over primes. At the station of the primes in classes the identity turns that into a bound for m copies of the side of the characters. At the station of the exponent the division by m gives the exponent one half for one copy, and the bound for the unwanted characters leaves the ceiling for the wanted ones.
4. The other two parts supply what the main inequality asks for. One proves that the auxiliary field exists, with its two primes and with the square-root size of the unwanted characters. The count of the primes at the station of the auxiliary field belongs to it, and it uses 3,488 declarations. The other proves that the lattices of the route exist and satisfy their conditions. The bound for one lift at the station of the chain of lifts belongs to it. So does the end of the station of the slope, where three bounds on matrices of the maps gave the second condition. The number m comes with these lattices, and this part uses 51,775 declarations.
5. Some declarations serve more than one part, so the four parts together use about 55,000 of the 800,344 declarations that the five theorems use, a little less than the four numbers add up to. Single steps took statements as given along the way, such as the four of the station of the slope and the range of m, and the four parts supply those among themselves. The four parts together take three statements as given, and this video calls them the three premises of the route. The formal text leaves none of them open. The other 745,000 or so declarations prove the three premises, and this first reading has yet to follow those branches down.
6. The three premises carry names from advanced mathematics, and this video only says the names. They are a parametrisation of the cuspidal characters of general linear groups over prime fields, a bound on lengths of Galois cohomology groups that comes from Galois representations, and a long list of statements about the objects of the route, such as its lattices and maps, one of which says that the chains of lifts exist. The part that supplies the field takes the second premise. The part that supplies the lattices takes the first and the third. It starts from the long list, and the eleven conditions of the station of the slope are among the things it proves.
7. Say what comes next. The next videos of the series go deeper, one station at a time in the order of the route. The next one is about the window of the first station, and the branches follow as they are read.
8. Close with two sentences that answer the last words of Part 2, as the very last words of the video. “The reading has begun, and its first reader was a machine. What the claimed proof needs next is people who check that reading, one station at a time.”

Claims. 1.4, 1.5, 10.1 and 10.2. The counts of beats 2, 4 and 5 and the place of each station in the four parts come from the list under step 1.

On screen:

- no zero to the right of the line ⇐ a ceiling on windows, 108 declarations.
- a ceiling on windows ⇐ the lattices of the route and the auxiliary field with two requirements, 546 declarations.
- the auxiliary field ⇐ the second premise, 3,488 declarations.
- the lattices with their conditions ⇐ the first and the third premise, 51,775 declarations.
- the four parts together, about 55,000 of 800,344 declarations. The four numbers add up to 55,917, since 1,043 declarations serve more than one part, and the other 745,000 or so prove the three premises.
- A stamp beside the heading gives the day of the counts, 24 November 2026.

Suggested picture. Four boxes. Two stand in a row and are joined by arrows that read if and then, and two stand below the second box and feed it. Each box carries its number of declarations and the stations that belong to it. Three dark branches hang below the two lower boxes, one for each premise. Behind the boxes the landscape of the formal text from the proof explorer lights the files of each part in turn.

---

# Pictures from the proof explorer

The proof explorer of the repository, in the folder `verification/explorer`, draws every file of the formal text as a dot of a landscape. A camera tour over it is recorded as a clip, as in Part 2. The file `ANIMATIONS.md` of that folder describes the tour format, and `docs/episode2/tours` of this repository holds the tours of Part 2. A tour lights one file with everything that it rests on and everything that is built on it, follows a chain of files, or shows one folder alone.

The pictures of Part 3 use the explorer in three ways.

- The opening shows the whole landscape and then draws the route as a chain of files from the summit down, one file for each station.
- Each of the scenes 2 to 7 opens with a card of its station, a still of the landscape with the file of the station lit, as the chapter cards of Part 2 do.
- The last scene lights the four parts of the route one after another, each file with everything that it rests on, and then all four against the dim rest. The four lit areas differ in size as 108, 546, 3,488 and 51,775 declarations do, and the dim rest is the picture of the 745,000.

The table gives the file of each station. A tour names a file by the last word of its name, written together, such as `ZeroFreeOfRpowWindow`.

| Station | File of the landscape | What it holds |
|---|---|---|
| Summit | Main Conclusion | the statement that carries the five theorems |
| Route as a whole | Top Plug | the step from three premises to the statement about zeros |
| A statement about zeros with a window | Zero Free Of Rpow Window | the step from a ceiling on windows to the statement about zeros |
| An auxiliary field | Pair Share | the count that finds the two primes |
| A sum over primes in classes | Ch Balance | the identity between classes and characters |
| One slope between two bounds | Ch Top | the bound from the eleven conditions |
| A chain of lifts | Numbers Link | the bound for one lift |
| The exponent one half | Lipschitz Weight And Minimum | the step from the total error to the exponent |
| Part of the main inequality | Level Gm Le On Family Scales | the step from a family with two conditions to the ceiling |
| Part that supplies the fields | Supply Chi | the auxiliary fields from the second premise |
| Part that supplies the families | Top Shape | the families of lattices with their conditions from the first and the third premise |

# Picture excerpts from online material

The video may show stills of pages that a viewer can find online, such as news, papers and comments. Each excerpt is captured on the day of the edit, shows the page as it is, and carries a caption with the source and the date. An excerpt stands behind or beside the narration and adds no statement of its own, so the narration stays the one source of what the video says about the proof.

| Scene and beat | Excerpt | What it shows |
|---|---|---|
| 1, beats 1 and 2 | headlines and comments on the claimed proof since Part 2 | that the question has moved from the announcement to the reading |
| 1, beat 4 | the list of merged pull requests of the public repository of the checkers | that files were deleted and proofs shortened |
| 1, beat 6 | the notes of the checkers, with the sentence on the run of Comparator marked | the state of the machine checks on the day of the capture |
| 2, beat 5 | the first page of a paper or a textbook page with Landau's argument | where the kind of argument comes from |
| 6, beat 3 | the author's four-page note, with the words “wins multiplicity m” marked | the quotation in its place |
| 6, beat 6 | a page that states the hook length formula for Young diagrams | the fact that the proof uses |
| 7, beat 5 | the author's note, with the words “Time to take m like √X” marked | the quotation in its place |
| 8, beat 6 | comments of mathematicians on the three subjects that the premises name | that these are known subjects of present research |

The editor checks each excerpt against two rules of the series. A sentence that an excerpt shows and that the sources of this script do not support stays out of the frame or is covered. An excerpt of a text under copyright shows a short passage with its source, for commentary.

# The map of terms

The video introduces about forty terms, and each one is tied to an earlier one. The editor shows these ties as a small graph that grows by one group of terms in each scene, so a viewer can see at any moment where a new term hangs. The table lists the ties. A later version of the proof explorer may hold the same graph, so that a deepening part can move through it on screen.

| Scene | New terms | Tied to |
|---|---|---|
| 2 | the difference, the ceiling, the window | The difference is the weighted sum over primes minus its main term. The ceiling bounds the difference from above. A window is a stretch of x on which the ceiling is asked. A zero to the right of the line would break the ceiling inside a window. |
| 3 | character, auxiliary field, the primes q and d, wanted and unwanted characters, prime sum, square-root size, candidate, the two failures | A character gives an L-function. The wanted characters lie among the characters of the auxiliary field. The field comes with q and d. Each character has a prime sum. Square-root size bounds the prime sum of an unwanted character. A candidate is a prime that may serve as q or d, and it works when it avoids the two failures. |
| 4 | classes of primes, the side of the characters, subgroup, lift, the number m | The prime sums of all characters equal a weighted sum over the primes of certain classes minus its main term. The subgroup removes characters. Each of the m lifts has its own weighted sum. The m sums minus their main terms are at least m copies of the side of the characters. |
| 5 | lattice, slope, first lattice, further lattices, map, height bound, the four conditions, bridge number, loss, total error | The slope belongs to a lattice. Each further lattice has a map into the first lattice and a height bound for it. The first condition bounds the slope of the first lattice from above and the second from below. The bridge number lies below the slopes of the further lattices, and the m sums are at most the bridge number plus a loss. |
| 6 | chain of links, space, unitary group, rank, top place, main term of a lift, interlacing, Young diagram, hook product | Each further lattice has a chain of m links through spaces with unitary groups. Each lift adds one main term, with one piece for each top place, and an error. The error bound needs interlacing and uses the hook product of a Young diagram. |
| 7 | allowance, the two parts of the error, the range for m, premise | The total error has a part without m and a part of m times an allowance. Division by a multiple of m leaves x over m and m. The range for m is a premise. The result is the ceiling of Scene 2. |
| 8 | the four parts, the main inequality, the three premises, the branches | Two parts form a chain, from a family with two conditions to the ceiling and from the ceiling to the zeros. Two parts supply the fields and the families. The four parts take the three premises as given, and the branches of the formal text prove them. |

# The day of the counts

The narrator gives counts of files and declarations as they stood on 24 November 2026, the day on which the narration was generated. The formal text is still being changed by the people who check it, and the graph of its declarations is still being corrected, so every such count holds for one day. The picture therefore shows each count as the narrator says it, and a stamp on the picture gives the day, 24 November 2026. The credits have a block that says the same. Marko decided this on 25 November 2026, after a first version of the cut had shown later counts beside the spoken ones.

The first later count was made a day after the narration. The exact graph of declarations now follows a structure or an inductive type to its constructors, as Lean's own trace of axioms does, so a theorem that takes a structure as a premise also rests on the definitions inside the fields of that structure. The table gives the counts of 25 November 2026 by `verification/strategy/cone.py` of the proof repository, beside the counts in the video.

| What the narration counts | In the video, 24 November | Counted on 25 November |
|---|---|---|
| The first step, a ceiling on windows gives the zeros | 108 | 110 |
| The main inequality | 546 | 1,608 |
| The part that supplies the auxiliary field | 3,488 | 3,490 |
| The part that supplies the lattices | 51,775 | 53,837 |
| The four parts together | about 55,000 | 56,936 |
| The declarations that the five theorems use | 800,344 | 800,348 |
| The declarations that prove the three premises | about 745,000 | 743,412 |

The share of 95.7 % holds for both days. The four parts keep their stations in the later count.

# Choices behind this plan

- The video says how the stations fit together, because a listener of the first round could not tell whether the steps form a chain or are gathered at the end. Scene 1 says that the route is a chain of if-then steps told backwards, the scenes of the auxiliary field and of the slope say what they hand on, and Scene 8 gives the four parts that the top of the route joins, with the number of declarations behind each.
- NotebookLM chooses the voice of each generation and offers no setting for it, so a round takes each half several times until two takes share a voice. The chosen pair has the low voice in both halves, the first half of round v3 and the second half of round v4. An interlude of about six seconds gives a pause for breath at the seam and names the fourth station.
- The narration is generated in two halves, because one generation gives about ten minutes. The seam lies between Scenes 4 and 5, where the question about zeros has become a question about m sums over primes. The source of the second half repeats what the first half established, as a list for the writer.
- The narration names mathematical objects and relations in plain words, and the formulas stand on the screen. The names of the program code stay in the list of claims and in the table of explorer pictures. The number that lies between the slopes of the lattices and the sums over primes has no opened meaning in the reading, so the video gives it a name of its own, the bridge number, and says so.
- Scene 1 and Scene 8 tell facts about the formal text that Part 2 did not have, namely how the text has shrunk, how much of it the result uses, how many theorems repeat another one, and how thin the route is beside the branches that supply its premises.
- The outside check of the list of claims by a model of another maker is done, and the list says how many of its findings held. A row that a later check changes is changed in the list first and in this script after it.
- The sentence on the state of the machine checks in Scene 1 carries a date. It is read again from the notes of the checkers on the day of each generation round.
- Scene 8 names the next part, the window of the first station. The deepening parts follow the stations in the order of the route, and a branch gets its part when it has been read.
- The video has no clips of people speaking. It may show picture excerpts of news, papers, comments and other online material, each with its source and its date in a caption. The section on picture excerpts lists the places.
- The video takes no framing from the independent note by Robin Zhang, such as the reason why periods enter the proof at all. Such a sentence belongs to a deepening part. It is first compared with the formal text, then enters the list of claims, and the narration names the note as its source.
