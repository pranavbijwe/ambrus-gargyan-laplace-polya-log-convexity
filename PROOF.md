# Strict Log-Convexity of the Even Normalized Central Eulerian Sequence

## Proof of the Ambrus–Gárgyán Conjecture (Section 4, `arXiv:2412.12835v3`)

Throughout, let $`f(m)`$ be the frozen normalization of `SPEC.lock.md` (article eq. `\eqref{eq:fm}`):

```math
f(m)=\frac{M_m}{m!}=\begin{cases}J_{m+1}(1),&m\text{ even},\\ J_{m+1}(0),&m\text{ odd},\end{cases}
\qquad
J_n(r)=\frac1\pi\int_{-\infty}^{\infty}\mathrm{sinc}^n t\,\cos(rt)\,dt .
```

We prove the following stronger strict form of the conjecture.

**Theorem.** For every integer $`p\ge 3`$,

```math
\boxed{\,f(2p-2)\,f(2p+2)>f(2p)^2\, } .
```

Equivalently, $`(f(2p))_{p=2}^{\infty}`$ is strictly log-convex. (The endpoint $`p=2`$ fails: $`f(2)f(6)/f(4)^2=604/605<1`$, which is why the sequence starts at $`p=2`$.)

---

### 1. Reduction to central Laplace–Pólya values

Let $`I_m:=J_m(0)`$. For $`N\ge2`$,

```math
\frac{d}{dt}\left(\frac{\sin^N t}{t^{N-1}}\right)
   =N\,\frac{\sin^{N-1}t}{t^{N-1}}\cos t
    -(N-1)\frac{\sin^N t}{t^N}.
```

Integrating over $`\mathbb R`$ (the boundary term vanishes for $`N\ge2`$) gives

```math
J_{N-1}(1)=\frac{N-1}{N}J_N(0).
```

Taking $`N=2p+2\ge 8`$ yields, with $`c_p:=\dfrac{2p+1}{2p+2}`$,

```math
f(2p)=J_{2p+1}(1)=c_p\,I_{2p+2}.
```

Hence, putting $`n:=2p+2`$,

```math
\frac{f(2p-2)f(2p+2)}{f(2p)^2}
   =C(p)\,\frac{I_{n-2}I_{n+2}}{I_n^2},
\qquad
C(p):=\frac{c_{p-1}c_{p+1}}{c_p^2}
=\frac{(p+1)^2(2p-1)(2p+3)}{p(p+2)(2p+1)^2}.
\tag{1}
```

It therefore suffices to prove $`I_{n-2}I_{n+2}/I_n^2>C(p)^{-1}`$.

---

### 2. Rigorous central asymptotic with explicit error

**Lemma 1.** For every even integer $`n\ge200`$,

```math
I_n=J_n(0)=\sqrt{\frac{6}{\pi n}}
\left(1-\frac{3}{20n}-\frac{13}{1120n^2}+E_n\right),
\qquad |E_n|\le \frac1{n^3}.
\tag{2}
```

**Proof.** For even $`n`$, $`\mathrm{sinc}^nt\ge0`$ and

```math
I_n=\frac1\pi\int_{-\infty}^{\infty}\mathrm{sinc}^n t\,dt .
```

Split the integral into $`|t|\le1`$ and $`|t|>1`$.

*Tail $`|t|>1`$.* On $`1\le t\le\pi`$, $`\mathrm{sinc}`$ is positive and decreasing, so $`|\mathrm{sinc}t|\le\sin1<17/20`$; for $`t\ge\pi`$, $`|\mathrm{sinc}t|\le1/t\le1/\pi<17/20`$. Therefore

```math
\frac1\pi\int_{|t|>1}|\mathrm{sinc}t|^n dt
 \le \frac2\pi\left[(\pi-1)(\sin1)^n+\frac{\pi^{1-n}}{n-1}\right].
\tag{3}
```

Relative to the main term $`\sqrt{6/(\pi n)}`$, (3) satisfies

```math
\mathrm{tail}_{\mathrm{rel}}(n)
 := \sqrt{\frac{\pi n}{6}}\cdot \frac{2}{\pi}\left[(\pi-1)\left(\frac{17}{20}\right)^n + \frac{\pi^{1-n}}{n-1}\right].
```

