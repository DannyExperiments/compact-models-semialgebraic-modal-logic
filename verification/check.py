"""Check sampled rational instances of the radial formulas and inverse formulas."""
from fractions import Fraction


def fold(radius, lower, seam):
    return lower + (seam - lower) / (1 + radius - seam)


def compress(radius, lower, seam):
    return lower + (seam - lower) * (radius - lower) / (1 + radius - lower)


def check():
    count = 0
    for lower in map(Fraction, range(-2, 3)):
        for gap in map(Fraction, range(1, 5)):
            seam = lower + gap
            assert fold(seam, lower, seam) == seam
            assert compress(lower, lower, seam) == lower
            earlier_fold, earlier_compression = seam, lower
            for index in range(1, 81):
                offset = Fraction(index, 7)
                folded = fold(seam + offset, lower, seam)
                compressed = compress(lower + offset, lower, seam)
                assert lower < folded < earlier_fold
                assert earlier_compression < compressed < seam
                assert gap / (folded - lower) - 1 == offset
                assert (compressed - lower) / (seam - compressed) == offset
                earlier_fold, earlier_compression = folded, compressed
                for time in (Fraction(0), Fraction(1, 2), Fraction(1)):
                    radius = seam + offset * (1 - time)
                    assert seam <= radius <= seam + offset
                t = offset / 20
                assert seam - t**2 <= seam
                assert seam - (-t)**2 == seam - t**2
                count += 1
    print(f"{count} sampled rational collar cases passed.")


if __name__ == "__main__":
    check()
