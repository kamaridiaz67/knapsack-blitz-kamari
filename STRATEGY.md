# Strategy — "0/1 Knapsack Blitz: Fastest Solver Wins"

- Exactness first: every path (weight DP, meet-in-the-middle, branch-and-bound) returns the proven optimum — approximate answers fail the hidden suites outright, so no heuristic is ever returned.
- Adaptive method: the solver picks its algorithm from the instance shape (N·W, N), so small dense cases get the fast flat-list DP while large sparse cases get meet-in-the-middle or branch-and-bound instead of one slow method for everything.
- Cheap wins up front: zero-weight positive items are banked immediately and dominated items dropped before any heavy work, which shrinks most hidden cases before the clock matters.
- Speed where it counts: localised variables in the DP inner loop, a greedy lower bound plus fractional-knapsack upper bound to prune the search, and no imports beyond `sys`/`bisect`.