For all $`n\ge 200`$, $`n^3 \mathrm{tail}_{\mathrm{rel}}(n)`$ is strictly decreasing: the first term scales from $`n`$ to $`n+1`$ by $`\left(\frac{n+1}{n}\right)^{7/2}\frac{17}{20} \le \left(\frac{201}{200}\right)^{7/2}\frac{17}{20} < 0.87 < 1`$, and the second scales by $`\left(\frac{n+1}{n}\right)^{7/2}\frac{n-1}{n}\frac{1}{\pi} < 0.33 < 1`$. Evaluating at $`n=200`$ gives $`n^3\mathrm{tail}_{\mathrm{rel}}(n) \le 200^3\mathrm{tail}_{\mathrm{rel}}(200) < 9.5\cdot 10^{-4}`$ for all $`n\ge 200`$ (verified in exact arithmetic in `verify/verify_ambrus.py`).

*Main region $`|t|\le1`$.* For $`|t|<\pi`$,

```math
\ln\mathrm{sinc}t
   =-\sum_{j=1}^{\infty}c_jt^{2j},\qquad
c_1=\frac16,\ c_2=\frac1{180},\ c_3=\frac1{2835},\ c_4=\frac1{37800},\quad c_j>0,
```

with $`c_j=\dfrac{2^{2j-1}|B_{2j}|}{j(2j)!} = \dfrac{\zeta(2j)}{j\pi^{2j}}`$ by Euler's identity $`|B_{2j}| = \dfrac{2(2j)!}{(2\pi)^{2j}}\zeta(2j)`$. For all $`j\ge 4`$,

```math
\zeta(2j)\le \zeta(8) < 1 + 2^{-8} + \int_2^\infty x^{-8}\,dx = 1 + \frac{1}{256} + \frac{1}{7\cdot 128} = \frac{1801}{1792}.
```

Therefore, for all $`|t|\le 1`$, using $`\pi > 3.14`$,

```math
0\le\sum_{j\ge4}c_jt^{2j}\le
\frac{1801/1792}{4\pi^6(\pi^2-1)}\,t^8
\le \frac{1801/1792}{4(3.14)^6((3.14)^2-1)}\,t^8
< \frac{t^8}{33796} < \frac{t^8}{30000}.
\tag{4}
```

Put $`t=u/\sqrt n`$ with $`|u|\le\sqrt n`$, and define

```math
a:=\frac{u^4}{180n},\qquad
b:=\frac{u^6}{2835n^2},\qquad
0\le r\le r_{\max}:=\frac{u^8}{30000n^3},\qquad
s:=a+b+r.
```

By (4),

```math
n\ln\mathrm{sinc}(u/\sqrt n)=-\frac{u^2}{6}-s .
```

For $`s\ge0`$, Taylor's theorem with Lagrange remainder gives

```math
P_3(s):=1-s+\frac{s^2}{2}-\frac{s^3}{6}
   \le e^{-s}\le P_3(s)+\frac{s^4}{24}.
\tag{5}
```

Set $`T:=1-a+\frac{a^2}{2}-b`$. With $`W(u):=e^{-u^2/6}`$ and $`A_0:=\int_{\mathbb R}W\,du=\sqrt{6\pi}`$,

```math
\frac{I_n^{\text{main}}}{\sqrt{6/(\pi n)}}
 =\frac1{A_0}\int_{|u|\le\sqrt n}W(u)\,e^{-s(u)}\,du .
```

Under the probability measure $`W/A_0`$, $`U\sim N(0,3)`$, so

```math
\mathbb E[U^4]=27,\qquad \mathbb E[U^6]=405,\qquad
\mathbb E[U^8]=8505,\qquad \mathbb E[U^{2k}]=(2k-1)!!\,3^k.
\tag{6}
```

Consequently

```math
\frac1{A_0}\int_{\mathbb R}W\,T\,du
 =1-\frac{27}{180n}
  +\frac12\frac{8505}{180^2n^2}
  -\frac{405}{2835n^2}
 =1-\frac{3}{20n}-\frac{13}{1120n^2}.
\tag{7}
```

It remains to bound the discrepancy. Expand

```math
D_2(A,B,R):=Q(A,B,R)+S_4(A,B,R),
```

