# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/sore-gustian/makefun-big-numbers-divisor/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/sore-gustian/makefun-big-numbers-divisor/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

This program prints the exact sum of all positive divisors for up to 128 integers up to 2^62 - 1, reading `/input/<id>.in` and writing `/output/<id>.out`. It factorises each number and multiplies the geometric series of every prime power, so answers stay exact even when the sum passes 2^64.

Small primes are stripped first; a remainder whose square root falls below the next trial prime is prime on the spot. Larger remainders face a deterministic Miller-Rabin test exact below 2^64, a square check, a short Fermat search for close semiprime factors, and finally Pollard's rho in Brent's form with batched gcds and per-attempt parameters, since some inputs defeat `x^2 + 1` from 2. Duplicates are cached. The single standard-library `main.py` (Python 3.13) passed every public kit example and brute-force checks on small values. Built for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063).
