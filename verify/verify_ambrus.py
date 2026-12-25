#!/usr/bin/env python3
"""
verify_ambrus.py -- Exact verification suite for the proof of the
Ambrus-Gargyan Conjecture (Bull. London Math. Soc., DOI 10.1112/blms.70157,
arXiv:2412.12835v3, Section 4): strict log-convexity of the even normalized
central Eulerian / Laplace-Polya sequence (f(2p))_{p>=2}.

Contents:
  1. Four independent exact Fraction definitions of f(2p) for p = 1..105:
     Eulerian triangle DP, alternating Eulerian sum, Laplace-Polya J_{2p+1}(1),
     and the even-odd identity ((2p+1)/(2p+2)) J_{2p+2}(0).
  2. Exact Fraction strict log-convexity for p = 3..104 (including p = 100),
     exact witnesses R(3) = 2577135/2553712 and R(2) = 604/605 < 1.
  3. 80-digit mpmath evaluation of the Laplace-asymptotic remainder E_n at
     n = 198, 200, 250, 500, 1000, cross-checked against quadrature at n = 200.
  4. Exact symbolic/rational certificates for every inequality in the proof:
     Eq. (4) zeta(8) bound, Eq. (7) Gaussian coefficients, Eq. (8)-(9) remainder
     polynomial, n^3-monotonicity step ratios, Eq. (14) prefactor identity,
     Lemma 2 degree-28 shifted positivity, plus boundary floor n = 200, 202.
  5. One positive control and seven Red-Beam planted-error / hypothesis-drop
     controls.

Runs in about one second; requires sympy and mpmath.
"""
from fractions import Fraction
import math

import mpmath as mp
import sympy as sp

mp.mp.dps = 80

print("=" * 78)
print("EXACT VERIFICATION -- AMBRUS-GARGYAN LOG-CONVEXITY CONJECTURE (SECTION 4)")
print("=" * 78)

# ---------------------------------------------------------------------------
# 1. Four independent exact definitions
# ---------------------------------------------------------------------------
print("\n[1] Four independent exact Fraction definitions, p = 1..105 ...")


