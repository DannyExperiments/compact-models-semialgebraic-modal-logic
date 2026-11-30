# Q3757: every closed semialgebraic set has the logic of a compact polyhedron

**Source and scope.** Simon Kreuzer, *Modal Logics of Tame Topologies*, ILLC MoL-2026-04, printed p. 79 (PDF page 83), after Corollary 5.65: “Is there a closed semialgebraic set whose semialgebraic logic is not polyhedral?” [Published thesis, exact page](https://eprints.illc.uva.nl/id/eprint/2416/1/MoL-2026-04.text.pdf#page=83). The modality is relative topological closure. Variables range over semialgebraic subsets on the first space and over Boolean combinations of linear inequalities on a compact polyhedron.

**Answer: no.** A compact semialgebraic double of a sufficiently large radial truncation has exactly the same pointed semialgebraic neighborhood types, and hence exactly the same semialgebraic logic.

## 1. Local transfer

Let O be a relatively open semialgebraic subset of a semialgebraic space X. Restriction of a valuation to O commutes with interpreting every modal formula. For Boolean operations this is immediate; for closure it is the identity
```
O ∩ cl_X(S) = cl_O(O ∩ S).
```
Conversely any semialgebraic valuation on O extends to X, for example by making each variable false outside O. Thus a pointed semialgebraic homeomorphism between open neighborhoods transfers refutations at their base points in both directions. In particular, two spaces have the same semialgebraic logic if each point of each has a pointed semialgebraic open neighborhood isomorphic to one at a point of the other space. Matching point choices may vary with the base point, but not with the formula.

## 2. Radial product at large radii

Let X⊆ℝ^n be closed and semialgebraic. If it is bounded then it is compact and Kreuzer's Theorem 5.59 directly applies. The empty case is covered by the empty polyhedron. Otherwise use the squared norm r(x)=||x||². The [Hardt semialgebraic local-triviality theorem](https://www.jstor.org/stable/2374240) gives a finite partition of the real radius line into semialgebraic pieces over which r is semialgebraically trivial. The final ray (R₀,∞) can be taken to lie in one such piece. Thus there is a semialgebraic homeomorphism
```
H: F × (R₀,∞) → X ∩ {r>R₀},     r(H(u,s))=s
```
where F is identified with any fiber on that ray. The fibers are compact since X is closed. Choose R>max(R₀,0), and choose ε>0 with R−ε>R₀.

## 3. Double a truncation while preserving neighborhoods

Define a compact semialgebraic set in ℝ^{n+1} by
```
Y = { (x,t) : x∈X,  t²=R−r(x) }.
```
The two sheets over r<R are graphs of ±√(R−r(x)), and projection from either open sheet is a semialgebraic homeomorphism to the relatively open subset X∩{r<R}.

At every seam point t=0 there is a relatively open collar with an explicit chart
```
F × (−√ε,√ε) → Y ∩ {|t|<√ε},
(u,t) ↦ (H(u,R−t²),t).
```
This is a semialgebraic homeomorphism because its inverse keeps t and takes the first coordinate of H^{-1}(x). The formula works at t=0 and on both sides, regardless of singularities of the compact link F. Using H on X gives a pointed isomorphism from this collar at (H(u,R),0) to an open product neighborhood at H(u,R) in X, by translating the second coordinate of the product and shrinking the interval if desired. Equally, for every H(u,s) with s≥R in X, translate the radius coordinate to obtain a pointed isomorphism to a seam neighborhood at (H(u,R),0). There are no other point types: r<R in X is modeled by either sheet, and all off-seam points of Y project to open neighborhoods in X. Section 1 now gives equality of the semialgebraic logics of X and Y.

Lastly, [Kreuzer, Theorem 5.59](https://eprints.illc.uva.nl/id/eprint/2416/1/MoL-2026-04.text.pdf) gives equality of the semialgebraic logic of the compact semialgebraic set Y and the polyhedral logic of a compact polyhedron P triangulating Y. This last theorem handles the change of valuation class: one cannot simply push all semialgebraic valuations through a fixed triangulating map and presume that they become polyhedral. Combining the two equalities resolves the stated question.

## Prior-art and version check (29 November 2026)

The [institutional repository](https://eprints.illc.uva.nl/id/eprint/2416/) identifies this as the published version; author, thesis-title and problem-specific searches did not locate a newer edition or an explicit resolution. The original compact theorem uses a triangulation of compacta, so it does not directly compare a noncompact space with a compact one. Adjacent Theorem 5.64/Corollary 5.65 handle Euclidean space by a ball and a radial folding; they do not treat a general link or prove both local matchings for arbitrary closed semialgebraic X. Hardt's theorem supplies the large-radius product, not a logical statement or a compact model by itself. In particular merely truncating introduces a half-collar at a new boundary and does not establish the needed comparison. The extra step here is to double the truncation and explicitly match the full two-sided collar to the original product at infinity. Targeted searches for such a compactification or doubling in semialgebraic modal logic found no documented proof of this question. The construction uses standard tools; this check is not a certification of priority or peer review.
