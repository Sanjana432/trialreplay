"""Reproducible paired analysis for a randomized two-condition benchmark."""
from dataclasses import dataclass
from fractions import Fraction
from random import Random
from statistics import median


@dataclass(frozen=True)
class Pair:
    name: str
    baseline: int
    candidate: int

    @property
    def delta(self):
        return self.candidate - self.baseline


@dataclass(frozen=True)
class Analysis:
    pairs: tuple[Pair, ...]
    mean: Fraction
    median: Fraction
    p_value: Fraction
    bootstrap: tuple[Fraction, Fraction]


def analyze(pairs, seed=184):
    pairs = tuple(pairs)
    if not 2 <= len(pairs) <= 16 or len({p.name for p in pairs}) != len(pairs):
        raise ValueError("Provide 2–16 pairs with unique names.")
    if any(type(value) is not int or not 0 <= value <= 1_000_000
           for pair in pairs for value in (pair.baseline, pair.candidate)):
        raise ValueError("Measurements must be integers from 0 to 1,000,000.")
    delta = [pair.delta for pair in pairs]
    observed = abs(sum(delta))
    # Enumerate sign assignments in Gray-code order. Each step flips one sign.
    total = sum(delta)
    extreme = int(abs(total) >= observed)
    last = 0
    for index in range(1, 1 << len(delta)):
        gray = index ^ (index >> 1)
        changed = last ^ gray
        change = 2 * delta[changed.bit_length()-1]
        total += -change if gray & changed else change
        extreme += abs(total) >= observed
        last = gray
    rng = Random(seed)
    draws = sorted(sum(rng.choices(delta,k=len(delta))) for _ in range(4000))
    low, high = draws[99], draws[3899]
    return Analysis(pairs, Fraction(sum(delta), len(delta)), median(map(Fraction,delta)),
                    Fraction(extreme, 1 << len(delta)),
                    (Fraction(low,len(delta)), Fraction(high,len(delta))))