def build_eulerian_row_dp(max_m):
    """A(m, l) via A(m, l) = l A(m-1, l) + (m-l+1) A(m-1, l-1)."""
    row = [0, 1]
    central = {1: 1}
    for m in range(2, max_m + 1):
        new_row = [0] * (m + 1)
        for l in range(1, m + 1):
            a_same = row[l] if l <= m - 1 else 0
            a_prev = row[l - 1] if l - 1 >= 1 else 0
            new_row[l] = l * a_same + (m - l + 1) * a_prev
        row = new_row
        central[m] = row[m // 2 + 1]
    return central


def A_alt(m, l):
    """Explicit alternating Eulerian sum (source Eq. (Euler-explicit))."""
    return sum((-1) ** i * math.comb(m + 1, i) * (l - i) ** m
               for i in range(l + 1))


def J_exact(n, r):
    """J_n(r) via the source's explicit alternating sum."""
    s = 0
    for i in range((n + r) // 2 + 1):
        v = n + r - 2 * i
        if v >= 0:
            s += (-1) ** i * math.comb(n, i) * (v ** (n - 1))
    return Fraction(s, (1 << (n - 1)) * math.factorial(n - 1))


MAX_P = 105
M_dp = build_eulerian_row_dp(2 * MAX_P + 2)
f_even = {}
for p in range(1, MAX_P + 1):
    m = 2 * p
    f_dp = Fraction(M_dp[m], math.factorial(m))            # (a) DP triangle
    f_alt = Fraction(A_alt(m, p + 1), math.factorial(m))   # (b) alternating sum
    f_J1 = J_exact(2 * p + 1, 1)                           # (c) J_{2p+1}(1)
    f_J0 = Fraction(2 * p + 1, 2 * p + 2) * J_exact(2 * p + 2, 0)  # (d)
    assert f_dp == f_alt == f_J1 == f_J0, f"definition mismatch at p={p}"
    f_even[p] = f_dp

print(f"    PASS: all four definitions agree identically for p = 1..{MAX_P}.")
print(f"    f(2)={f_even[1]}  f(4)={f_even[2]}  f(6)={f_even[3]}  f(8)={f_even[4]}")

# ---------------------------------------------------------------------------
# 2. Exact strict log-convexity p = 3..104
# ---------------------------------------------------------------------------
print("\n[2] Exact Fraction strict log-convexity, p = 3..104 ...")
ratios = {}
for p in range(3, MAX_P):
    diff = f_even[p - 1] * f_even[p + 1] - f_even[p] ** 2
    assert diff > 0, f"strict log-convexity failed at p={p}"
    ratios[p] = f_even[p - 1] * f_even[p + 1] / (f_even[p] ** 2)

assert ratios[3] == Fraction(2577135, 2553712)
assert f_even[1] * f_even[3] / f_even[2] ** 2 == Fraction(604, 605) < 1
assert f_even[99] == Fraction(199, 200) * J_exact(200, 0)
assert f_even[100] == Fraction(201, 202) * J_exact(202, 0)
assert f_even[101] == Fraction(203, 204) * J_exact(204, 0)
print(f"    PASS: f(2p-2) f(2p+2) > f(2p)^2 exactly for all p = 3..{MAX_P - 1}.")
print(f"    Witness p=3:   R(3) = {ratios[3]} = 1 + {ratios[3] - 1}")
print(f"    Smallest R in range: p=104, R-1 = {float(ratios[104] - 1):.6e}")
print(f"    Boundary: p=100 uses f(198)=c_99 I_200, f(200)=c_100 I_202,")
print(f"    f(202)=c_101 I_204 (all Laplace indices >= 200; no gap).")
print(f"    Endpoint p=2: R(2) = f(2)f(6)/f(4)^2 = {f_even[1]*f_even[3]/f_even[2]**2} < 1.")

# ---------------------------------------------------------------------------
# 3. 80-digit mpmath audit of the remainder E_n
# ---------------------------------------------------------------------------
print("\n[3] 80-digit mpmath audit of the asymptotic remainder E_n ...")


def compute_En_mp(n):
    Jn_frac = J_exact(n, 0)
    Jn_mp = mp.mpf(Jn_frac.numerator) / mp.mpf(Jn_frac.denominator)
    lead = mp.sqrt(mp.mpf(6) / (mp.pi * n))
    phi = mp.mpf(1) - mp.mpf(3) / (20 * n) - mp.mpf(13) / (1120 * n * n)
    return Jn_mp, Jn_mp / lead - phi


J200_exact_mp, _ = compute_En_mp(200)
J200_quad = (2 / mp.pi) * mp.quad(
    lambda t: (mp.sin(t) / t) ** 200 if t > 0 else mp.mpf(1),
    [0, 0.5, 1.5, 3.0])
quad_diff = abs(J200_exact_mp - J200_quad)
assert quad_diff < mp.mpf("1e-60")
print(f"    J_200(0) exact Fraction vs mpmath quadrature: |diff| = {mp.nstr(quad_diff, 5)} (< 1e-60).")
for n_val in [198, 200, 250, 500, 1000]:
    _, En = compute_En_mp(n_val)
    scaled = En * n_val ** 3
    assert abs(scaled) < 1
    print(f"    n={n_val:4d}: E_n={mp.nstr(En, 10):>18s}   n^3 E_n={mp.nstr(scaled, 8):>12s}  (limit 27/3200=0.0084375)")

# ---------------------------------------------------------------------------
# 4. Exact symbolic/rational certificates for every analytic step
# ---------------------------------------------------------------------------
print("\n[4] Exact algebraic certificates ...")

# 4a. zeta(8) bound Eq. (4)
print("  (4a) Eq. (4): zeta(8) rational bound and exact Bernoulli audit ...")
c4_exact = Fraction(1, 37800)
assert float(c4_exact) > float(1 / (4 * mp.pi ** 8))  # old false claim \(|B_{2j}| \le ...\)
zeta8_ub = Fraction(1) + Fraction(1, 256) + Fraction(1, 7 * 128)
assert zeta8_ub == Fraction(1801, 1792)
assert zeta8_ub * 30000 < 4 * Fraction(314, 100) ** 6 * (Fraction(314, 100) ** 2 - 1)
actual_tail_t1 = (-mp.log(mp.sin(1)) - mp.mpf(1) / 6 - mp.mpf(1) / 180
                  - mp.mpf(1) / 2835)
assert actual_tail_t1 < mp.mpf(1) / 30000
print(f"       zeta(8) < 1 + 1/256 + 1/(7*128) = {zeta8_ub}; (1801/1792)*30000 < 4*(3.14)^6*((3.14)^2-1).")
print(f"       Actual sum_{{j>=4}} c_j t^(2j) at t=1: {mp.nstr(actual_tail_t1, 8)} < 1/30000 = 3.333e-05.")
print(f"       Audit note: c_4 = 1/37800 = {float(c4_exact):.8e} > 1/(4*pi^8) = {float(1/(4*mp.pi**8)):.8e}.")

# 4b. Prefactor identity Eq. (14)
print("  (4b) Eq. (14): prefactor identity and positivity for p >= 4 ...")
p_sym = sp.symbols('p')
n_sym = 2 * p_sym + 2
C_sym = (p_sym + 1) ** 2 * (2 * p_sym - 1) * (2 * p_sym + 3) / (
    p_sym * (p_sym + 2) * (2 * p_sym + 1) ** 2)
slack = sp.simplify(C_sym * (1 + 1 / n_sym ** 2) - 1
                    - (4 * p_sym ** 2 - 12 * p_sym - 15)
                    / (4 * p_sym * (p_sym + 2) * (2 * p_sym + 1) ** 2))
assert slack == 0
x = sp.symbols('x')
poly4 = sp.Poly(sp.expand(4 * (4 + x) ** 2 - 12 * (4 + x) - 15), x)
assert all(c > 0 for c in poly4.all_coeffs())
assert poly4.all_coeffs() == [4, 20, 1]
print("       C(p)(1+1/n^2)-1 = (4p^2-12p-15)/(4p(p+2)(2p+1)^2); 4p^2-12p-15 = 4(p-4)^2+20(p-4)+1 > 0.")

# 4c. Gaussian target coefficients Eq. (7)
print("  (4c) Eq. (7): Gaussian target coefficients ...")
assert sp.Rational(27, 180) == sp.Rational(3, 20)
assert sp.Rational(8505, 2 * 180 ** 2) - sp.Rational(405, 2835) == sp.Rational(-13, 1120)
print("       27/180 = 3/20;  8505/(2*180^2) - 405/2835 = -13/1120. PASS")

# 4d. D2 disjoint support, remainder polynomial P(n), Eq. (8)-(9)
print("  (4d) Eq. (8)-(9): D_2 support and exact remainder polynomial ...")
A, B, R = sp.symbols('A B R')
s = A + B + R
P3 = 1 - s + s ** 2 / 2 - s ** 3 / 6
T = 1 - A + A ** 2 / 2 - B
Q = sp.expand(P3 - T)
S4 = sp.expand(s ** 4 / 24)
Q_monos = {m for m, _ in sp.Poly(Q, A, B, R).terms()}
S4_monos = {m for m, _ in sp.Poly(S4, A, B, R).terms()}
assert Q_monos.isdisjoint(S4_monos)
assert all(sum(m) <= 3 for m in Q_monos)
assert all(sum(m) == 4 for m in S4_monos)
assert all(c > 0 for _, c in sp.Poly(S4, A, B, R).terms())

nn = sp.symbols('n')


def gauss_moment(d):
    assert d % 2 == 0
    k = d // 2
    odd_df = 1
    for j in range(1, 2 * k, 2):
        odd_df *= j
    return odd_df * 3 ** k


D2 = sp.expand(Q + S4)
B_expr = sp.Integer(0)
for (i, j, k), cc in sp.Poly(D2, A, B, R).terms():
    pp = i + 2 * j + 3 * k
    dd = 4 * i + 6 * j + 8 * k
    coef = abs(sp.Rational(cc)) / (sp.Integer(180) ** i * sp.Integer(2835) ** j
                                    * sp.Integer(30000) ** k)
    B_expr += coef * gauss_moment(dd) / nn ** pp
B_num, B_den = sp.fraction(sp.together(B_expr))
B_poly = sp.Poly(B_num, nn)
expected_coeffs = [
    5958792000000000, 25159341900000000, 136414278000000000,
    819119291276000000, 4643875574738400000, 24853862936825780000,
    111848119490276769600, 440911427492509974000, 1213018212617114904000,
    2665152640396378583451,
]
assert B_poly.all_coeffs() == expected_coeffs
assert B_den == 6272000000000000 * nn ** 12
n3B200 = sp.simplify((nn ** 3 * B_expr).subs(nn, 200))
assert n3B200 == sp.Rational(
    3117109472376072961026326375119383451,
    3211264000000000000000000000000000000)
assert n3B200 < sp.Rational(970681, 1000000)
print(f"       Q (deg <= 3) and S_4 (deg 4, coeff > 0) have disjoint support; 10 P(n) coefficients exact.")
print(f"       n^3 B_1(200) = {n3B200} = {float(n3B200):.10f} < 970681/1000000.")

# 4e. Truncation and outer tail with n^3-monotonicity
print("  (4e) Truncation and outer-tail bounds, n^3-monotonicity ...")
T_terms = [(sp.Rational(1), 0, 0), (sp.Rational(1, 180), 4, 1),
           (sp.Rational(1, 2 * 180 ** 2), 8, 2), (sp.Rational(1, 2835), 6, 2)]
max_m = max(3 + d // 2 - pp for _, d, pp in T_terms)
assert max_m == 5 and 6 * max_m == 30 < 200
trunc_T_200 = sum(float(c) * (200 ** (3 + d // 2 - pp)) for c, d, pp in T_terms) \
    * (12 / math.sqrt(6 * math.pi * 200)) * math.exp(-200 / 6)
step_ratio_tail = Fraction(201, 200) ** 7 * Fraction(17, 20) ** 2
assert step_ratio_tail < 1
outer_tail_200 = math.sqrt(2 / (3 * math.pi)) * (200 ** 3.5) * (
    (math.pi - 1) * (17 / 20) ** 200 + (math.pi ** (-199)) / 199)
combined_200 = float(n3B200) + trunc_T_200 + outer_tail_200
assert combined_200 < 1
print(f"       Truncation: m <= {max_m} and 6*{max_m}=30 < 200 (monotone decreasing); n^3 trunc(200) <= {trunc_T_200:.4e}.")
print(f"       Outer tail step ratio: (201/200)^7*(17/20)^2 = {float(step_ratio_tail):.6f} < 1.")
print(f"       n^3 tail_rel(200) <= {outer_tail_200:.4e}.")
print(f"       Combined all-n>=200 constant: {float(n3B200):.6f} + {trunc_T_200:.4e} + {outer_tail_200:.4e} = {combined_200:.6f} < 1.")

# 4f. Lemma 2 degree-28 polynomial positivity
print("  (4f) Lemma 2: degree-28 polynomial positivity for n >= 200 ...")


def phi_sym(m):
    return 1 - sp.Rational(3, 20) / m - sp.Rational(13, 1120) / m ** 2


B_L = sp.together(((phi_sym(nn + 2) - 1 / (nn + 2) ** 3)
                   * (phi_sym(nn - 2) - 1 / (nn - 2) ** 3))
                  / (phi_sym(nn) + 1 / nn ** 3) ** 2)
D_expr = sp.together(nn ** 2 * B_L ** 2
                     - (nn ** 2 - 4) * (1 + 1 / nn ** 2) ** 2)
D_num, D_den = sp.fraction(D_expr)
Q_200 = sp.Poly(sp.expand(D_num.subs(nn, 200 + x)), x)
assert Q_200.degree() == 28
assert all(c > 0 for c in Q_200.all_coeffs())
assert sp.simplify(D_den - nn ** 4 * (nn - 2) ** 6 * (nn + 2) ** 6
                   * (1120 * nn ** 3 - 168 * nn ** 2 - 13 * nn + 1120) ** 4) == 0
# numerical positive control at boundary n = 200, 202 and checks of L(n) > 1 + 1/n^2
for n_val in [200, 202]:
    phi = lambda m: 1 - Fraction(3, 20) / m - Fraction(13, 1120) / m ** 2
    Bv = (phi(n_val + 2) - Fraction(1, (n_val + 2) ** 3)) \
        * (phi(n_val - 2) - Fraction(1, (n_val - 2) ** 3)) \
        / (phi(n_val) + Fraction(1, n_val ** 3)) ** 2
    Lv = mp.mpf(n_val) / mp.sqrt(n_val ** 2 - 4) * mp.mpf(Bv.numerator) / mp.mpf(Bv.denominator)
    target = 1 + mp.mpf(1) / n_val ** 2
    assert Lv > target
    print(f"       n={n_val}: L(n) - (1+1/n^2) = {mp.nstr(Lv - target, 6)} > 0 (exact-rational positive control).")
print("       N(200+x) has degree 28 and all 29 coefficients strictly positive; denominator factorization exact.")

# ---------------------------------------------------------------------------
# 5. Positive control and 7 Red-Beam controls
# ---------------------------------------------------------------------------
print("\n[5] Positive control and 7 Red-Beam planted-error / hypothesis-drop controls ...")

# Positive control: all true range p=3..104 passes and all pass with exact witness
assert all(ratios[p] > 1 for p in range(3, MAX_P))
print(f"    [POSITIVE] True range p=3..104: min R-1 = {float(ratios[104]-1):.3e} > 0 -> ACCEPTED (PASS)")

R2 = f_even[1] * f_even[3] / f_even[2] ** 2
assert R2 == Fraction(604, 605) < 1
print(f"    [RED-BEAM 1] Hypothesis-drop p=2: R(2) = {R2} < 1 -> REJECTED (PASS)")

f_bad = dict(f_even)
f_bad[3] = f_bad[3] * Fraction(101, 100)
R3_bad = f_bad[2] * f_bad[4] / (f_bad[3] ** 2)
assert R3_bad < 1
print(f"    [RED-BEAM 2] Perturb f(6) -> 1.01 f(6): R(3) = {float(R3_bad):.6f} < 1 -> REJECTED (PASS)")

J1200_frac = J_exact(1200, 0)
J1200_mp = mp.mpf(J1200_frac.numerator) / mp.mpf(J1200_frac.denominator)
lead1200 = mp.sqrt(mp.mpf(6) / (mp.pi * 1200))
phi_bad = mp.mpf(1) - mp.mpf(3) / (20 * 1200) - mp.mpf(12) / (1120 * 1200 * 1200)
E1200_bad = abs(J1200_mp / lead1200 - phi_bad) * 1200 ** 3
assert E1200_bad > 1
print(f"    [RED-BEAM 3] Planted c_2 error (-13/1120 -> -12/1120): |E_1200|*1200^3 = {float(E1200_bad):.4f} > 1 -> REJECTED (PASS)")

B_bad = sp.together(((phi_sym(nn + 2) - 100 / (nn + 2) ** 3)
                     * (phi_sym(nn - 2) - 100 / (nn - 2) ** 3))
                    / (phi_sym(nn) + 100 / nn ** 3) ** 2)
D_bad = sp.together(nn ** 2 * B_bad ** 2 - (nn ** 2 - 4) * (1 + 1 / nn ** 2) ** 2)
D_bad_200 = float(D_bad.subs(nn, 200))
assert D_bad_200 < 0
print(f"    [RED-BEAM 4] Planted error bound |E_n| <= 100/n^3: Lemma 2 D(200) = {D_bad_200:.4e} < 0 -> REJECTED (PASS)")

c4_bound = 1 / (4 * mp.pi ** 8)
assert float(c4_exact) > float(c4_bound)
print(f"    [RED-BEAM 5] False Bernoulli bound c_4 <= 1/(4*pi^8) audited: {float(c4_exact):.6e} > {float(c4_bound):.6e} -> DETECTED (PASS)")

R3_typo = f_even[1] * f_even[4] / (f_even[3] ** 2)
R3_true = f_even[2] * f_even[4] / (f_even[3] ** 2)
assert R3_typo != R3_true and R3_true == Fraction(2577135, 2553712)
print(f"    [RED-BEAM 6] Index typo audit: f(2)f(8)/f(6)^2 = {R3_typo} != {R3_true} = f(4)f(8)/f(6)^2 -> DETECTED (PASS)")

g_shifted = {p: J_exact(2 * p, 1) for p in range(1, 25)}
shifted_p2 = g_shifted[1] * g_shifted[3] / g_shifted[2] ** 2
shifted_ok = all(g_shifted[p - 1] * g_shifted[p + 1] > g_shifted[p] ** 2
                 for p in range(3, 24))
assert shifted_p2 < 1 and shifted_ok
print(f"    [RED-BEAM 7] Shifted Table 2 convention J_{{2p}}(1): p=2 ratio = {float(shifted_p2):.6f} < 1; p=3..23 all > 1 (distinct; PASS)")

print("\nALL EXACT VERIFICATION CHECKS PASSED.")
