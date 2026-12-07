# Proof of the counterexample

Let G and H be connected simple graphs. Write e(X) for the edge count of X, and define X_ud on the same vertex set, joining distinct vertices u,v if and only if d_X(u,v) ≥ min(deg_X(u), deg_X(v)).

Conjecture 1 in Kok (2024) asserts that e(G) < e(H) implies e(H_ud) ≤ e(G_ud).

## Graph G

Take G = K₂,₃, with parts A = {0,1} and B = {2,3,4}. Its six edges are all cross-part pairs. Vertices in A have degree 3; vertices in B have degree 2.

* Each of the three unordered pairs in B has distance 2 and qualifies.
* The single pair in A has distance 2, less than degree 3, and fails.
* All six cross-part pairs have distance 1, less than both endpoint degrees, and fail.

These exhaust all ten unordered pairs. Hence G_ud is a triangle and two isolated vertices, with exactly three edges.

## Graph H

Take H to be the complete graph on {0,1,2,3} with one additional edge {0,4}. Its edge count is seven. Vertex 4 has degree 1; vertex 0 has degree 4; vertices 1,2,3 have degree 3.

* All four pairs containing vertex 4 qualify, since each distance is at least 1.
* All six pairs within the clique have distance 1, strictly below both endpoint degrees, and fail.

These exhaust all ten unordered pairs. Hence H_ud is a four-leaf star, with exactly four edges.

## Contradiction

We have e(G)=6<7=e(H), but e(H_ud)=4>3=e(G_ud). Therefore Conjecture 1 is false. □

## Computational minimality

The accompanying Python script enumerates every subset of the possible unordered edges for each order n=2,3,4,5, discards disconnected graphs, and computes the transformed edge count via breadth-first search. For each original edge count k, it records the set of possible transformed edge counts. A violation exists exactly when the minimum transformed count at some k is smaller than the maximum transformed count at some larger original edge count.

The connected labelled graph counts are 1, 4, 38 and 728 respectively. A violation occurs only at order five. Order one cannot contain two graphs with different edge counts. Thus five is the smallest order for connected simple graphs of equal order. This minimality assertion is computational; the disproof above is independent of the enumeration.
