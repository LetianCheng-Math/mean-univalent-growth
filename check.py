"""Exact arithmetic checks for the local constants and sample Fourier sections.

Run with Python 3. The analytic arguments are in paper.tex.
"""
from fractions import Fraction as F


def check_bumps():
    # Half-angles move by at most delta/2 under the perturbations.
    d = F(1, 2000)
    # At pi/4 the sine and cosine are both sqrt(1/2).
    assert (F(70, 100) + d)**2 < F(1, 2) < (F(71, 100) - d)**2
    # At pi/3 the cosine is 1/2 and the sine is sqrt(3)/2.
    assert F(1, 2) - d > F(49, 100)
    assert F(3, 4) < (F(87, 100) - d)**2

    # sin(pi/12)^2 = (2 - sqrt(3))/4.
    t = 2 - 4 * (F(1, 4) + d)**2
    assert t > 0 and t*t > 3
    assert 1 - d*d/2 > F(99, 100)
    assert F(99, 100) / d == 1980 and 1980 > 4**5

    a1 = F(71, 100) / (16 * F(70, 100)**5)
    a2 = F(49, 100) / (16 * F(87, 100)**5)
    assert a1 < F(265, 1000) and a2 > F(61, 1000)

    # 1-x <= exp(-x) and exp(x) <= 1/(1-x) on 0 <= x < 1.
    assert F(96, 100) < F(99, 100) * F(98, 100)
    assert F(101, 100) / F(98, 100) < F(104, 100)
    margin = 5 * F(96, 100) * F(61, 1000) - F(104, 100) * F(265, 1000)
    assert margin == F(43, 2500)
    return margin


def check_matrix(r, size):
    c = (1-r)/(1+r)
    for m in range(1, size+1):
        row = [F(m+n, 2) * (int(m == n) - c*(r**abs(m-n)-r**(m+n)))
               for n in range(1, size+1)]
        assert all(x < 0 for n, x in enumerate(row, 1) if m != n)
        # Sum the omitted negative tail directly, starting at n=size+1.
        tail = -c/2 * (r**(size+1-m)-r**(size+1+m)) * (
            (m+size+1)/(1-r) + r/(1-r)**2)
        assert sum(row) + tail == m*r**m/2
        assert sum(row) > 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without -O so assertions are enabled.")
    print("Area sign margin", check_bumps())
    radii = [F(1, 100), F(1, 4), F(1, 2), F(2, 3), F(9, 10), F(99, 100)]
    sizes = [1, 3, 12, 40]
    for radius in radii:
        for dimension in sizes:
            check_matrix(radius, dimension)
    print("Passed", len(radii) * len(sizes), "finite matrix checks with exact tails.")
