set_option autoImplicit false

/-!
# AmbrusGargyanLaplacePolya.lean

Standalone zero-Mathlib Lean 4.37.1 formalization supporting the complete
proof of the Ambrus-Gargyan Conjecture (*Bull. London Math. Soc.*,
DOI 10.1112/blms.70157, `arXiv:2412.12835v3`, Section 4): strict
log-convexity of the even normalized central Eulerian / Laplace-Polya
sequence `(f(2p))_{p>=2}`.

Formalized pillars:

1. **Exact finite combinatorial core.** The Eulerian triangle recursion,
   the exact rational witness `R(3) = 2577135/2553712 > 1`, the endpoint
   failure `R(2) = 604/605 < 1` (explaining why the sequence starts at
   `p = 2`), and kernel-checked cross-multiplied strict log-convexity
   `f(2p-2) * f(2p+2) > f(2p)^2` for every `p = 3, ..., 12`.

2. **Exact Lesieur-Nicolas rational certificate (Section 3.5).** The
   polynomial identity
   `4(p+1)^4(2p-1) - p(p+2)(2p+1)^3 = 2p^3 - 5p^2 - 10p - 4`, the shifted
   decomposition `2(q+4)^3 - 5(q+4)^2 - 10(q+4) - 4
   = 2q^3 + 19q^2 + 46q + 4 > 0`, and hence the ratio bound `> 1` for
   every integer `p >= 4`.

3. **Exact algebraic certificates of the self-contained
   Laplace-asymptotic proof (Sections 1-3).** Prefactor identity Eq. (14)
   and its positivity; the `zeta(8)` rational bound Eq. (4); the Gaussian
   target coefficients Eq. (7); the remainder polynomial `P(n)` and the
   exact `n = 200` bound Eq. (9); and the `n^3`-monotonicity step ratio at
   `n = 200` for the outer tail.

Not formalized here (standard real analysis, carried out in `PROOF.md`):
integration by parts, Taylor's theorem for `exp`, Gaussian moments,
monotonicity/positivity of `sinc`, and Lesieur-Nicolas (1992, Theorem 2)
used only for the independent three-line corollary.
-/

namespace AmbrusGargyanLaplacePolya

/-! ## 1. Eulerian triangle and exact finite strict log-convexity -/

/-- Eulerian numbers `A(m, l)` (`1 <= l <= m`) via the standard recurrence
`A(m+1, l+1) = (l+1) * A(m, l+1) + (m+1-l) * A(m, l)`. -/
def eulerian : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 0
  | m + 1, l + 1 =>
      (l + 1) * eulerian m (l + 1) + (m + 1 - l) * eulerian m l

/-- Factorial on `Nat`. -/
def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem eulerian_2_2 : eulerian 2 2 = 1 := by decide
theorem eulerian_4_3 : eulerian 4 3 = 11 := by decide
theorem eulerian_6_4 : eulerian 6 4 = 302 := by decide
theorem eulerian_8_5 : eulerian 8 5 = 15619 := by decide

/-- Numerator `A(2p, p+1)` of the normalized central value
`f(2p) = A(2p, p+1) / (2p)!`. -/
def fNum (p : Nat) : Nat := eulerian (2 * p) (p + 1)

/-- Denominator `(2p)!` of `f(2p)`. -/
def fDen (p : Nat) : Nat := fact (2 * p)

/-- Exact cross-multiplied test of `f(2p-2) * f(2p+2) > f(2p)^2`, i.e.
`A(2p-2, p) * A(2p+2, p+2) * ((2p)!)^2 > A(2p, p+1)^2 * (2p-2)! * (2p+2)!`. -/
def logconvCheck (p : Nat) : Bool :=
  decide (fNum (p - 1) * fNum (p + 1) * (fDen p)^2
      > (fNum p)^2 * fDen (p - 1) * fDen (p + 1))

/-- Kernel-checked strict log-convexity for `p = 3, ..., 12`. -/
theorem logconv_3_to_12 :
    logconvCheck 3 = true ∧ logconvCheck 4 = true ∧
    logconvCheck 5 = true ∧ logconvCheck 6 = true ∧
    logconvCheck 7 = true ∧ logconvCheck 8 = true ∧
    logconvCheck 9 = true ∧ logconvCheck 10 = true ∧
    logconvCheck 11 = true ∧ logconvCheck 12 = true := by
  decide

/-- Kernel-checked endpoint failure at `p = 2`: `R(2) = 604/605 < 1`. -/
theorem logconv_2_fails : logconvCheck 2 = false := by decide

/-- Exact witness `R(3) = f(4) * f(8) / f(6)^2 = 2577135/2553712`:
`A(4,3) * A(8,5) * (6!)^2 * 2553712 = A(6,4)^2 * 4! * 8! * 2577135`. -/
theorem R3_exact :
    eulerian 4 3 * eulerian 8 5 * (fact 6)^2 * 2553712
      = eulerian 6 4 ^ 2 * fact 4 * fact 8 * 2577135 := by
  decide