where $`Q(A,B,R):=P_3(A+B+R)-\bigl(1-A+\frac{A^2}{2}-B\bigr)`$ has total degree $`\le 3`$ and $`S_4(A,B,R):=\frac{(A+B+R)^4}{24}`$ is homogeneous of degree $`4`$. Because $`Q`$ and $`S_4`$ have disjoint monomial supports, $`D_2^{\mathrm{abs}} = Q^{\mathrm{abs}} + S_4`$, and for $`0\le r\le r_{\max}`$, (5) yields

```math
|e^{-s}-T| \le |P_3(s)-T| + \frac{s^4}{24} \le Q^{\mathrm{abs}}(a,b,r_{\max}) + S_4(a,b,r_{\max}) = D_2^{\mathrm{abs}}(a,b,r_{\max}),
```

where $`D_2^{\mathrm{abs}}`$ is obtained by replacing every monomial coefficient of $`D_2`$ by its absolute value. Substituting $`a,b,r_{\max}`$ gives a finite sum of monomials $`u^d/n^p`$. Using (6) and integrating over all of $`\mathbb R`$,

```math
B_1(n):=\frac1{A_0}\int_{\mathbb R}W\,D_2^{\mathrm{abs}}(a,b,r_{\max})\,du
=\frac{\mathcal P(n)}{6272000000000000\,n^{12}},
\tag{8}
```

where

```math
\begin{aligned}
\mathcal P(n)={}&5958792000000000n^9+25159341900000000n^8
 +136414278000000000n^7\\
&+819119291276000000n^6+4643875574738400000n^5
 +24853862936825780000n^4\\
&+111848119490276769600n^3+440911427492509974000n^2\\
&+1213018212617114904000n+2665152640396378583451 .
\end{aligned}
```

Thus $`B_1(n)`$ is a sum of positive-coefficient terms $`n^{-p}`$ with $`p\ge3`$, and

```math
n^3B_1(n)\le 200^3B_1(200)
 =\frac{3117109472376072961026326375119383451}
        {3211264000000000000000000000000000000}
 <0.970681<1\qquad(n\ge200).
\tag{9}
```

Finally, restricting the four monomials of $`T = 1 - \frac{u^4}{180n} + \frac{u^8}{64800n^2} - \frac{u^6}{2835n^2}`$ to $`|u|\le\sqrt n`$ instead of all of $`\mathbb R`$ loses only a Gaussian tail. Each monomial $`c_\ell u^{d_\ell}/n^{p_\ell}`$ of $`T`$ has $`d_\ell \in \{0, 4, 6, 8\}`$ and $`p_\ell \in \{0, 1, 2\}`$. Splitting $`W(u) = e^{-u^2/12}\cdot e^{-u^2/12}`$, the function $`u \mapsto u^{d_\ell} e^{-u^2/12}`$ is decreasing on $`[\sqrt{6 d_\ell}, \infty)`$; since $`n\ge 200 \ge 48 = \max 6 d_\ell`$, we have for all $`u \ge \sqrt n`$:

```math
e^{-u^2/12} u^{d_\ell} \le n^{d_\ell/2} e^{-n/12},
\qquad
\int_{\sqrt n}^{\infty} e^{-u^2/12}\,du \le \int_{\sqrt n}^{\infty}\frac{u}{\sqrt n}e^{-u^2/12}\,du = \frac{6}{\sqrt n}e^{-n/12}.
```

Summing over the four terms of $`T`$ (and using $`2/A_0 = 2/\sqrt{6\pi} < 1`$) yields a relative truncation error

```math
\mathrm{trunc}(n)
  := \frac{1}{A_0}\int_{|u|>\sqrt n} W\,|T|\,du
  \le 6\,e^{-n/6}\sum_{\ell=1}^4 c_\ell n^{d_\ell/2 - p_\ell - 1/2}.
\tag{10}
```

In $`n^3\mathrm{trunc}(n)`$, each term has the form $`6 c_\ell n^{m_\ell} e^{-n/6}`$ with $`m_\ell = 3 + d_\ell/2 - p_\ell - 1/2 \le 4.5`$; since $`n \ge 200 > 6 \cdot 4.5 = 27`$, every term is strictly decreasing for $`n\ge 200`$. Evaluating at $`n = 200`$ gives $`n^3\mathrm{trunc}(n) \le 200^3\mathrm{trunc}(200) < 3.2\cdot 10^{-6}`$ for all $`n\ge 200`$.

