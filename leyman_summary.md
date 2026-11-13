# A plain-language summary

**The Riemann Hypothesis is still unsolved, and nothing in this repository solves it.** The previous, much longer layman's guide made claims that the project later retracted; it is archived in [`research/archive/leyman_summary_legacy.md`](research/archive/leyman_summary_legacy.md) for the record.

## What the project found

The Riemann Hypothesis (RH) has many equivalent forms. One, found by Guy Robin in 1984, is about whole numbers: RH is true exactly when the sum of the divisors of every whole number n larger than 5040 stays below a specific bound, $e^\gamma\, n \log\log n$.

Nobody can check every n. People have checked enormous ranges by computer: up to numbers with about 13 trillion digits (Morrill and Platt, 2021). They have also proved the bound holds for special families. An example is numbers not divisible by any 21st power of a prime (Axler, 2023).

This project's candidate result (Paper 18, not yet checked by outside experts) uses the fact that the first 12 trillion zeros of the zeta function are known to lie on the critical line. From that fact it shows Robin's bound holds:
- for every number with up to about $1.15 \times 10^{22}$ digits;
- for every number not divisible by any 41st power of a prime;
- within a factor $1 + 10^{-13}$ for every number at all.

These are statements about finite ranges or special families. They do not prove RH, and the project's own analysis shows this method cannot reach RH. Pushing it further needs more zeros to be verified first.

## What was tried and did not work

Many approaches to RH itself were tried and failed. Each failure, with the reason, is recorded in [`NEGATIVE_RESULTS.md`](NEGATIVE_RESULTS.md). The most recent is a reproduction of Alain Connes' 2026 "approximate zeros from a few primes" method. The project reproduced his published numbers exactly. It then showed, using a function that is known to break RH, that the missing step of that method is as hard as an older open problem (Weil positivity).

For the exact status of every claim, read [`STATUS.md`](STATUS.md).
