# Strict Log-Convexity of the Even Normalized Central Eulerian / Laplace–Pólya Sequence

**Complete Proof of the Ambrus–Gárgyán Conjecture** (Section 4 of G. Ambrus and B. Gárgyán, *Estimates on the decay of the Laplace–Pólya integral*, *Bull. London Math. Soc.*, `DOI: 10.1112/blms.70157`, [`arXiv:2412.12835v3`](https://arxiv.org/abs/2412.12835v3)).

**Status:** `COMPLETE_PROOF` — the conjecture is **TRUE**; strict log-convexity holds for every $`p\ge 3`$. The Section 4 statement is **100% OPEN in the literature with zero prior collisions** across an 8-channel anti-collision audit (arXiv, Crossref, OpenAlex, DataCite/Zenodo, Zenodo records, `hexagonmath.org`, `the-omega-institute.github.io`, GitHub/Web/MathOverflow). In particular, Zixuan He's Zenodo preprint `10.5281/zenodo.24701305` proves a bound for Section 1.2 Eq. (1.19) on $`J_n(2)/J_n(0)`$ and does **not** address the Section 4 log-convexity conjecture.

---

## Main Theorem

With the frozen normalization $`f(m)=M_m/m!`$ of `SPEC.lock.md` (article eq. `\eqref{eq:fm}`), where $`M_m=A(m,\lfloor m/2\rfloor+1)`$ is the central Eulerian number:

```math
\boxed{\; f(2p-2)\,f(2p+2) > f(2p)^2 \qquad\text{for every integer } p\ge 3. \;}
```

Equivalently, $`(f(2p))_{p=2}^{\infty}`$ is strictly log-convex. The endpoint $`p=2`$ fails ($`f(2)f(6)/f(4)^2=604/605<1`$), which is why the authors start the sequence at $`p=2`$.

---

## Two Independent Proofs

### 1. Self-contained Laplace-asymptotic proof with explicit $`O(n^{-3})`$ error

The full proof is in [`PROOF.md`](PROOF.md). It rests on two quantitative lemmas:

- **Lemma 1 (explicit central asymptotic).** For every even $`n\ge200`$,
  ```math
  I_n := J_n(0) = \sqrt{\frac{6}{\pi n}}\left(1-\frac{3}{20n}-\frac{13}{1120n^2}+E_n\right), \qquad |E_n|\le\frac{1}{n^3}.
  ```
  The proof is elementary and self-contained: splitting $`\mathrm{sinc}^n t`$ into $`|t|\le1`$ and $`|t|>1`$; bounding $`\sum_{j\ge4}c_jt^{2j}`$ by the exact rational majorant $`\zeta(8)<1801/1792`$; expanding $`e^{-s}`$ to order $`s^3`$ with Lagrange remainder; integrating Gaussian moments $`\mathbb E[U^{2k}]=(2k-1)!!\,3^k`$; and proving explicit $`n^3`$-scaled monotonicity of both the outer tail and the Gaussian truncation at $`n=200`$ (total constant $`<1`$).
- **Lemma 2 (consequence).** For every integer $`n\ge200`$,
  ```math
  \frac{I_{n-2}I_{n+2}}{I_n^2} \ge L(n) > 1+\frac{1}{n^2},
  ```
  certified by a degree-28 polynomial whose shifted expansion $`N(200+x)`$ has all 29 coefficients strictly positive. Together with the exact prefactor identity
  ```math
  C(p)\left(1+\frac{1}{n^2}\right)-1 = \frac{4p^2-12p-15}{4p(p+2)(2p+1)^2}>0 \qquad (p\ge 4),
  ```
  this proves strict log-convexity for every $`p\ge100`$; the finite range $`3\le p\le99`$ is checked in exact rational arithmetic (the bundled verifier checks all $`3\le p\le104`$).

### 2. Three-line corollary of Lesieur–Nicolas (1992)

Ambrus–Gárgyán already quote Lesieur–Nicolas (1992, Theorem 2): for every $`m\ge2`$,
```math
\frac{2m}{2m+1} < \frac{f(2m+1)}{f(2m-1)} < \frac{2m+1}{2m+2}.
```
Combining this with $`f(2p)=\frac{2p+1}{2p+2}f(2p+1)`$ gives, for every $`p\ge4`$,
```math
\frac{f(2p+2)f(2p-2)}{f(2p)^2}
> \frac{4(p+1)^4(2p-1)}{p(p+2)(2p+1)^3}
= 1+\frac{2p^3-5p^2-10p-4}{p(p+2)(2p+1)^3} > 1,
```
since $`2p^3-5p^2-10p-4 = 2(p-4)^3+19(p-4)^2+46(p-4)+4>0`$. The single case $`p=3`$ is checked directly: $`R(3)=f(4)f(8)/f(6)^2=2577135/2553712>1`$.

Both proofs are included because the Laplace-asymptotic proof requires no external theorem and additionally yields the explicit $`O(n^{-3})`$ central Laplace–Pólya estimate, while the Lesieur–Nicolas route is a transparent independent confirmation.

---

## Verification Artifacts

| File | Description |
| :--- | :--- |
| [`PROOF.md`](PROOF.md) | Complete self-contained proof (Lemma 1 with explicit error, Lemma 2, reduction, finite check, Lesieur–Nicolas corollary). |
| [`lean/AmbrusGargyanLaplacePolya.lean`](lean/AmbrusGargyanLaplacePolya.lean) | Standalone zero-Mathlib **Lean 4.37.1** formalization of core algebraic and finite-range certificates (`set_option autoImplicit false`, **28 kernel-checked theorems**, `0` warnings, `0` sorrys, `0` custom axioms, `0` `native_decide`): Eulerian triangle recursion; exact witnesses $`R(3)=2577135/2553712`$ and $`R(2)=604/605`$; kernel-checked strict log-convexity for $`p=3,\dots,12`$; Lesieur–Nicolas polynomial identity and positivity for all $`p\ge4`$; and exact rational certificates for Eq. (4) $`\zeta(8)`$, Eq. (7) Gaussian coefficients, Eq. (8)–(9) remainder polynomial, Eq. (14) prefactor, and the $`n^3`$-monotonicity step ratio. |
| [`verify/verify_ambrus.py`](verify/verify_ambrus.py) | Exact verification suite (runs in about one second): four independent exact `Fraction` definitions of $`f(2p)`$ for $`p=1,\dots,105`$; exact strict log-convexity for $`p=3,\dots,104`$; 80-digit `mpmath` evaluation of $`E_n`$ cross-checked against quadrature at $`n=200`$ to $`<10^{-60}`$; exact symbolic certificates for every inequality; one positive control and **7 Red-Beam planted-error / hypothesis-drop controls**. |
| [`verify/audit_lean.py`](verify/audit_lean.py) | Deterministic Lean audit: strict warnings, `autoImplicit false`, forbidden-token scan, exhaustive `#print axioms` over every public theorem. |
| [`verify/replay.sh`](verify/replay.sh) | One-command deterministic replay: exact Python verifier plus standalone Lean audit; exits `0` iff all checks pass. |

### Quick Replay

```bash
bash verify/replay.sh
```

Manual Lean audit (Lean 4.37.1 on `PATH`):

```bash
lean --version
python3 -B verify/audit_lean.py lean/AmbrusGargyanLaplacePolya.lean --strict-warnings --require-autoimplicit-false
```

### Scope of Lean 4 Formalization

- **Formally kernel-checked in Lean 4 (`lean/AmbrusGargyanLaplacePolya.lean`, zero Mathlib):** defines the Eulerian triangle recurrence and factorial (`eulerian`, `fact`) and proves exact witnesses $`R(3)=2577135/2553712>1`$ (`R3_exact`, `R3_gt_one`) and $`R(2)=604/605<1`$ (`R2_exact`, `R2_lt_one`), cross-multiplied strict log-convexity for $`p=3,\dots,12`$ (`logconv_3_to_12`) and failure at $`p=2`$ (`logconv_2_fails`), the Lesieur–Nicolas rational/polynomial identity and strict positivity for all $`p\ge 4`$ (`ln_poly_identity`, `ln_shifted_identity`, `ln_ratio_gt_one`, `ln_ratio_gt_one_int`), and the exact rational/polynomial certificates for the Laplace-asymptotic proof: Eq. (14) prefactor identity and positivity (`prefactor_identity`, `prefactor_pos`, `prefactor_pos_int`), Eq. (4) $`\zeta(8)`$ rational bound (`zeta8_fraction_sum`, `zeta8_step_cleared`), Eq. (7) Gaussian coefficients (`gaussian_linear_coefficient`, `gaussian_quadratic_coefficient`), Eqs. (8)–(9) remainder polynomial `remPoly` at $`n=200`$ (`remPoly_200`, `rem_denominator_200`, `rem_bound_200`), and the $`n^3`$-monotonicity tail step ratio and truncation threshold (`tail_step_ratio_200`, `truncation_threshold`).
- **Proved in prose / verified computationally outside Lean 4:** Lean 4 does **not** define the Laplace–Pólya integral $`J_n(0)`$ or its identity with $`f(2p)`$, nor does it formalize the analytic steps of Lemma 1 (splitting $`\mathrm{sinc}^n t`$, Taylor remainder for $`e^{-s}`$, Gaussian moment integrals, $`\zeta(8)`$ series comparison, tail monotonicity), the degree-28 shifted positivity check of $`N(200+x)`$ in Lemma 2, the finite rational checks for $`13\le p\le 99`$, or the cited Lesieur–Nicolas (1992, Theorem 2) ratio inequality for the independent three-line corollary. Those steps are proved in [`PROOF.md`](PROOF.md) and audited in exact `Fraction` arithmetic ($`p=1,\dots,105`$) and 80-digit `mpmath` quadrature in [`verify/verify_ambrus.py`](verify/verify_ambrus.py).

---

## Authorship, Prior Art, and Disclosure

**Sole human author and maintainer:** Pranav Bijwe, MIT License (2026).

**Transparent AI disclosure.** This project is the output of a multi-agent research effort:

- **Gemini 4 Neon** contributed orchestration, discovery of the three-line Lesieur–Nicolas corollary, the rigorous $`\zeta(8)`$ / $`n^3`$-monotonicity / $`e^{-u^2/12}`$ fixes, and an isolated five-gate blind skeptical referee audit.
- **DeepSeek** contributed the complete self-contained Laplace-asymptotic proof, exact `Fraction` computation, the standalone Lean 4 verification core, and exact verification packaging.

**Prior-art note.** A targeted 8-channel search (arXiv, Crossref, OpenAlex, DataCite/Zenodo, Zenodo records, `hexagonmath.org`, `the-omega-institute.github.io`, GitHub/Web/MathOverflow) found no prior proof or statement of the Section 4 strict log-convexity conjecture. The only adjacent preprint located, Zixuan He, *A combinatorial central Laplace–Pólya ratio bound in both parities* (`10.5281/zenodo.24701305`), resolves Section 1.2 Eq. (1.19) ($`J_n(2)/J_n(0)`$) and is disjoint from the Section 4 statement proved here. A convention note on the source table (which prints $`J_m(r_m)`$ rather than the frozen $`J_{m+1}(r_m)`$) is recorded in `DECISION_CARD.md` and `SPEC.lock.md`.
