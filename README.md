# A counterexample to Kok's 2024 Conjecture 1

A five-vertex counterexample to Conjecture 1 in Johan Kok's paper *Note: Certain bounds in respect of upper deg-centric graphs* (2024).

## Conjecture

For distinct graphs G and H, the conjecture asserts that $e(G)<e(H)$ implies $e(H_{ud})\le e(G_{ud})$.

The upper deg-centric transformation joins distinct vertices u and v whenever their distance in the original graph is at least the smaller of their degrees.

## Counterexample

| Graph | Original edges | Transformed edges |
| --- | ---: | ---: |
| Complete bipartite graph K₂,₃ | 6 | 3 |
| K₄ with one additional pendant vertex | 7 | 4 |

In the first graph, precisely the three pairs within the degree-two part qualify. In the second graph, precisely the four pairs incident to the leaf qualify. Thus 6 < 7 but 4 > 3, contradicting the conjecture.

Both graphs are connected, simple and have five vertices.

## Reproducibility

Run `python verify.py` using Python 3 (standard library only). Exhaustive enumeration of connected labelled simple graphs of orders 2 through 5 confirms that five is the minimum order for an equal-order counterexample.

See [proof.md](proof.md) for the full argument and [references.bib](references.bib) for bibliographic data.

## Status

Counterexample documented on 7 December 2026. No claim of established publication priority is made. This repository is not a peer-reviewed publication.

## Reference

Johan Kok, “Note: Certain bounds in respect of upper deg-centric graphs,” *Open Journal of Discrete Applied Mathematics*, 7(2), 1–6 (2024), Conjecture 1, Section 5, p. 5. https://doi.org/10.30538/psrp-odam2024.0097
