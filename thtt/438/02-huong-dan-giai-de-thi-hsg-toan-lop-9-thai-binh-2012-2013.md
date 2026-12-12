---
layout: thtt_article
title: "Hướng dẫn giải Đề thi chọn học sinh giỏi môn Toán lớp 9 tỉnh Thái Bình năm học 2012 – 2013"
slug: "02-huong-dan-giai-de-thi-hsg-toan-lop-9-thai-binh-2012-2013"
section: "Thi học sinh giỏi"
author: "Nguyễn Khánh Toàn (GV THCS Bắc Hải, Tiền Hải, Thái Bình)"
issue: 438
month: "12"
year: 2013
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/438/02-huong-dan-giai-de-thi-hsg-toan-lop-9-thai-binh-2012-2013/
---

*(Đề thi đăng trên TH&amp;TT số 437, tháng 11 năm 2013)*

**Bài 1.** Ta có $x = \sqrt{\dfrac{1}{2(\sqrt{3} - 1)} - \dfrac{3}{2(\sqrt{3} + 1)}} = \dfrac{\sqrt{3} - 1}{2}$ nên $x = \dfrac{\sqrt{3} - 1}{2}$ là nghiệm của đa thức $2x^2 + 2x - 1$.

Do đó

$$A = \frac{2x^{2012}(2x^2 + 2x - 1) + 2x + 1}{(2x^2 + 2x - 1) + x} = \frac{2x + 1}{x} = \left(2 \cdot \frac{\sqrt{3} - 1}{2} + 1\right) : \frac{\sqrt{3} - 1}{2} = 3 + \sqrt{3}.$$

**Bài 2.** Phương trình đã cho tương đương với

$$\left((2x + 3) - 2\sqrt{x^2 + x + 2}\right)^2 = 1 \Leftrightarrow \left[\begin{aligned} x + 1 &= \sqrt{x^2 + x + 2} \\ x + 2 &= \sqrt{x^2 + x + 2} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} x &= 1 \\ x &= -\frac{2}{3}. \end{aligned}\right.$$

Tập nghiệm của phương trình là $\left\{1;\, -\dfrac{2}{3}\right\}$.

**Bài 3.** Ta có

$$2y(2x^2 + 1) - 2x(2y^2 + 1) + 1 = x^3y^3 \Leftrightarrow 2(x - y)(2xy - 1) = x^3y^3 - 1 \tag{1}$$

$$\Leftrightarrow 16(x - y) = 4x^2y^2 + 2xy + 1 - \frac{7}{2xy - 1}. \tag{2}$$

Do $x, y$ nguyên nên vế trái của (2) nguyên, suy ra vế phải của (2) nguyên. Từ đó

$$2xy - 1 \in \{-1; 1; -7; 7\} \Rightarrow xy \in \{0; 1; -3; 4\}.$$

Từ (1) ta có $xy$ lẻ, suy ra $xy \in \{1; -3\}$.
- Với $xy = 1$, thay vào (1) ta có $x - y = 0$, suy ra $x = y = 1$ hoặc $x = y = -1$.
- Với $xy = -3$, thay vào (1) ta có $x - y = 2$, suy ra $x = y + 2$ nên $(y + 2)y = -3$, hay $y^2 + 2y + 3 = 0$ (phương trình vô nghiệm).

Vậy các cặp số nguyên $(x; y)$ thỏa mãn bài toán là $(1; 1),\; (-1; -1)$.

**Bài 4.** Do $P(x) > 0$ với mọi $x$ thuộc $\mathbb{R}$ và $a > 0$ nên $P(-1) > 0;\; P(-2) > 0$. Suy ra

$$\frac{P(-1) + P(-2)}{P(-1)} > 1 \Leftrightarrow \frac{5a - 3b + 2c}{a - b + c} > 1.$$

**Bài 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-02-bai-5.svg' | relative_url }}" alt="Hình vẽ Bài 5 — HSG Toán lớp 9 Thái Bình">
</figure>

Vì $M$ và $N$ nằm trên đường tròn đường kính $OP$ nên $OM \perp PM$ và $ON \perp PN$. Suy ra $PM, PN$ là hai tiếp tuyến của $(O)$ và $PM = PN$.

Ta sẽ chứng minh $PA = PM$. Thật vậy: Từ giả thiết ta có $OA \perp BC$, suy ra $OA \perp d$. Gọi $I$ là giao điểm của $OA$ và $BC$; $H, K$ lần lượt là giao điểm của $OA, AB$ với $d$.

Từ giả thiết ta có $K$ là trung điểm của $AB$, nên $H$ là trung điểm của $AI$. Do đó

$$\begin{aligned}
PA^2 &= AH^2 + HP^2 = AH^2 + (OP^2 - OH^2) = OP^2 - (OH^2 - AH^2) \\
&= OP^2 - (OH - AH)(OH + AH) = OP^2 - (OH - IH) \cdot OA \\
&= OP^2 - OI \cdot OA = OP^2 - OB^2 = OP^2 - OM^2 = PM^2
\end{aligned}$$

($OI \cdot OA = OB^2$ do tam giác $ABO$ vuông tại $B$, có đường cao $BI$). Suy ra $PA = PM$. Vậy $PM = PN = PA$.

**Bài 6.** Đặt $AD = x;\; CD = y;\; AB = 2R$. Từ giả thiết ta có $BC = R;\; AC = R\sqrt{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-02-bai-6.svg' | relative_url }}" alt="Hình vẽ Bài 6 — HSG Toán lớp 9 Thái Bình">
</figure>

Áp dụng định lí Ptolemy cho tứ giác nội tiếp $ABCD$, ta có

$$AC \cdot BD = AD \cdot BC + AB \cdot CD \Leftrightarrow R\sqrt{3} \cdot BD = xR + 2Ry \Leftrightarrow BD = \frac{x + 2y}{\sqrt{3}} \Leftrightarrow 3BD^2 = x^2 + 4xy + 4y^2.$$

Suy ra

$$3BD^2 = 5AD^2 + 5CD^2 \Leftrightarrow x^2 + 4xy + 4y^2 = 5x^2 + 5y^2 \Leftrightarrow (2x - y)^2 = 0 \Leftrightarrow y = 2x \Leftrightarrow DC = 2DA.$$

**Bài 7.** Áp dụng bất đẳng thức Cauchy, ta có

$$\frac{a^2(1 - b)}{b} + b(1 - b) \ge 2a(1 - b) \Leftrightarrow \frac{a^2(1 - b)}{b} - a^2 \ge 2a - b - 2ab + b^2 - a^2 \Leftrightarrow \frac{a^2(1 - 2b)}{b} \ge 2a - b - 2ab + b^2 - a^2$$

(đẳng thức xảy ra khi và chỉ khi $a = b$). Hoàn toàn tương tự với $\dfrac{b^2(1 - 2c)}{c};\; \dfrac{c^2(1 - 2a)}{a}$.

Suy ra $P \ge a + b + c - 2(ab + bc + ca) \Rightarrow P \ge a + b + c - 2$.

Mặt khác, ta có $(a + b + c)^2 \ge 3(ab + bc + ca) = 3 \Rightarrow a + b + c \ge \sqrt{3} \Rightarrow P \ge \sqrt{3} - 2$.

Đẳng thức xảy ra $\Leftrightarrow a = b = c = \dfrac{1}{\sqrt{3}}$. Vậy giá trị nhỏ nhất của $P$ là $\sqrt{3} - 2$.
