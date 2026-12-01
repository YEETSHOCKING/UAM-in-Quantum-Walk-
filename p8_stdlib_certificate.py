#!/usr/bin/env python3
# PAPER ITEMS: implementation (i) of Section 6.2 (standard library only); proof of Theorem 1.1; supplies
# the pivot, smallest-weight and widest-enclosure rows of Table 3. Its output file p8_stdlib_output.txt is
# read by p8_report.py.
"""
Rigorous interval certificate for uniform average mixing on P_8 (standard library only).

Only the Python standard library is used. All proof computations use integer
fixed-point intervals with outward rounding at scale 10**60. Floating-point
arithmetic is not used in the certification calculations.

The script:
  1. encloses pi by Machin's formula and alternating arctangent series;
  2. encloses the required sine/cosine values by Taylor series with explicit
     alternating-series remainder bounds after range reduction to [-pi, pi];
  3. builds the 17 x 17 coherence/normalization matrix;
  4. performs interval Gaussian elimination and verifies that every pivot is
     nonzero and every weight is strictly positive.
"""

from math import factorial

S = 10**60


def ceildiv(a, b):
    return -((-a) // b)


class I:
    """Closed interval [lo/S, hi/S], with integer endpoints."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = int(lo)
        self.hi = int(lo if hi is None else hi)
        assert self.lo <= self.hi

    @staticmethod
    def rat(a, b=1):
        """Outward enclosure of the rational a/b."""
        return I((a * S) // b, ceildiv(a * S, b))

    def __add__(x, y):
        y = asI(y)
        return I(x.lo + y.lo, x.hi + y.hi)

    __radd__ = __add__

    def __neg__(x):
        return I(-x.hi, -x.lo)

    def __sub__(x, y):
        return x + (-asI(y))

    def __rsub__(x, y):
        return asI(y) + (-x)

    def __mul__(x, y):
        y = asI(y)
        products = (
            x.lo * y.lo, x.lo * y.hi,
            x.hi * y.lo, x.hi * y.hi
        )
        return I(min(products) // S, ceildiv(max(products), S))

    __rmul__ = __mul__

    def recip(x):
        assert x.lo > 0 or x.hi < 0
        if x.lo > 0:
            return I((S * S) // x.hi, ceildiv(S * S, x.lo))
        return -((-x).recip())

    def __truediv__(x, y):
        return x * asI(y).recip()

    def __rtruediv__(x, y):
        return asI(y) * x.recip()

    def __pow__(x, n):
        assert n >= 0
        out, base = I(S), x
        while n:
            if n & 1:
                out = out * base
            n //= 2
            if n:
                base = base * base
        return out


def asI(x):
    return x if isinstance(x, I) else I.rat(int(x))


def div_int(x, n):
    """Outward interval division by a positive integer."""
    assert n > 0
    return I(x.lo // n, ceildiv(x.hi, n))


def square_nonnegative(x):
    """Tight enclosure of x**2 when the result is nonnegative."""
    hi = max(abs(x.lo), abs(x.hi))
    lo = 0 if x.lo <= 0 <= x.hi else min(x.lo * x.lo, x.hi * x.hi) // S
    return I(lo, ceildiv(hi * hi, S))


def atan_recip(q, N):
    """
    Enclose atan(1/q) using terms k=0,...,N of its alternating series,
    plus the first omitted term as a rigorous remainder bound.
    """
    lo = hi = 0
    for k in range(N + 1):
        den = q ** (2 * k + 1) * (2 * k + 1)
        term_lo, term_hi = S // den, ceildiv(S, den)
        if k % 2 == 0:
            lo += term_lo
            hi += term_hi
        else:
            lo -= term_hi
            hi -= term_lo

    k = N + 1
    den = q ** (2 * k + 1) * (2 * k + 1)
    remainder_hi = ceildiv(S, den)
    if k % 2 == 0:
        hi += remainder_hi
    else:
        lo -= remainder_hi
    return I(lo, hi)


# Machin's identity, with rigorous alternating-series enclosures.
PI = 16 * atan_recip(5, 100) - 4 * atan_recip(239, 30)
TWO_PI = 2 * PI
assert PI.hi * 1000 < 3142 * S  # pi is enclosed below 3.142
# These inequalities ensure the alternating Taylor tails decrease from
# the first omitted term onward for |x| <= 3.142.
assert 3142**2 < (121 * 122) * 1000**2  # cosine tail
assert 3142**2 < (122 * 123) * 1000**2  # sine tail


def reduce_angle(x):
    """
    Reduce x modulo 2*pi. The nearest integer is selected using integer
    arithmetic on interval midpoints; the final assertion verifies that the
    entire reduced interval lies in [-pi, pi].
    """
    numerator = x.lo + x.hi
    denominator = 2 * (PI.lo + PI.hi)
    if numerator >= 0:
        k = (2 * numerator + denominator) // (2 * denominator)
    else:
        k = -((2 * (-numerator) + denominator) // (2 * denominator))

    y = x - (2 * k) * PI
    if y.lo > PI.hi:
        y = y - TWO_PI
    elif y.hi < -PI.hi:
        y = y + TWO_PI

    assert y.lo >= -PI.hi and y.hi <= PI.hi
    return y


def cos_small(y, N=60):
    """
    Taylor polynomial for cos through degree 120. Since |y|<=pi, the
    alternating tail is bounded by |y|**122/122!.
    """
    z = square_nonnegative(y)
    total, power = I(0), I(S)
    for k in range(N + 1):
        term = div_int(power, factorial(2 * k))
        total = total + term if k % 2 == 0 else total - term
        power = power * z

    ymax = I(max(abs(y.lo), abs(y.hi)))
    remainder = div_int(ymax ** (2 * N + 2), factorial(2 * N + 2))
    return I(total.lo - remainder.hi, total.hi + remainder.hi)


def sin_small(y, N=60):
    """
    Taylor polynomial for sin through degree 121. Since |y|<=pi, the
    alternating tail is bounded by |y|**123/123!.
    """
    z = square_nonnegative(y)
    total, power = I(0), I(S)
    for k in range(N + 1):
        term = div_int(power, factorial(2 * k + 1))
        total = total + term if k % 2 == 0 else total - term
        power = power * z

    out = y * total
    ymax = I(max(abs(y.lo), abs(y.hi)))
    remainder = div_int(ymax ** (2 * N + 3), factorial(2 * N + 3))
    return I(out.lo - remainder.hi, out.hi + remainder.hi)


def cosI(x):
    return cos_small(reduce_angle(x))


def solve_interval(A, b):
    """Interval Gaussian elimination with row pivoting."""
    n = len(b)
    A = [row[:] for row in A]
    b = b[:]
    pivots = []

    for k in range(n):
        p = max(
            range(k, n),
            key=lambda i: abs(A[i][k].lo + A[i][k].hi)
        )
        if p != k:
            A[k], A[p] = A[p], A[k]
            b[k], b[p] = b[p], b[k]

        pivot = A[k][k]
        pivots.append(pivot)
        assert not (pivot.lo <= 0 <= pivot.hi)

        for i in range(k + 1, n):
            factor = A[i][k] / pivot
            A[i][k] = I(0)
            for j in range(k + 1, n):
                A[i][j] = A[i][j] - factor * A[k][j]
            b[i] = b[i] - factor * b[k]

    x = [I(0)] * n
    for i in range(n - 1, -1, -1):
        value = b[i]
        for j in range(i + 1, n):
            value = value - A[i][j] * x[j]
        x[i] = value / A[i][i]

    return x, pivots


def fmt(x):
    """Print exact fixed-point interval endpoints."""
    def endpoint(n):
        sign = "-" if n < 0 else ""
        n = abs(n)
        return f"{sign}{n // S}.{n % S:060d}"
    return f"[{endpoint(x.lo)}, {endpoint(x.hi)}]"


# P_8 eigenvalues: theta_r = 2 cos(r*pi/9), r=1,...,8.
theta = [2 * cosI(I.rat(r, 9) * PI) for r in range(1, 9)]

# All sampling times are exact rationals t_j = m_j/100.
m_values = [
    77, 214, 332, 384, 1287, 1798, 3032, 4256, 6086,
    6388, 6871, 7308, 8168, 8581, 9132, 9354, 9809
]
times = [I.rat(m, 100) for m in m_values]

# One representative of each reflection class of pairs r<s.
# Reflection sends (r,s) to (9-s,9-r), so r+s<=9 is a complete set.
pairs = [
    (r, s)
    for r in range(1, 9)
    for s in range(r + 1, 9)
    if r + s <= 9
]
assert len(pairs) == 16

# B has 16 coherence rows and one normalization row.
B = []
for r, s in pairs:
    B.append([
        cosI((theta[r - 1] - theta[s - 1]) * t)
        for t in times
    ])
B.append([I.rat(1) for _ in times])

rhs = [
    I.rat(-1, 8) if (s - r) % 2 == 0 else I.rat(0)
    for r, s in pairs
] + [I.rat(1)]

weights, pivots = solve_interval(B, rhs)

# Certified assertions.
assert all(w.lo > 0 for w in weights)
maximum_weight_width = max(w.hi - w.lo for w in weights)
assert maximum_weight_width < 10**14  # width < 1e-46
minimum_pivot = min(min(abs(p.lo), abs(p.hi)) for p in pivots)
# (pivots are verified to exclude 0 inside solve_interval)
weight_sum = sum(weights, I(0))
assert weight_sum.lo <= S <= weight_sum.hi

print("pi enclosure:", fmt(PI))
print("minimum absolute pivot lower bound:", fmt(I(minimum_pivot)))
print("minimum weight enclosure:", fmt(min(weights, key=lambda w: w.lo)))
print("maximum weight interval width:", fmt(I(maximum_weight_width)))
print("weight-sum enclosure:", fmt(weight_sum))
print("coherence pairs:", pairs)
print("time / weight enclosures:")
for m, w in zip(m_values, weights):
    print(f"t={m}/100", fmt(w))
