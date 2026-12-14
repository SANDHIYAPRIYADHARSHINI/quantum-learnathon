"""Reproducible, small-scale models used by the Track 4 lab."""

from fractions import Fraction
from itertools import product
from math import gcd

import numpy as np


# The first two cases include a successful order and a nontrivial odd order.
SHOR_CASES = ((15, 2), (21, 4), (21, 2), (15, 14), (33, 2))
LATTICE_BASES = {
    "Skewed": ((4, 1, 0), (1, 3, 1), (2, -1, 4)),
    "Nearly parallel": ((5, 2, 0), (4, 2, 0), (2, 1, 3)),
    "Square / cubic": ((3, 0, 0), (0, 3, 0), (0, 0, 3)),
}


def modular_powers(modulus, base, bits):
    """Evaluate modular exponentiation on the entire exponent register."""
    return np.array([pow(base, k, modulus) for k in range(1 << bits)])


def conditioned_qft(values, residue):
    """Condition on an output measurement, then simulate inverse QFT."""
    support = np.flatnonzero(values == residue)
    amplitudes = np.zeros(len(values))
    amplitudes[support] = 1 / np.sqrt(len(support))
    # NumPy FFT has the negative sign convention of the inverse QFT here.
    transformed = np.fft.fft(amplitudes, norm="ortho")
    return amplitudes**2, np.abs(transformed)**2


def recover_order(outcome, size, modulus, base):
    """Try the best small-denominator fraction and verify its period."""
    phase = Fraction(int(outcome), size).limit_denominator(modulus - 1)
    denominator = phase.denominator
    if pow(base, denominator, modulus) != 1:
        return phase, None
    # A multiple of the order also returns 1, so check the proper divisors.
    for divisor in range(1, denominator):
        if denominator % divisor == 0 and pow(base, divisor, modulus) == 1:
            return phase, divisor
    return phase, denominator


def factor_from_order(modulus, base, order):
    if order is None or order % 2:
        return ()
    halfway = pow(base, order // 2, modulus)
    factors = {gcd(halfway - 1, modulus), gcd(halfway + 1, modulus)}
    return tuple(sorted(factor for factor in factors if 1 < factor < modulus))


def lattice_points(name, dimension, window):
    """Return lattice points and every tied shortest vector in the window."""
    basis = np.array(LATTICE_BASES[name])[:dimension, :dimension]
    coefficients = np.array(list(product(range(-window, window + 1), repeat=dimension)))
    points = coefficients @ basis
    squared = np.sum(points**2, axis=1)
    shortest = squared[squared > 0].min()
    return basis, coefficients, points, points[squared == shortest]


def lwe_samples(sample_count, modulus, seed, noise):
    """Scale a fixed seeded error draw so the noise slider is comparable."""
    rng = np.random.default_rng(seed)
    secret = rng.integers(0, modulus, size=2)
    matrix = rng.integers(0, modulus, size=(sample_count, 2))
    errors = np.rint(np.random.default_rng(seed + 1).standard_normal(sample_count) * noise)
    errors = errors.astype(int)
    clean = (matrix @ secret) % modulus
    observed = (clean + errors) % modulus
    return matrix, secret, errors, clean, observed


def candidate_scores(matrix, observed, modulus):
    """Score every toy candidate by the squared centered modular residual."""
    candidates = np.array(list(product(range(modulus), repeat=2)))
    residuals = (candidates @ matrix.T - observed + modulus // 2) % modulus - modulus // 2
    return np.sum(residuals**2, axis=1).reshape(modulus, modulus)
