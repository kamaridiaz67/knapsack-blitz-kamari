# knapsack-blitz-kamari

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/kamaridiaz67/knapsack-blitz-kamari/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/kamaridiaz67/knapsack-blitz-kamari/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

One exact, fastest Python 3.13 program for the 0/1 knapsack problem — standard library only, stdin/stdout — for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty ($2 in USDC).

## Run it

```sh
printf '1\n3 50\n10 60\n20 100\n30 120\n' | python3 main.py
# 220
```

## Method

Adaptive exact solver: weight DP for small N·W, meet-in-the-middle for N ≤ 36, and branch-and-bound with a fractional-knapsack upper bound otherwise. Zero-weight positive items are always taken; non-positive and overweight items are dropped first.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
