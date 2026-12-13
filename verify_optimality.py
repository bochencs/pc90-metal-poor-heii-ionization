"""Prove the optimal millidex tick and the minimum rectangle count at that tick."""

import argparse
import json
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without Python optimization (-O or -OO).")


START = Fraction(49, 1000)
HALF = Fraction(1, 2)
KAPPA = Fraction("1.602176634e-9")


def require(condition, message):
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=None)
def power(base, exponent):
    """Propose bounds with Decimal, then prove both by clearing all denominators."""
    base, exponent = Fraction(base), Fraction(exponent)
    numerator, degree = exponent.numerator, exponent.denominator
    with localcontext() as context:
        context.prec = 60
        value = Decimal(base.numerator) / base.denominator
        proposal = value**(Decimal(numerator) / degree)
        scale = 10**(22 - proposal.adjusted())
        estimate = int(scale * proposal)
    target = base**numerator
    scaled = target.numerator * scale**degree
    require(estimate**degree * target.denominator <= scaled
            <= (estimate + 1)**degree * target.denominator, "power enclosure failed")
    return Fraction(estimate, scale), Fraction(estimate + 1, scale)


def normalization(low, high, upper):
    soft = (1 - power(HALF, 2 - low)[not upper]) / (2 - low)
    hard = (power(10, 2 - high)[upper] - 1) / (2 - high)
    return soft + hard


def lower_cap(first, last, count, sharpen=False):
    """Necessary cap for any cell containing [first,last] and at most count bins."""
    low, high = Fraction(first, 1000), Fraction(last, 1000)
    integral = (power(START, 1 - high)[0] - 1) / (high - 1) + 1 / (low - 1)
    soft = (power(START, (1 - high) / 2)[0] - 1) * 2 / (high - 1)
    hard = (1 - power(10, (1 - low) / 2)[1]) * 2 / (low - 1)
    length = power(high, HALF)[0] * soft + power(low, HALF)[0] * hard
    error = length**2 / (2 * count)
    if sharpen:
        soft_upper = (power(START, (1 - high) / 2)[1] - 1) * 2 / (high - 1)
        hard_upper = (1 - power(10, (1 - low) / 2)[0]) * 2 / (low - 1)
        upper = power(high, HALF)[1] * soft_upper + power(low, HALF)[1] * hard_upper
        require(1698 <= first < last <= 1700 and 0 < length <= upper < 10, "outside refined lemma")
        error = min(Fraction(21, 200), error + Fraction(54, 10) * (length / count)**2 / 6)
    return power(10, Fraction(-1268, 100))[0] * (integral + error) / (
        KAPPA * normalization(low, high, True))


def check_lemma():
    """Certify the uniform constants for the cubic error correction in Proof.md."""
    largest, smallest = Fraction(17, 10), Fraction(1698, 1000)
    log_two = 2 * sum(Fraction(1, order * 3**order) for order in (1, 3, 5))
    require(10 / START > 2**7 and (1 + smallest) * 7 * log_two / 2 > Fraction(13, 2),
            "integrated slope too small")
    require((1 + largest)**2 * power(10, largest - 1)[1] < 36 * smallest,
            "slope exceeds 3")
    require((largest**2 - 1) * power(10, largest - 1)[1] < 8 * smallest,
            "slope derivative exceeds 2")
    require((largest - smallest) / 4 < Fraction(1, 1000), "jump estimate failed")
    require(Fraction(13, 2) - (2 + 3) * Fraction(21, 100) - Fraction(10, 1000)
            > Fraction(54, 10), "insufficient cubic correction")


def prove_limits():
    check_lemma()
    unavoidable = lower_cap(1699, 1700, 512)
    require(unavoidable > power(10, Fraction(-3406, 1000))[1], "next better tick not excluded")
    print(f"Universal lower bound on the cap: approximately {float(unavoidable):.13g}")
    tick = power(10, Fraction(-3405, 1000))[1]
    for first, last, count, sharpen in (
        (1550, 1687, 512, False), (1686, 1700, 512, False),
        (1550, 1686, 416, False), (1685, 1699, 416, False), (1698, 1700, 416, True),
        (1699, 1700, 405, True),
    ):
        require(lower_cap(first, last, count, sharpen) > tick,
                f"failed cell exclusion: {first}, {last}, {count}")
    require(4 * 406 > 3 * 417, "rectangle comparison failed")


def unique(pairs):
    require(len(pairs) == len(dict(pairs)), "duplicate key")
    return dict(pairs)


def grid(values, start, end, count):
    require(isinstance(values, list) and len(values) == count + 1, "wrong grid size")
    require(all(type(value) is int for value in values), "grid points must be integers")
    require(values[0] == start and values[-1] == end, "incomplete grid")
    require(all(left < right for left, right in zip(values, values[1:])), "unordered grid")


def check_attainment(directory, index_count, energy_count):
    raw = (Path(__file__).resolve().parent / directory / "certificate.json").read_bytes()
    require(len(raw) <= 24576, "certificate too large")
    data = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    require(isinstance(data, dict) and set(data) == {"index_ticks", "energy_ticks"}, "bad schema")
    indices, energies = data["index_ticks"], data["energy_ticks"]
    grid(indices, 1550, 1700, index_count)
    grid(energies, 49_000, 10_000_000, energy_count)
    edges = [Fraction(tick, 10**6) for tick in energies]
    for first, last in zip(indices, indices[1:]):
        low, high = Fraction(first, 1000), Fraction(last, 1000)
        photons = power(10, 1 - low)[1] / (low - 1)
        for left, right in zip(edges, edges[1:]):
            photons += (right - left) * power(left, -high if left < 1 else -low)[1]
        denominator = normalization(low, high, False)
        require(denominator > 0, "nonpositive normalization")
        cap = power(10, Fraction(-1268, 100))[1] * photons / (KAPPA * denominator)
        require(cap < power(10, Fraction(-3405, 1000))[0], "cell misses optimal tick")
        print(f"{directory} {first}..{last}: upper cap approximately {float(cap):.14g}")


def check_shortfall():
    quantum = 10**12
    supply = power(10, Fraction(-3405, 1000))[1]
    demand = power(10, Fraction(-1515, 100))[0] * Fraction("4.686e-5") / (
        Fraction("0.23") * Fraction("6.62607015e-27") * 29979245800)
    require(supply * quantum <= 393550076 and demand * quantum >= 726102138,
            "reported photon bounds not established")
    print("Shortfall >= 0.000332552062 photons cm^-2 s^-1")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comparisons", action="store_true", help="also verify both alternative grids")
    options = parser.parse_args()
    prove_limits()
    check_attainment("submission", 3, 417)
    check_shortfall()
    print("Minimum objective: -3405 mdex; minimum rectangles at that score: 3 x 417 = 1251")
    if options.comparisons:
        check_attainment("min-energy", 4, 406)
        check_attainment("scout", 4, 512)
        print("Minimum energy bins at that score: 406")
