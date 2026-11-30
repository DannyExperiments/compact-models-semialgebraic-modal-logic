# Q3757 companion: a single compact truncation preserves the logic and the homotopy type

This strengthens the compact-double proof for [Kreuzer's question after Corollary 5.65, thesis p. 79](https://eprints.illc.uva.nl/id/eprint/2416/1/MoL-2026-04.text.pdf#page=83). The exact result is that a sufficiently large radial truncation of any closed semialgebraic space is a compact semialgebraic strong deformation retract having the same semialgebraic modal logic. It follows that every locally closed semialgebraic set has the same semialgebraic modal logic and homotopy type as a single compact polyhedron. The homotopy assertion is as ordinary spaces (indeed the constructions give a semialgebraic homotopy equivalence).

## Closed spaces

Let X⊂ℝ^n be closed semialgebraic and r(x)=||x||². For bounded X use X itself. Otherwise, by [Hardt's local-triviality theorem](https://www.jstor.org/stable/2374240), over some terminal interval (r₀,∞), the map r identifies this tail semialgebraically with F×(r₀,∞), where r is the second coordinate. Choose r₀<a<R and K={x∈X:r(x)≤R}; K is compact.

1. **Fold.** Fix K pointwise and send a tail point (z,t), t>R, to (z,a+(R−a)/(1+t−R)). This is a semialgebraic map X→K, continuous by pasting at t=R. On t>R it maps homeomorphically to the open band a<t<R in K. For any relatively open O⊂X its image is the union of the relatively open set O∩K and the relatively open image of O∩{r>R}. Hence the fold is a continuous open surjection. For such a map p, p^{-1}(cl S)=cl(p^{-1}S), by continuity and openness; preimages are semialgebraic. This embeds the closure algebra of K into that of X and shows Log(X)⊆Log(K).
2. **Compress.** Fix r≤a, and send (z,t) with t>a to (z,a+(R−a)(t−a)/(1+t−a)). This is a semialgebraic homeomorphism onto the relatively open subspace K∩{r<R}, by the strict continuous increase from a to R. Restriction to a relatively open subspace commutes with relative closure and with Boolean operations. It is surjective on semialgebraic subsets, since every such subset of the open subspace is semialgebraic in K. Thus Log(K)⊆Log(X).
3. **Retract.** Separately, fix K pointwise and send (z,t) for t≥R to (z,(1−s)t+sR) at time s∈[0,1]. This is a semialgebraic homotopy by continuity at the seam. At s=1 its image is K. It is a strong deformation retraction; it need not be an open map.

Here Log denotes validity of the closure language under semialgebraic valuations. By [Kreuzer Theorem 5.59, thesis p. 74](https://eprints.illc.uva.nl/id/eprint/2416/1/MoL-2026-04.text.pdf#page=78), a semialgebraic triangulation of K has the same logic with polyhedral valuations. Its underlying polyhedron is homeomorphic to K, so it supplies both conclusions simultaneously.

## Locally closed spaces

For locally closed Z⊂ℝ^n let A=cl(Z)∖Z, which is closed semialgebraic. If A=∅ then Z is closed. Otherwise the map z↦(z,1/dist(z,A)) is a semialgebraic homeomorphism onto a closed subset of ℝ^{n+1}: the distance is continuous and semialgebraic, and a convergent point of the graph cannot project to A because the second coordinate would diverge. This is the classical [Delfs–Knebusch closed embedding, Proposition 3.4, printed p. 61/PDF p. 16](https://msp.org/pjm/1984/114-1/pjm-v114-n1-p03-s.pdf#page=16). Apply the closed case to the graph. Pulling back a truncation gives a compact semialgebraic strong deformation retract within Z itself.

## Literature and scope

The [thesis repository](https://eprints.illc.uva.nl/id/eprint/2416/) identifies the version examined as published. Its proof of Theorem 5.64 for ℝ^n already folds the Euclidean exterior into a ball by inversion; credit this direct precursor. The radial fold and compression here use the general semialgebraic end product, not a spherical cross-section or an inversion sending X outside itself. Hardt's theorem and the closed embedding are classical. The deformation retraction is the standard radial clamp in product coordinates. The companion records how these tools give equality of logics for the same compact model that preserves homotopy, including locally closed spaces. No new tally entry, priority certification, or independent review is claimed.
