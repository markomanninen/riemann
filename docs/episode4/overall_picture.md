# Part 4, the opening overall picture of the condensed edition

Part 4 opens with an overall picture of the formal text as it stands on the day of scripting. The parts follow the condensed edition alone and make no reference to the earlier text, by Marko's rule of 1 December 2026. This document gives the matter of that opening with the figures of 1 December 2026, read at the commit 8babfc73ee3 of upstream main. The figures are read again on the day of scripting from `verification/UPSTREAM-STATUS.md` of the riemann-hypothesis repository, and every figure on the screen carries its date.

The sources are `verification/strategy/new-edition/route.md`, which places the six stations on the condensed edition, `verification/strategy/new-edition/station-1.md`, and the reading guide `GUIDE.md` of upstream.

## What the opening says

1. The formal text is a Lean proof of the generalized Riemann hypothesis for Dirichlet L-functions and of four consequences. On 1 December 2026 it has 806 Lean files with 483,282 lines. Of these, 501 files in the folder `Lib` hold background results that the reading guide classes as known, and 303 files in the folder `New` hold the argument.
2. The argument runs through the same six stations that Part 3 drew, in the same order, and the route map stays in the corner.
3. The argument in one chain, from the top down, is this.
   - No Dirichlet L-function vanishes to the right of the line re s = 1/2 (`grh`).
   - That follows from a one-sided bound for a remainder R(x) of a weighted sum over the prime powers of one residue class, for all large x.
   - The bound comes from comparing two bounds for one quantity, the covolume of a lattice corrected by its index. The main amounts of the two bounds cancel, and what is left bounds m times the remainder.
   - The upper bound comes from a chain of m lifts of modular forms, and the lower bound from a determinant of that chain and a twist for each prime.
   - The number m is chosen near √x, and the term that is left falls like 1/m. That gives a remainder of size about x^(−1/2) and with it the line 1/2.
4. The weight of the argument lies in station 4, the lower bound. The table below shows it.

## The six stations in the condensed edition

The numbers, pictograms and colours stay as in Part 3. The names are those of the condensed edition, and the plan of the parts in `docs/series_plan.md` uses them.

| Station | Name in the condensed edition | What it claims | Where it lies |
|---|---|---|---|
| 1 | zeros from a one-sided bound | a bound R(x) ≤ C·x^(−1/2 + ε) for all large x, for every ε > 0, gives no zeros to the right of 1/2, by Landau's lemma and a choice of the prime d | `New/Reduction/Zeros`, `New/Reduction/OneSidedBound` |
| 2 | an auxiliary field built on one prime | a prime d whose quadratic twists have no zero in a given box, chosen by a zero-density count, and the field E = K(ζ) over K = ℚ(√−d) | `Lib/Analytic/QuadraticTwist`, `New/Reduction/Data` |
| 3 | from the places of the field to primes in one class | the prime sums at the a-places of E add up to m times the remainder R (`totalRemainder_eq`) | `New/Reduction/PrimeSums` |
| 4 | one covolume between two bounds | the covolume with twice the index lies between Theorem C below and Theorems A and B above (`star_inequality`) | `New/Reduction/MainInequality`, `New/Spanning`, `New/Determinant`, `New/OneLift`, `New/Congruences`, `New/Appendix` |
| 5 | a chain of lifts | the composite of m theta lifts is short and divisible, Theorem A | `New/Derivatives`, `New/UpperBound` |
| 6 | the exponent one half | m near √x leaves one term (log b)⁶/m, which gives the exponent −1/2 + 6ε | `New/Reduction/Data/Existence`, `Data.primeRemainder_le` |

## Where the weight lies

Lines of the Lean files in the folders of `New` on 1 December 2026, grouped by station. The folder `New/Reduction` serves stations 1, 2, 3, 4 and 6 together.

| Stations | Folders | Files | Lines | Share of the lines of `New` |
|---|---|---:|---:|---:|
| 1, 2, 3 and 6, with the main inequality of 4 | `Reduction` | 17 | 5,973 | 3 % |
| 5, the chain of lifts | `Derivatives`, `UpperBound` | 77 | 48,028 | 25 % |
| 4, the lower bound and the spanning | `Spanning`, `Determinant`, `OneLift`, `Congruences`, `Appendix` | 208 | 138,217 | 72 % |
| all | `New` | 303 | 192,218 | 100 % |

A picture can show the route map with each station sized by its share, so that station 4 stands out as the largest. Station 1, which Part 4 deepens, lies in the smallest share. Its reading opened ten files of `Reduction`, `New/Main.lean` and `Lib` with about 2,200 lines, three of them by statement only.

## Open points before scripting

- The plan of the parts gives station 4 one part. With 72 % of the argument it likely needs two, which is a decision for Marko when Part 6 is planned.
- The reason why m is taken near √x and not larger was found on 2 December 2026 and is recorded in `verification/strategy/new-edition/route.md`. The main inequality divides the error by m, while the loss of divisibility at the level N grows like m², since the loss per dimension and log N are both proportional to m. That loss must stay below f·x·b times powers of log b, which allows m up to about √x. The opening can say that m near √x gives the exponent, and Part 8 derives the balance.
- The station names above are proposals from the readings. They go into the picture script only after Marko has seen them.
