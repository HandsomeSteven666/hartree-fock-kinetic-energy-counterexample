#!/usr/bin/env python3
"""Exact-arithmetic certificate for a fixed Hartree--Fock kinetic example.

Python 3 standard library only. Run:
    python3 verify_hf_explicit_counterexample.py --json certificate.json

All pass/fail decisions use integers and fractions.Fraction. Decimal diagnostics
are not premises of any check. This program verifies the finite Gaussian seed
coefficient and the arithmetic of the analytic error bounds proved in the
accompanying PDF. It does not perform interval diagonalization of the final
high-frequency Hamiltonian, or formalize the analytic lemmas in a proof assistant.

Fixed parameters: lambda=2**(-48), t=1, k=2**512.
g(y)=1+2**(-256)*exp(-2**95*|y|**2)*cos(2**560*y[0]).
v(y)=2**191*|y|**2+Delta(g)(y)/(2*g(y)).
The certified conclusion is T_HF-T_exact > 2**498 for unit Coulomb coupling.
"""

from fractions import Fraction as F
from math import factorial, pi, sqrt
import argparse
import json


def add(a, b):
    out = list(a) + [F(0)] * max(0, len(b) - len(a))
    for i, value in enumerate(b):
        out[i] += value
    return out


def scale(a, factor):
    return [factor * value for value in a]


def multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    return out


def laguerre_polynomials(n_max):
    """L_n^(1/2), in ascending powers, by the exact three-term recurrence."""
    out = [[F(1)], [F(3, 2), F(-1)]]
    for n in range(1, n_max):
        first = scale(out[n], F(4 * n + 3, 2))
        second = [F(0)] + scale(out[n], F(-1))
        third = scale(out[n - 1], -F(2 * n + 1, 2))
        out.append(scale(add(add(first, second), third), F(1, n + 1)))
    return out[:n_max + 1]


def linear_combination(polynomials, terms):
    out = [F(0)]
    for index, factor in terms:
        out = add(out, scale(polynomials[index], factor))
    return out


def gaussian_moment(poly, beta=F(1)):
    """M_beta(p)=sum_k p_k (3/2)_k beta^(-k)."""
    rising = F(1)
    total = poly[0]
    for k, value in enumerate(poly[1:], 1):
        rising *= F(2 * k + 1, 2) / beta
        total += value * rising
    return total


def coulomb_moment(poly):
    """C(p)=sum_k p_k k!."""
    return sum((value * factorial(k) for k, value in enumerate(poly)), F(0))


def hartree_moment(poly):
    """J(p)=sum_k p_k k! sum_(j=0)^k (1/2)_j/(j! 2^j)."""
    term = total_inner = F(1)
    total = poly[0]
    for k, value in enumerate(poly[1:], 1):
        term *= F(2 * k - 1, 4 * k)
        total_inner += term
        total += value * factorial(k) * total_inner
    return total


