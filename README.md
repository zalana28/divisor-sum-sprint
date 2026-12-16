# Divisor Sum Sprint
[![make.fun](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/zalana28/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/zalana28/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Entry for the make.fun bounty [Divisor Sum Sprint: Fastest Python](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3).

`main.py` (Python 3.13, standard library only) reads the test file in
`/input` — N, then N integers X with 2 <= X <= 2^62-1 — and writes
sigma(X), the sum of all positive divisors of X, one per line to
`/output/<id>.out`. With no `/input` file it reads stdin and writes
stdout, for local testing.

Method: one gcd against the primorial of the primes up to 47 tells
whether any small factor is present; those primes are then divided out
with their exponents. Primality of what remains is decided by the
deterministic seven-base Miller-Rabin test valid below 2^64, perfect
squares are split by integer square root, and other composites are
split with Pollard's rho in Brent's form (batched gcd every 128 steps,
fixed starts and constants, so both graded runs write identical
bytes). Sigma is the product over prime powers of
1 + p + ... + p^e, computed in exact integer arithmetic, and repeated
inputs are answered from a cache.

```sh
printf '3\n12\n999999937\n1000000016000000063\n' | python3 main.py
# 28
# 999999938
# 1000000018000000080
```

All four public examples in the kit reproduce byte for byte
(62-134 ms per run locally, against the 1.4 s cap).
