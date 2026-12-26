"""How many times a selection is said: a distribution for "over/under" count markets.

The model kept after backtest run 7 (docs/backtest.md):
- rate per word of speech = recency-weighted occurrences / recency-weighted speech length
  (half-life five years), with the present King's own speeches counting three times;
- expected count = rate x expected speech length;
- spread = negative binomial with size 6 (wider than Poisson).

Run 7 found these distributions overconfident at the extremes, so `prob_over` results
should be pulled toward 50% before they are compared with prices (see `shrink`).
"""
from __future__ import annotations

import math

HALF_LIFE = 5.0
SIZE = 6.0
OWN_WEIGHT = 3.0
MAX_COUNT = 60
FIRST_FREDERIK_YEAR = 2024


def negative_binomial(k: int, mean: float, size: float = SIZE) -> float:
    p = size / (size + mean)
    return math.exp(math.lgamma(k + size) - math.lgamma(size) - math.lgamma(k + 1)) * p ** size * (1 - p) ** k


def expected_count(counts: dict[int, int], lengths: dict[int, int], year: int) -> float:
    """Expected occurrences in the speech of `year`, from earlier speeches only.

    counts and lengths map year -> occurrences / number of words in that year's speech."""
    past = sorted(y for y in counts if y < year)
    if not past:
        raise ValueError("no earlier speeches")
    own = [y for y in past if y >= FIRST_FREDERIK_YEAR] if year > FIRST_FREDERIK_YEAR else []
    weight = {y: 0.5 ** ((year - y) / HALF_LIFE) * (OWN_WEIGHT if y in own else 1.0) for y in past}
    rate = sum(weight[y] * counts[y] for y in past) / sum(weight[y] * lengths[y] for y in past)
    recent = own if len(own) >= 2 else past[-3:]
    length = sum(lengths[y] for y in recent) / len(recent)
    return max(0.05, rate * length)


def distribution(counts: dict[int, int], lengths: dict[int, int], year: int) -> list[float]:
    """P(count = k) for k = 0..MAX_COUNT, normalised."""
    mean = expected_count(counts, lengths, year)
    p = [negative_binomial(k, mean) for k in range(MAX_COUNT + 1)]
    total = sum(p)
    return [x / total for x in p]


def prob_over(dist: list[float], line: float) -> float:
    return sum(p for k, p in enumerate(dist) if k > line)


def shrink(p: float, weight: float = 0.5) -> float:
    """Pull a probability toward 50% in log-odds; weight 1 leaves it unchanged."""
    p = min(max(p, 1e-6), 1 - 1e-6)
    z = weight * math.log(p / (1 - p))
    return 1 / (1 + math.exp(-z))