/-- `R(3) = 2577135/2553712 > 1`. -/
theorem R3_gt_one : 2577135 > 2553712 := by decide

/-- Exact endpoint witness `R(2) = f(2) * f(6) / f(4)^2 = 604/605`:
`A(2,2) * A(6,4) * (4!)^2 * 605 = A(4,3)^2 * 2! * 6! * 604`. -/
theorem R2_exact :
    eulerian 2 2 * eulerian 6 4 * (fact 4)^2 * 605
      = eulerian 4 3 ^ 2 * fact 2 * fact 6 * 604 := by
  decide

/-- `R(2) = 604/605 < 1`. -/
theorem R2_lt_one : 604 < 605 := by decide

/-! ## 2. Exact Lesieur-Nicolas rational certificate (Section 3.5) -/

/-- Exact polynomial identity behind the Lesieur-Nicolas corollary:
`4(p+1)^4(2p-1) - p(p+2)(2p+1)^3 = 2p^3 - 5p^2 - 10p - 4`. -/
theorem ln_poly_identity (p : Int) :
    4 * (p + 1)^4 * (2*p - 1) - p * (p + 2) * (2*p + 1)^3
      = 2*p^3 - 5*p^2 - 10*p - 4 := by
  grind

/-- Shifted decomposition for `p = q + 4`:
`2(q+4)^3 - 5(q+4)^2 - 10(q+4) - 4 = 2q^3 + 19q^2 + 46q + 4`. -/
theorem ln_shifted_identity (q : Int) :
    2*(q+4)^3 - 5*(q+4)^2 - 10*(q+4) - 4
      = 2*q^3 + 19*q^2 + 46*q + 4 := by
  grind

/-- Shifted positivity for all `q >= 0`. -/
theorem ln_shifted_pos (q : Nat) : 0 < 2*q^3 + 19*q^2 + 46*q + 4 := by
  omega

/-- Lesieur-Nicolas rational certificate for every integer `p >= 4`:
`4(p+1)^4(2p-1) > p(p+2)(2p+1)^3`, i.e. the rational lower bound
`4(p+1)^4(2p-1) / (p(p+2)(2p+1)^3)` exceeds `1`. -/
theorem ln_ratio_gt_one (p : Nat) (hp : 4 ≤ p) :
    p * (p + 2) * (2*p + 1)^3 < 4 * (p + 1)^4 * (2*p - 1) := by
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 4 := ⟨p - 4, by omega⟩
  have hdiff : (4 * (q + 4 + 1)^4 * (2*(q+4) - 1))
      - (q+4) * ((q+4) + 2) * (2*(q+4) + 1)^3
      = 2*q^3 + 19*q^2 + 46*q + 4 := by grind
  have hpos : 0 < 2*q^3 + 19*q^2 + 46*q + 4 := by omega
  omega

/-- The same Lesieur-Nicolas rational certificate stated over `Int`. -/
theorem ln_ratio_gt_one_int (p : Int) (hp : 4 ≤ p) :
    p * (p + 2) * (2*p + 1)^3 < 4 * (p + 1)^4 * (2*p - 1) := by
  obtain ⟨q, rfl⟩ : ∃ q : Int, p = q + 4 := ⟨p - 4, by omega⟩
  have hdiff : 4 * (q + 4 + 1)^4 * (2*(q+4) - 1)
      - (q+4) * ((q+4) + 2) * (2*(q+4) + 1)^3
      = 2*q^3 + 19*q^2 + 46*q + 4 := by grind
  have h0 : (0 : Int) ≤ q := by omega
  have h2 : (0 : Int) ≤ q^2 := by
    rw [show q^2 = q*q from by grind]; exact Int.mul_nonneg h0 h0
  have h3 : (0 : Int) ≤ q^3 := by
    rw [show q^3 = q^2 * q from by grind]; exact Int.mul_nonneg h2 h0
  have hpos : (0 : Int) < 2*q^3 + 19*q^2 + 46*q + 4 := by omega
  omega

/-! ## 3. Exact algebraic certificates for the Laplace-asymptotic proof -/

/-! ### 3.1 Prefactor identity, Eq. (14) -/

/-- Eq. (14), cleared denominators with `n = 2p + 2`:
`(p+1)^2 (2p-1)(2p+3)(n^2+1) - p(p+2)(2p+1)^2 n^2
  = (p+1)^2 (4p^2 - 12p - 15)`. -/
theorem prefactor_identity (p : Int) :
    (p + 1)^2 * (2*p - 1) * (2*p + 3) * ((2*p + 2)^2 + 1)
      - p * (p + 2) * (2*p + 1)^2 * (2*p + 2)^2
    = (p + 1)^2 * (4*p^2 - 12*p - 15) := by
  grind