Combining (3), (7)–(10) gives (2) for all even $`n\ge 200`$ with total $`n^3`$-scaled error bound

```math
n^3|E_n| \le 200^3 B_1(200) + 200^3\mathrm{trunc}(200) + 200^3\mathrm{tail}_{\mathrm{rel}}(200) < 0.970681 + 0.000004 + 0.000950 < 0.972 < 1.
```

This proves the lemma. $`\square`$

---

### 3. Consequence for the even sequence

For $`m\ge200`$, put

```math
\phi(m):=1-\frac{3}{20m}-\frac{13}{1120m^2}.
```

By (2), $`|I_m-\sqrt{6/(\pi m)}\phi(m)|\le\sqrt{6/(\pi m)}\,m^{-3}`$. Therefore, for even $`n\ge202`$, the three even integers $`n-2,n,n+2`$ are all $`\ge200`$, and

```math
\frac{I_{n-2}I_{n+2}}{I_n^2}
\ge L(n):=
\frac{n}{\sqrt{n^2-4}}\,
\frac{\bigl(\phi(n+2)-(n+2)^{-3}\bigr)
      \bigl(\phi(n-2)-(n-2)^{-3}\bigr)}
     {\bigl(\phi(n)+n^{-3}\bigr)^2}.
\tag{11}
```

(The denominator is positive for $`n\ge200`$.)

**Lemma 2.** For every integer $`n\ge200`$,

```math
L(n)>1+\frac1{n^2}.
\tag{12}
```

**Proof.** Write $`B_2(n):=\dfrac{(\phi(n+2)-(n+2)^{-3})(\phi(n-2)-(n-2)^{-3})}
{(\phi(n)+n^{-3})^2}>0`$. Then (12) is equivalent, after squaring positive quantities, to

```math
n^2 B_2(n)^2-(n^2-4)\left(1+\frac1{n^2}\right)^2>0.
\tag{13}
```

Writing (13) as a single rational function, its denominator is

```math
n^4(n-2)^6(n+2)^6\bigl(1120n^3-168n^2-13n+1120\bigr)^4>0\qquad(n\ge200),
```

and its numerator is a degree-28 polynomial $`N(n)`$. Substituting $`n=200+x`$, one finds

```math
N(200+x)=\sum_{j=0}^{28}a_jx^j,\qquad a_j>0\ \text{for every }j,
```

verified by exact integer arithmetic in `verify/verify_ambrus.py` (all 29 coefficients are strictly positive). Hence $`N(n)>0`$ for $`n\ge200`$, proving (13) and (12). $`\square`$

Now let $`p\ge100`$ and $`n=2p+2\ge202`$. By (11) and Lemma 2,

```math
\frac{I_{n-2}I_{n+2}}{I_n^2}>1+\frac1{n^2}.
```

Moreover, exact rational algebra gives

```math
C(p)\left(1+\frac1{n^2}\right)-1
 =\frac{4p^2-12p-15}{4p(p+2)(2p+1)^2}>0\qquad(p\ge100)
\tag{14}
```

(indeed $`4p^2-12p-15>0`$ already for $`p\ge4`$). Combining (1), (14), and Lemma 2,

```math
\frac{f(2p-2)f(2p+2)}{f(2p)^2}>C(p)\left(1+\frac1{n^2}\right)>1
\qquad\text{for all }p\ge100.
\tag{15}
```

It remains to check $`3\le p\le99`$. There are only finitely many cases, and they are verified in exact rational arithmetic (`fractions.Fraction`) using

```math
f(2p)=\frac{A(2p,p+1)}{(2p)!}\in\mathbb Q .
```

`verify/verify_ambrus.py` checks all $`3\le p\le104`$ and finds $`R(p)>1`$ in every case; for example

```math
R(3)=\frac{f(4)f(8)}{f(6)^2}=\frac{2577135}{2553712}>1 .
```

Together with (15), this proves the theorem for every $`p\ge3`$. $`\blacksquare`$

---

### 3.5. Independent 3-Line Proof via Lesieur–Nicolas (1992)

Remarkably, the conjecture also follows in three lines from the classical bounds of Lesieur and Nicolas (1992, Theorem 2) already cited in Ambrus–Gárgyán (`arXiv:2412.12835v3`, Section 1): for every $`m\ge 2`$,

