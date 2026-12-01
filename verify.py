#!/usr/bin/env python3
"""Independent verification for the Open Question of arXiv:2611.28073."""

import random


def is_valid_esi(intervals: list[tuple[int, int]], B: list[int]) -> bool:
    n = len(intervals)
    B_set = set(B)
    adj = [set() for _ in range(n)]
    for i in range(n):
        a1, b1 = intervals[i]
        for j in range(i + 1, n):
            a2, b2 = intervals[j]
            if a1 < b2 and a2 < b1:
                adj[i].add(j)
                adj[j].add(i)
    for u in B_set:
        if adj[u] & B_set:
            return False
    N_B = set().union(*(adj[u] for u in B_set)) - B_set if B_set else set()
    S = set(range(n)) - B_set - N_B
    return all(bool(adj[w] & S) for w in N_B)


def esi_bruteforce(intervals: list[tuple[int, int]]) -> int:
    n = len(intervals)
    adj = [0] * n
    for i in range(n):
        a1, b1 = intervals[i]
        for j in range(i + 1, n):
            a2, b2 = intervals[j]
            if a1 < b2 and a2 < b1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    best = 0
    full = (1 << n) - 1
    for mask in range(1, 1 << n):
        ok = True
        nb_B = 0
        for i in range(n):
            if (mask >> i) & 1:
                if adj[i] & mask:
                    ok = False
                    break
                nb_B |= adj[i]
        if not ok:
            continue
        N_B = nb_B & ~mask
        S = full & ~(mask | N_B)
        for w in range(n):
            if (N_B >> w) & 1 and (adj[w] & S) == 0:
                ok = False
                break
        if ok:
            best = max(best, mask.bit_count())
    return best


def esi_dp(intervals: list[tuple[int, int]]) -> tuple[int, list[int]]:
    """Exact O(n^4)-time, O(n^3)-space DP with witness reconstruction."""
    n = len(intervals)
    INF = 10**9
    NEG = -10**9
    adj = [[] for _ in range(n)]
    for i in range(n):
        a1, b1 = intervals[i]
        for j in range(n):
            if i != j and a1 < intervals[j][1] and intervals[j][0] < b1:
                adj[i].append(j)
    order = sorted(range(n), key=lambda i: intervals[i][0])

    # O(n^3) preprocessing: gap L/R tables
    def gap_LR(lo: int, hi: int) -> tuple[int, int]:
        L, R = INF, NEG
        for a, b in intervals:
            if lo < a and b < hi:
                if a < L:
                    L = a
                if b > R:
                    R = b
        return L, R

    R_init = [gap_LR(NEG, intervals[v][0])[1] for v in range(n)]
    L_fin = [gap_LR(intervals[v][1], INF)[0] for v in range(n)]
    gap_pair: dict[tuple[int, int], tuple[int, int]] = {}
    for v in range(n):
        for v2 in range(n):
            if intervals[v2][0] > intervals[v][1]:
                gap_pair[(v, v2)] = gap_LR(intervals[v][1], intervals[v2][0])

    p_vals = [NEG] + [intervals[u][1] for u in range(n)]
    min_undom: dict[tuple[int, int], int] = {}
    for v in range(n):
        for p in p_vals:
            mu = INF
            for w in adj[v]:
                if intervals[w][0] >= p and intervals[w][1] < mu:
                    mu = intervals[w][1]
            min_undom[(v, p)] = mu

    dp: dict[tuple[int, int, int], int] = {}
    parent: dict[tuple[int, int, int], tuple[int, int, int] | None] = {}
    for v in order:
        p0 = R_init[v]
        r0 = min_undom[(v, p0)]
        st = (v, r0, p0)
        if dp.get(st, 0) < 1:
            dp[st] = 1
            parent[st] = None

    best_val = 0
    best_st = None
    for v in order:
        cur_states = [(r, p, val) for (vv, r, p), val in list(dp.items()) if vv == v]
        if not cur_states:
            continue
        Lf = L_fin[v]
        for r, p, val in cur_states:
            if (r == INF or r > Lf) and val > best_val:
                best_val = val
                best_st = (v, r, p)
        bv = intervals[v][1]
        for v2 in order:
            av2 = intervals[v2][0]
            if av2 <= bv:
                continue
            Lg, Rg = gap_pair[(v, v2)]
            for r, p, val in cur_states:
                p_new = p if p >= Rg else Rg
                if r == INF or r > Lg:
                    r_carry = INF
                elif r <= av2:
                    continue
                else:
                    r_carry = r
                mu = min_undom[(v2, p_new)]
                r_new = r_carry if r_carry <= mu else mu
                st2 = (v2, r_new, p_new)
                if val + 1 > dp.get(st2, 0):
                    dp[st2] = val + 1
                    parent[st2] = (v, r, p)

    witness: list[int] = []
    cur = best_st
    while cur is not None:
        witness.append(cur[0])
        cur = parent[cur]
    witness.reverse()
    return best_val, witness


def main() -> None:
    rng = random.Random(202611)
    for trial in range(500):
        n = rng.randint(3, 12)
        pts = list(range(2 * n))
        rng.shuffle(pts)
        intervals = [
            (min(pts[2 * i], pts[2 * i + 1]), max(pts[2 * i], pts[2 * i + 1]))
            for i in range(n)
        ]
        bf = esi_bruteforce(intervals)
        val, witness = esi_dp(intervals)
        assert val == bf, f"Mismatch on trial {trial}: dp={val}, bf={bf}"
        assert len(witness) == val and is_valid_esi(intervals, witness)
    print("[OK] Verified O(n^4) DP + witness reconstruction against exact brute force on 500 random interval graphs (n=3..12).")


if __name__ == "__main__":
    main()