/-- Shifted form of the quadratic factor:
`4(q+4)^2 - 12(q+4) - 15 = 4q^2 + 20q + 1`. -/
theorem prefactor_shifted_identity (q : Nat) :
    4 * (q + 4)^2 - 12 * (q + 4) - 15 = 4 * q^2 + 20 * q + 1 := by
  grind

/-- Strict positivity `4p^2 - 12p - 15 > 0` for every integer `p >= 4`. -/
theorem prefactor_pos (p : Nat) (hp : 4 ≤ p) :
    0 < 4 * p^2 - 12 * p - 15 := by
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 4 := ⟨p - 4, by omega⟩
  rw [prefactor_shifted_identity]
  omega

/-- Strict positivity `4p^2 - 12p - 15 > 0` stated over `Int`. -/
theorem prefactor_pos_int (p : Int) (hp : 4 ≤ p) : 0 < 4*p^2 - 12*p - 15 := by
  obtain ⟨q, rfl⟩ : ∃ q : Int, p = q + 4 := ⟨p - 4, by omega⟩
  have h : 4*(q+4)^2 - 12*(q+4) - 15 = 4*q^2 + 20*q + 1 := by grind
  have hq : (0 : Int) ≤ q := by omega
  have h2 : (0 : Int) ≤ q^2 := by
    rw [show q^2 = q*q from by grind]; exact Int.mul_nonneg hq hq
  omega

/-! ### 3.2 Exact `zeta(8)` rational bound, Eq. (4) -/

/-- `1 + 1/256 + 1/(7 * 128) = 1801/1792`, certified over the common
denominator `1792 = 256 * 7 = 7 * 128 * 2`: `1792 + 7 + 2 = 1801`. -/
theorem zeta8_fraction_sum :
    (1792 + 7 + 2 : Nat) = 1801 ∧ 256 * 7 = 1792 ∧ 7 * 128 * 2 = 1792 := by
  decide

/-- Eq. (4), cleared denominators:
`(1801/1792) * 30000 < 4 * (314/100)^6 * ((314/100)^2 - 1)`. -/
theorem zeta8_step_cleared :
    (1801 : Nat) * 30000 * 100^8 < 1792 * 4 * 314^6 * (314^2 - 100^2) := by
  decide

/-! ### 3.3 Gaussian target coefficients, Eq. (7) -/

/-- `27/180 = 3/20`. -/
theorem gaussian_linear_coefficient : (27 : Nat) * 20 = 3 * 180 := by decide

/-- `8505/(2 * 180^2) - 405/2835 = -13/1120`, cleared denominators. -/
theorem gaussian_quadratic_coefficient :
    ((8505 : Int) * 2835 - 405 * (2 * 180^2)) * 1120
      = -13 * (2 * 180^2) * 2835 := by
  decide

/-! ### 3.4 Remainder polynomial and `n = 200` bound, Eqs. (8)-(9) -/

/-- Numerator polynomial `P(n)` of Eq. (8) (all ten coefficients positive). -/
def remPoly (n : Nat) : Nat :=
    5958792000000000 * n^9 + 25159341900000000 * n^8
  + 136414278000000000 * n^7 + 819119291276000000 * n^6
  + 4643875574738400000 * n^5 + 24853862936825780000 * n^4
  + 111848119490276769600 * n^3 + 440911427492509974000 * n^2
  + 1213018212617114904000 * n + 2665152640396378583451

theorem remPoly_200 :
    remPoly 200 = 3117109472376072961026326375119383451 := by decide

/-- `n^3 B_1(n) = P(n) / (6272000000000000 * n^9)`; at `n = 200`. -/
theorem rem_denominator_200 :
    6272000000000000 * 200^9
      = 3211264000000000000000000000000000000 := by decide

/-- Eq. (9): `200^3 * B_1(200) < 970681/1000000`, cleared denominators. -/
theorem rem_bound_200 :
    3117109472376072961026326375119383451 * 1000000
      < 970681 * 3211264000000000000000000000000000000 := by decide

/-! ### 3.5 `n^3`-monotonicity step ratio at `n = 200` -/

/-- `((201/200)^(7/2) * (17/20))^2 = (201/200)^7 * (17/20)^2 < 1`,
which proves strict decrease of `n^3 * tail_rel(n)` for all `n >= 200`. -/
theorem tail_step_ratio_200 : 201^7 * 17^2 < 200^7 * 20^2 := by decide

/-- Truncation exponent threshold: every term of the Gaussian tail bound
has `m <= 5` and `6 * 5 = 30 < 200`, giving monotonicity for `n >= 200`. -/
theorem truncation_threshold : 6 * 5 < 200 := by decide

end AmbrusGargyanLaplacePolya