def verify():
    checks = []

    def require(condition, label):
        if not condition:
            raise ArithmeticError("Certificate failed: " + label)
        checks.append(label)

    polynomials = laguerre_polynomials(128)
    pe = linear_combination(polynomials,
        ((n, F(1, 2 * n * (2 * n + 1))) for n in range(1, 129)))
    qe = linear_combination(polynomials,
        ((n, F(1, 2 * n * 4**n)) for n in range(1, 33)))
    ph = linear_combination(polynomials,
        ((n, F(1, 2 * n * (2 * n + 1) * 2**n)) for n in range(1, 21)))
    qh = linear_combination(polynomials,
        ((n, F(1, 2 * n * 2**n)) for n in range(1, 33)))
    sh = linear_combination(polynomials,
        ((n - 1, F(1, 2 * n * n * (2 * n + 1) * 2**n))
         for n in range(1, 21)))

    pe2, peqe = multiply(pe, pe), multiply(pe, qe)
    be = (gaussian_moment(pe2, F(4, 3)) - gaussian_moment(pe2)
          + 2 * (coulomb_moment(peqe) - gaussian_moment(peqe)))
    ph2, phqh = multiply(ph, ph), multiply(ph, qh)
    bh = (gaussian_moment(ph2, F(2)) - gaussian_moment(ph2)
          + 2 * (hartree_moment(phqh) - gaussian_moment(phqh))
          + gaussian_moment(multiply(qh, sh), F(2)))
    difference = bh - be
    require(difference > 0, "finite rational difference is positive")
    # sqrt(2)>7/5 and pi<22/7 give sqrt(2)/pi>49/110.
    finite_lower = F(49, 110) * difference
    require(finite_lower > F(7, 5000), "finite coefficient exceeds 7/5000")

    # Exact-side tail: Wallis bound, oscillator graph-norm bound, then Cauchy.
    require(F(139, 1000)**4 * 2700 > 1,
            "0.139 bounds the Wallis tail prefactor using pi>3")
    require(417**4 < 128**5, "exact response tail is below 1/3000")
    require(F(11, 288) < F(1, 25), "first response norm is below 1/5")
    log_upper = sum((F(1, n * 3**n) for n in range(1, 5)), F(0))
    log_upper += F(1, 5 * 3**5) / (1 - F(1, 3))
    require(F(13, 40) * log_upper < F(33, 250),
            "exact observable response coefficient sum is below 0.132")
    require(F(13, 10) * F(33, 250) < F(9, 50),
            "exact Coulomb graph norm is below 0.18")
    delta_e = F(1, 3000)
    error_e = F(11, 10) * (
        F(4, 5) * delta_e + delta_e**2 + F(141, 500 * 3**33 * 33))
    require(error_e < F(3, 10000), "exact coefficient tail is below 3/10000")

    # HF-side tail, with the physical one-body-density factor of two.
    delta_p = F(1, 5 * 2**21)
    delta_z = F(1, 2**35)
    require(F(1, 3 * 2**69) < delta_z**2,
            "HF observable response tail is below 2^-35")
    error_h = 2 * (F(2, 5) * delta_p + delta_p**2
                   + 9 * (F(1, 2) * delta_p + F(1, 5) * delta_z))
    require(error_h < F(1, 10**6), "HF coefficient tail is below 1/1000000")
    coefficient_lower = F(7, 5000) - F(3, 10000) - F(1, 10**6)
    require(coefficient_lower > F(1, 1000), "full coefficient exceeds 1/1000")

    # Constants in the analytic continuation and Cauchy remainder argument.
    radius = F(1, 2**10)
    require(radius < F(1, 1000), "Cauchy circle is in the analytic disk")
    require(F(75, 1000) < F(1, 10), "HF fixed-point ball is invariant")
    require(F(155, 1000) + F(5250, 1000**2) < F(1, 2),
            "HF holomorphic map is a contraction")
    require(F(1, 124) < F(1, 100), "exact Riesz projection displacement")
    require(2 * F(101, 100)**2 / (1 - F(2, 100) - F(1, 10000)) < 3,
            "exact analytic observable is below 3")
    require(2 * F(101, 99) < 3, "HF analytic observable is below 3")

    coupling = F(1, 2**48)
    frequency = 2**512
    amplitude = F(1, 2**256)
    seed_lower = F(1, 2**107)
    require(coupling < F(1, 20000), "full-HF uniqueness threshold")
    require(coupling < radius / 2, "Taylor remainder range")
    remainder_bound = 12 * (coupling / radius)**3
    require(coupling**2 / 1000 - remainder_bound > seed_lower,
            "fixed Gaussian seed exceeds 2^-107")
    require((1 - amplitude)**2 > F(19, 20)
            and (1 + amplitude)**2 < F(21, 20), "uniform multiplier weight")
    require(frequency >= 10**12, "minimum finite frequency")
    require(2**128 * seed_lower > 16000, "quantitative frequency threshold")
    kinetic_lower = seed_lower * frequency / (8 * coupling**2)
    require(kinetic_lower == 2**498, "unit-coupling kinetic gap exponent")

    return {
        "status": "ALL EXACT ARITHMETIC CHECKS PASSED",
        "fixed_parameters": {"lambda": "2^-48", "t": 1, "j": 32,
                             "m": 0, "sigma": 0, "k": "2^512"},
        "cutoffs": {"N_E": 128, "M_E": 32, "N_H": 20, "M_H": 32},
        "rational_B_H": str(bh), "rational_B_E": str(be),
        "rational_difference": str(difference),
        "finite_coefficient_rational_lower": str(finite_lower),
        "exact_side_tail_upper": str(error_e),
        "hf_side_tail_upper": str(error_h),
        "full_quadratic_coefficient_lower": str(coefficient_lower),
        "seed_lower": "2^-107", "unit_kinetic_gap_lower": "2^498",
        "checks": checks,
        "display_only_floating_diagnostics": {
            "finite_quadratic_coefficient": sqrt(2) / pi * float(difference),
            "exact_tail_bound": float(error_e), "hf_tail_bound": float(error_h)},
        "scope": "Exact finite arithmetic plus the analytic lemmas proved in the PDF; no proof-assistant formalization."
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", metavar="PATH", help="write exact fractions and results")
    args = parser.parse_args()
    result = verify()
    print(result["status"])
    print("Fixed seed: A(2^-48) > 2^-107.")
    print("Fixed potential: T_HF - T_exact > 2^498.")
    print("Exact rational checks:", len(result["checks"]))
    print("Display-only finite coefficient:",
          result["display_only_floating_diagnostics"]["finite_quadratic_coefficient"])
    if args.json:
        with open(args.json, "w", encoding="utf-8") as stream:
            json.dump(result, stream, indent=2)
            stream.write("\n")


if __name__ == "__main__":
    main()
