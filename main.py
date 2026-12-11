#!/usr/bin/env python3
"""0/1 Knapsack Blitz - fastest exact Python solver.

Reads a batch of 0/1 knapsack instances from stdin, writes one line per
case to stdout: the maximum achievable total value within capacity W.

Input format:
    T                number of cases
    N W              per case, then N lines of "weight value"

Method (exact, standard library only):
  - items with weight 0 and positive value are always taken;
    non-positive values and items heavier than W are dropped.
  - small N*W: classic weight DP with a flat list (fast inner loop).
  - N <= 36: meet-in-the-middle on sorted halves.
  - otherwise: branch-and-bound over items sorted by value density,
    with a fractional-knapsack upper bound and a greedy lower bound.
All three paths return the exact optimum.
"""

import sys


def _dp_weight(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        # descending scan, localised for speed
        for c in range(W, w - 1, -1):
            nv = dp[c - w] + v
            if nv > dp[c]:
                dp[c] = nv
    return dp[W]


def _meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    left, right = items[:half], items[half:]

    def subsets(part):
        out = [(0, 0)]
        for w, v in part:
            out += [(sw + w, sv + v) for sw, sv in out if sw + w <= W]
        # keep only Pareto-optimal (weight asc, value strictly increasing)
        out.sort()
        best = []
        mv = -1
        for sw, sv in out:
            if sv > mv:
                best.append((sw, sv))
                mv = sv
        return best

    L = subsets(left)
    R = subsets(right)
    rw = [x[0] for x in R]
    rv = [x[1] for x in R]
    import bisect
    ans = 0
    for sw, sv in L:
        i = bisect.bisect_right(rw, W - sw) - 1
        if i >= 0 and sv + rv[i] > ans:
            ans = sv + rv[i]
    return ans


def _branch_bound(items, W):
    # items sorted by value density, descending
    items = sorted(items, key=lambda x: x[1] / x[0], reverse=True)
    n = len(items)
    # greedy lower bound
    cap, best = W, 0
    for w, v in items:
        if w <= cap:
            cap -= w
            best += v
    # suffix value sums for a cheap bound
    suf = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf[i] = suf[i + 1] + items[i][1]

    # iterative DFS with fractional-knapsack bound
    stack = [(0, W, 0)]  # (index, remaining capacity, value so far)
    while stack:
        i, rem, val = stack.pop()
        if val + suf[i] <= best:
            continue
        if i == n:
            if val > best:
                best = val
            continue
        # fractional bound from i
        bound, c = val, rem
        for j in range(i, n):
            wj, vj = items[j]
            if wj <= c:
                bound += vj
                c -= wj
            else:
                bound += vj * c / wj
                break
        if bound <= best:
            continue
        w, v = items[i]
        if w <= rem:
            stack.append((i + 1, rem - w, val + v))
        stack.append((i + 1, rem, val))
    return best


def solve_one(items, W):
    free = 0
    kept = []
    for w, v in items:
        if v <= 0:
            continue
        if w == 0:
            free += v
        elif w <= W:
            kept.append((w, v))
    if not kept or W <= 0:
        return free
    n = len(kept)
    if n * W <= 3_000_000:
        return free + _dp_weight(kept, W)
    if n <= 36:
        return free + _meet_in_middle(kept, W)
    return free + _branch_bound(kept, W)


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        W = next(it)
        items = [(next(it), next(it)) for _ in range(n)]
        out.append(str(solve_one(items, W)))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    solve()
# Revision 2: solver stays exact, stdlib only, adaptive DP / meet-in-the-middle / branch-and-bound.
