> **Moved.** This artifact is now maintained in [`Matthew-Eucaristo/math-problems`](https://github.com/Matthew-Eucaristo/math-problems/tree/main/problems/esi-set-interval-graphs-poly). This repository is retained as a read-only historical snapshot; corrections, verification updates, issues, and pull requests should use the consolidated repository.

# Polynomial-Time Algorithm for Externally Supported Independence on Interval Graphs (`arXiv:2611.28073`)

Complete affirmative resolution of the **Open Question** of Dragana Božović, Tanja Dravec, and Aleksander Kelenc, *Externally supported independence in split and proper interval graphs* ([arXiv:2611.28073](https://arxiv.org/abs/2611.28073), November 2026).

## Main Result

An **externally supported independent set (ESI-set)** in a graph $G = (V, E)$ is an independent set $B \subseteq V$ such that every vertex in $N(B)$ has at least one neighbor in $V \setminus N[B]$. The paper `arXiv:2611.28073` proved that **ESI Set** is $\mathsf{NP}$-complete on split graphs and solvable in $O(n)$ time on proper interval graphs, and asked:
> *Is the **ESI Set** problem solvable in polynomial time on interval graphs?*

We prove **Theorem 1:** The maximum (and maximum-weight) **ESI Set** problem on interval graphs is solvable in **$O(n^4)$ time and $O(n^3)$ space** by dynamic programming over an interval representation.

The key structural reduction uses two exact domination-sufficiency lemmas for an independent set $B = \{v_1, \dots, v_k\}$ ordered left-to-right ($a_{v_1} < b_{v_1} < \dots < a_{v_k} < b_{v_k}$):
1. **Past-Support Sufficiency:** A neighbor $w \in N(v_i)$ is dominated by the union of earlier gap sets $S_0 \cup \dots \cup S_{i-1}$ if and only if $a_w < \max\{b_u : u \in S_0 \cup \dots \cup S_{i-1}\}$.
2. **Future-Support Sufficiency:** All currently undominated vertices $w \in N(\{v_1, \dots, v_i\})$ are dominated by the future gap sets $S_i \cup \dots \cup S_k$ if and only if the single vertex with minimum right endpoint $r = \min b_w$ is dominated by $S_i \cup \dots \cup S_k$.

Thus the DP state $(v, r, p)$ has $O(n^3)$ states, and after $O(n^3)$ preprocessing each of the $O(n)$ transitions per state takes $O(1)$ time, yielding $O(n^4)$ total time.

## Proof vs. Computation

- **Analytic proof** of Theorem 1 (correctness, optimality, and $O(n^4)$ complexity) is completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) implements the exact $O(n^4)$ DP (with $O(n^3)$ preprocessing and explicit optimal ESI-set reconstruction) and verifies exact agreement against exhaustive $2^n$ brute force on $500$ random interval graphs ($3 \le n \le 12$), including non-proper interval graphs with deeply nested intervals and boundary cases.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```