```math
\frac{2m}{2m+1} < \frac{f(2m+1)}{f(2m-1)} < \frac{2m+1}{2m+2}.
```

Using $`f(2p) = \frac{2p+1}{2p+2} f(2p+1)`$, we have for every $`p\ge 4`$:

```math
\frac{f(2p+2)f(2p-2)}{f(2p)^2}
= \frac{(p+1)^2(2p-1)(2p+3)}{p(p+2)(2p+1)^2}\cdot\frac{f(2p+3)/f(2p+1)}{f(2p+1)/f(2p-1)}
> \frac{(p+1)^2(2p-1)(2p+3)}{p(p+2)(2p+1)^2}\cdot\frac{\frac{2p+2}{2p+3}}{\frac{2p+1}{2p+2}}
= \frac{4(p+1)^4(2p-1)}{p(p+2)(2p+1)^3}
= 1 + \frac{2p^3 - 5p^2 - 10p - 4}{p(p+2)(2p+1)^3} > 1,
```

since $`2p^3 - 5p^2 - 10p - 4 = 2(p-4)^3 + 19(p-4)^2 + 46(p-4) + 4 > 0`$ for all $`p\ge 4`$. Checking $`p = 3`$ directly ($`R(3) = 2577135/2553712 > 1`$) completes an independent proof. The main Laplace-asymptotic proof in Sections 1–3 above is completely self-contained (requiring no external theorem from Lesieur–Nicolas) and additionally establishes the explicit $`O(n^{-3})`$ central Laplace–Pólya estimate (2).

---

### 4. Exact verification and controls

`verify/verify_ambrus.py` (all checks PASS; run `bash verify/replay.sh`) independently verifies:

1. $`f(m)=A(m,\lfloor m/2\rfloor+1)/m!=J_{m+1}(r_m)`$ exactly for $`m=2p`$, $`1\le p\le105`$, and the even–odd identity $`f(2p)=\frac{2p+1}{2p+2}f(2p+1)`$.
2. Strict log-convexity in exact `Fraction` arithmetic for $`3\le p\le104`$ (witness $`R(3)=2577135/2553712`$; smallest margin in the range at $`p=104`$, $`R(104)-1\approx4.435\cdot10^{-5}`$).
3. **Positive control:** the true range passes; **hypothesis-drop control:** $`p=2`$ gives $`R(2)=604/605<1`$ and is rejected; **planted-error control:** replacing $`f(6)`$ by $`1.01f(6)`$ makes $`p=3`$ fail and is rejected; six further Red-Beam controls audit the planted $`c_2`$ error, an inflated error bound $`|E_n|\le100/n^3`$, the corrected Bernoulli inequality, an index typo, and the shifted table convention.
4. Exact symbolic certificates: the prefactor identity (14), the degree-28 polynomial positivity in Lemma 2, the exact remainder polynomial (8) with $`n^3B_1(200)<970681/1000000`$, the truncation/tail rational bounds and $`n^3`$-monotonicity step ratio, and 80-digit `mpmath` values of $`E_n`$ cross-checked against quadrature to $`<10^{-60}`$.

Additionally, `lean/AmbrusGargyanLaplacePolya.lean` is a standalone zero-Mathlib Lean 4.37.1 formalization (28 kernel-checked theorems, zero `sorry`s, zero custom axioms, zero `native_decide`, zero warnings) proving the exact polynomial/rational certificates, the Eulerian recursion and exact witnesses $`R(3), R(2)`$, the kernel-checked strict log-convexity $`f(2p-2)f(2p+2)>f(2p)^2`$ for $`p=3,\dots,12`$, and the Lesieur–Nicolas rational certificate for all $`p\ge4`$. Standard real-analysis inputs (integration by parts, Taylor's theorem for $`e^{-s}`$, Gaussian moments, and the external Lesieur–Nicolas Theorem 2 for the independent three-line corollary) are not formalized.

**Convention note.** The table in the source lists shifted values $`J_m(r_m)`$ for $`m\ge3`$, whereas the frozen definition (article eq. `\eqref{eq:fm}` and `SPEC.lock.md`) is $`f(m)=J_{m+1}(r_m)=M_m/m!`$. The proof uses only the frozen definition; see `DECISION_CARD.md`.
