---
layout: thtt_article
title: "Hints and Answers to Hanoi Open Mathematics Competition 2013"
slug: "12-hints-and-answers-to-homc-2013"
section: "Tin tức – Đáp án"
author: "Nguyễn Văn Mậu (Hanoi Mathematical Society)"
issue: 432
month: "06"
year: 2013
magazine_pages: "27–28, tiếp tr. 30"
pages: "27–28, 30"
lang: vi
permalink: /thtt/432/12-hints-and-answers-to-homc-2013/
---

*(Problems presented in No. 431, May 2013)*

### SENIOR SECTION

- **Q1.** Answer: (E).
- **Q2.** Note that $f(x) = |x| + \left|\dfrac{\frac{1}{2013} - x}{1 - \frac{x}{2013}}\right| \ge |x| + \left|\dfrac{1}{2013} - |x|\right| \ge \dfrac{1}{2013}$, achieved at $x = \dfrac{1}{2013}$. Answer: (B).
- **Q3.** Note $4x^3 + 3x = 2$, hence $8x^3 + 6x - 1 = 3$. Answer: (C).
- **Q4.** Since $[(n+1)\alpha] \le [n\alpha + 1] = [n\alpha] + 1$, we have $[(n+1)\alpha] - [n\alpha] \le 1$ for all $n$. Answer: (E).
- **Q5.** Answer: (C).
- **Q6.** If $a = 1006$ there is no $n$. If $a \in \{0, 1, \dots, 1005\}$, then $n \in \{a+1, a+2, \dots, 2012 - a\}$.
- **Q7.** *(Figure 1)* Put $MA = a, MB = b, MC = c$ ($a^2 = b^2 + c^2$). Since $\triangle ANC = \triangle AMB$, $NC = MB = b$. In $\triangle MCN$, $NC^2 + MC^2 = b^2 + c^2 = a^2 = MN^2$, so $\widehat{MCN} = 90^\circ$. Hence $\widehat{MBC} + \widehat{MCB} = \widehat{NCD} + \widehat{MCB} = 120^\circ - 90^\circ = 30^\circ$, giving $\widehat{BMC} = 150^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-12-fig-1.svg' | relative_url }}" alt="Figure 1 — Senior Q7">
  <figcaption>Figure 1</figcaption>
</figure>

- **Q8.** *(Figure 2)* Let $a = S_{ABC}$. Equal triangle areas yield $CE \parallel AB$, $BE \parallel CD$, $BD \parallel AE$, $DE \parallel AC$. Let $O = BD \cap CE$, $x = S_{BOC}$. Since $ABOE$ is a parallelogram, $S_{ABE} = S_{BOE} = a$ and $2 = 3a + x \implies a = \dfrac{2 - x}{3}$. From $\dfrac{S_{BOC}}{S_{DOC}} = \dfrac{S_{BOE}}{S_{DOE}} \implies \dfrac{a}{x} = \dfrac{x + a}{a}$, we get $5x^2 - 10x + 4 = 0$, hence $x = \dfrac{5 - \sqrt{5}}{5}$ and $S_{ABC} = \dfrac{5 + \sqrt{5}}{15}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/432/figures/fig-12-fig-2.svg' | relative_url }}" alt="Figure 2 — Senior Q8">
  <figcaption>Figure 2</figcaption>
</figure>

- **Q9.** Let $t_1, t_2, t_3$ be the three distinct real roots of $P(t)$ and $Q(x) = x^2 + x + 2013$. Since $Q(x) - t_i \ne 0$ for all $x \in \mathbb{R}$, $\Delta_i = 1 - 4(2013 - t_i) < 0 \implies 2013 - t_i > \dfrac{1}{4}$. Thus $P(2013) = \prod_{i=1}^3 (2013 - t_i) > \dfrac{1}{64}$.
- **Q10.** Using $p \ge 4\sqrt{S}$, if $0 < p < 16$ then $M = \dfrac{16 - p}{p^2 + 2p} \le \dfrac{4 - \sqrt{S}}{4S + 2\sqrt{S}}$ (equality for a square). If $p > 16$ for all rectangles (i.e. $S > 16$), $M(p) < 0$ approaches $0$ as $p \to \infty$, so no maximum exists.
- **Q11.** We have $p = \dfrac{a+b+c+d}{4}$, $abcd = 1 \implies p \ge 1$ ($\min p = 1$ at $a=b=c=d=1$). Similarly $\dfrac{\sum ab}{6} = 1$ and $q = \dfrac{\sum abc}{4} \le 1$ by Maclaurin's inequality ($\max q = 1$ at $a=b=c=d=1$).
- **Q12.** Let $Q(x) = 2x^2 - 1 - f(x)$ ($\deg Q \le 2$). Since $Q(-1) \ge 0$, $Q(0) \le 0$, $Q(1) \ge 0$, $Q$ has at least two roots in $[-1; 1]$, plus $Q(\sqrt{2}) = 0$. Hence $Q(x) \equiv 0$, so $f(x) = 2x^2 - 1$ and $f(\sqrt{2013}) = 4025$.
- **Q13.** Using $xy = 1$ and AM–GM, $\dfrac{x^2y}{x^4+y^2} \le \dfrac{1}{2}$ and $\dfrac{xy^2}{x^2+y^4} \le \dfrac{1}{2}$. Equality forces $x = y = 1$.
- **Q14.** Rewrite as $(x+1)(x-1)^2 = -\frac{1}{3}(y+1)$ and cyclically *(with $\frac{1}{3}, \frac{1}{4}, \frac{1}{5}$ in the original problem)*. Multiplying gives $(x+1)(y+1)(z+1)\bigl((x-1)^2(y-1)^2(z-1)^2 + \frac{1}{60}\bigr) = 0$, yielding the unique solution $(x; y; z) = (-1; -1; -1)$.
- **Q15.** Consider cases $c = 0$; $a = b = 0$; $a = 0, b \ne 0$; $ad - bc = 0$; and $a \ne 0, c \ne 0, ad - bc \ne 0$. In the main case, write $f(1) = \dfrac{P_1}{Q_1}$ and $f(x) - f(1) = \dfrac{x - 1}{\gamma x + \delta}$; plugging $x = 2, 3$ yields $\gamma, \delta \in \mathbb{Q}$, hence $f(x)$ has an integer-coefficient representation.

### JUNIOR SECTION

| Questions | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|:---:|:---:|:---:|:---:|:---:|
| **Answers** | (A) | (E) | (E) | (D) | (B) |

- **Q7.** $S_{DEF} = \dfrac{9\sqrt{3}}{16}\text{ cm}^2$.
- **Q8.** $S_{ABCDE} = 5 + \sqrt{5}\text{ cm}^2$.
- **Q9.** $(x; y) = \left(\dfrac{1}{2}; \dfrac{1}{2}\right)$.
- **Q13.** $(x; y) = (2; -3)$.
- **Q14.** $(x; y; z) = (1; 1; 1)$.
